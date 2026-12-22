#!/usr/bin/env python3
"""Build a release of the public Marvel - DC Combined update repository (adapted from the MHA one).

Input: the published Creator API world document (as returned by GET /worlds/<id>), in either the
old layout (triggers, quests ... at the top of initialGameState) or the Voyage 2.52 layout
(triggerDefinitions, parties[""]), or the Voyage engine v38 layout (initialGameState.entities, 2026-12-02 on).
Old-layout input is written in the 2.52 layout. v38 input is written as is (world files keep `entities`), and its
records are split into one section per record type (npcs, locations, areas, triggerDefinitions ...), each entry keyed
by its entity id (the key a v38 world and save use; usually the record's name, an 8-character id when the name
collides with another record type). Each entry file holds the whole entity: `{"<id>": {"id", "components"}}`.

Writes (all paths relative to the repository root):
  world/Marvel_DC_Combined.json        the full world document (data.world)
  world/Marvel_DC_Combined.studio.json  initialGameState only (the editor's world JSON)
  sections/<section>.json            one file per section, the exact value of that section
  entries/<section>/<entry>.json     one file per entry for the big sections (triggers, NPCs, ...)
  entries/<section>/INDEX.md         entry name -> file
  releases/<label>.hashes.json       SHA-256 of every section and entry in this release
  releases/<label>.changes.md        the machine change list against the previous release
  SECTIONS.md                        every section: category, size, entries, changed this release
  MANIFEST.json                      release metadata and file hashes

Usage:
  python tools/build_release.py --label 10.23 --source <world.json> [--previous releases/<old>.hashes.json]

After a run, write the human "why" for the release in CHANGES.md (the machine list is in
releases/<label>.changes.md) and commit everything in one commit.
"""
import argparse
import collections
import hashlib
import json
import os
import re
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FULL = os.path.join(ROOT, "world", "Marvel_DC_Combined.json")
STUDIO = os.path.join(ROOT, "world", "Marvel_DC_Combined.studio.json")
SECTIONS_DIR = os.path.join(ROOT, "sections")
ENTRIES_DIR = os.path.join(ROOT, "entries")
RELEASES_DIR = os.path.join(ROOT, "releases")
SAVE_DIR = os.path.join(ROOT, "save")

PARTY_KEYS = ("quests", "questTriggers", "arcs", "narrativeEvents")
KNOWN_SECS = ("npcs", "locations", "factions", "regions", "realms")

# category, description. content = authored world content, settings = rules the engine reads (both
# safe to copy into a save); meta = platform bookkeeping (leave alone).
SECTIONS = {
    "abilities": ("content", "Every power technique and ability, with unlock levels and effects"),
    "aiInstructions": ("settings", "Narrator and engine instruction blocks (story, NPCs, encounters, starts)"),
    "attributeSettings": ("settings", "Attributes and their modifiers"),
    "authorSeeds": ("content", "Writing-style seeds for the narrator"),
    "characterArchetypes": ("content", "Templates for generated characters"),
    "characterCreationMusic": ("settings", "Music used during character creation"),
    "characterCreationSettings": ("settings", "Character creator steps and options"),
    "combatSettings": ("settings", "Damage types and combat rules"),
    "compatibilityRevision": ("meta", "Voyage layout revision"),
    "death": ("settings", "What happens when a character goes down"),
    "encounterElements": ("content", "Building blocks for generated encounters"),
    "endGame": ("settings", "Ending narration"),
    "factions": ("content", "Teams, agencies, empires, cults and other groups"),
    "gameModes": ("content", "Play modes and their narrator rules"),
    "gameplayMusicSettings": ("settings", "Gameplay music"),
    "heroesVersion": ("meta", "World schema version"),
    "imageModelSource": ("settings", "Image model choice"),
    "imagePromptConfiguration": ("settings", "Image prompt routing for portraits and scenes"),
    "itemSettings": ("settings", "Item categories, tiers and slots"),
    "itemTypes": ("content", "Every item: gear, relics, consumables, materials, currency"),
    "locationArchetypes": ("content", "Templates for generated locations"),
    "locationSettings": ("settings", "Location rules"),
    "locations": ("content", "Every place, its areas, pictures and hidden info"),
    "mods": ("meta", "Installed mods"),
    "nameFilterSettings": ("settings", "Name filter rules"),
    "narratorStyle": ("settings", "Narrator voice"),
    "npcTypes": ("content", "Types used for generated NPCs"),
    "npcs": ("content", "Every character: profiles, stages, looks and hidden info"),
    "otherSettings": ("settings", "Miscellaneous numbers"),
    "parties.arcs": ("content", "Long story arcs (inside Parties)"),
    "parties.narrativeEvents": ("content", "Timeline events and side events (inside Parties)"),
    "parties.questTriggers": ("content", "Quest progress triggers (inside Parties)"),
    "parties.quests": ("content", "Every quest (inside Parties)"),
    "premadeCharacters": ("content", "The premade player characters"),
    "progressionSettings": ("settings", "Levelling cadence"),
    "randomNames": ("content", "Random name pools"),
    "realms": ("content", "Earth, the cities, the star map, planets and dimensions"),
    "regionArchetypes": ("content", "Templates for generated regions"),
    "regions": ("content", "Map regions on every realm"),
    "relationshipStages": ("settings", "Relationship stages"),
    "resourceSettings": ("settings", "Health and other resources"),
    "skillSettings": ("settings", "Skill rules"),
    "skills": ("content", "Every skill"),
    "storySettings": ("settings", "Story settings"),
    "storyStarts": ("content", "Every story start"),
    "successLevelSettings": ("settings", "Success level narration"),
    "tipSettings": ("settings", "Loading tips"),
    "traitCategories": ("content", "Trait categories (races, powersets, roles, backgrounds ...)"),
    "traits": ("content", "Every trait: races, powersets, roles, backgrounds and their narrator rules"),
    "triggerDefinitions": ("content", "Every trigger: the clock, world arcs, events, travel, combat ..."),
    "worldLore": ("content", "World lore entries"),
    "worldVoices": ("settings", "Voice assignments"),
    # engine v38 record sections (from initialGameState.entities)
    "areas": ("content", "Every area inside a location (v38 keeps areas as their own records)"),
    "quests": ("content", "Every quest"),
    "questTriggers": ("content", "Quest progress triggers"),
    "narrativeEvents": ("content", "World arc events and side events"),
    "arcs": ("content", "Long story arcs"),
    "objectives": ("content", "World arc objectives (the steps of the long arcs, v38 keeps them as their own records)"),
    "resources": ("settings", "Health, Stamina and the species resources"),
}
# engine v38: record type -> section
TYPE_SEC = {"Trait": "traits", "Area": "areas", "TriggerDefinition": "triggerDefinitions", "Ability": "abilities",
            "WorldLore": "worldLore", "Region": "regions", "NPC": "npcs", "ItemDefinition": "itemTypes",
            "Skill": "skills", "Location": "locations", "StoryStart": "storyStarts", "NPCType": "npcTypes",
            "Quest": "quests", "QuestTrigger": "questTriggers", "NarrativeEvent": "narrativeEvents",
            "Faction": "factions", "PremadeCharacter": "premadeCharacters", "GameMode": "gameModes",
            "TraitCategory": "traitCategories", "Resource": "resources", "Realm": "realms", "Arc": "arcs",
            "WorldVoice": "worldVoices",
            "Objective": "objectives"}
EXTRA_TYPES = ("Order", "Template")
# sections whose value is a map of named entries: each entry also gets its own file
ENTRY_SECTIONS = ("abilities", "aiInstructions", "characterArchetypes", "encounterElements", "factions", "gameModes",
                  "itemTypes", "locationArchetypes", "locations", "npcTypes", "npcs", "parties.narrativeEvents",
                  "parties.questTriggers", "parties.quests", "regionArchetypes", "regions", "skills", "storyStarts",
                  "traitCategories", "traits", "triggerDefinitions", "worldLore", "worldVoices",
                  "areas", "quests", "questTriggers", "narrativeEvents", "arcs", "resources", "premadeCharacters", "objectives",
                  "realms")


def to_new(G):
    """Old layout -> Voyage 2.52 layout (the live one)."""
    G = json.loads(json.dumps(G))
    if "triggers" in G:
        G["triggerDefinitions"] = G.pop("triggers")
    if "parties" not in G:
        G["parties"] = {"": {k: G.pop(k) for k in PARTY_KEYS if k in G}}
    for sec in KNOWN_SECS:
        for v in (G.get(sec) or {}).values():
            if isinstance(v, dict) and "known" in v:
                v["initialKnown"] = v.pop("known")
    return G


def sections_of(G):
    out = {}
    for k, v in G.items():
        if k == "entities":
            for eid, e in v.items():
                # v39 (39/9): an entity carries its role component plus shared ones (Name, Description, Place,
                # Discovery, Secrets, VisualTags, Transform ...); the role decides the section
                types = [t for t in e["components"] if t in TYPE_SEC]
                if len(types) != 1:
                    sys.exit(f"ERROR: entity {eid} has role components {types} of {list(e['components'])}; "
                             "add the role to TYPE_SEC")
                out.setdefault(TYPE_SEC[types[0]], {})[eid] = e
        elif k == "parties":
            for pk, pv in (v.get("") or {}).items():
                out["parties." + pk] = pv
        else:
            out[k] = v
    return out


def dump(v):
    return json.dumps(v, ensure_ascii=False, indent=2, sort_keys=False) + "\n"


def sha(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def safe_name(key, used):
    n = re.sub(r'[\\/:*?"<>|\x00-\x1f]', "_", key).strip().rstrip(".") or "_"
    n = n[:120]
    base, i = n, 2
    while n.lower() in used:
        n = f"{base}~{i}"
        i += 1
    used.add(n.lower())
    return n


def label_of(key, v):
    if isinstance(v, dict) and isinstance(v.get("components"), dict):
        nm = (v["components"].get("Name") or {}).get("name")  # v39 shared Name component
        if isinstance(nm, str) and nm.strip():
            return nm.strip()
        v = next((c for t, c in v["components"].items() if t in TYPE_SEC), None) or \
            next((c for t, c in v["components"].items() if t not in EXTRA_TYPES), v)
    if isinstance(v, dict):
        for f in ("name", "title", "displayName"):
            if isinstance(v.get(f), str) and v[f].strip():
                return v[f].strip()
    return key


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--label", required=True)
    ap.add_argument("--source", required=True)
    ap.add_argument("--previous")
    ap.add_argument("--published", default="")
    a = ap.parse_args()

    raw = open(a.source, encoding="utf-8-sig").read()
    # Since Voyage compat 22 the server stores short image links (uploads/<uid>/<file>); expand them so a release
    # only shows real changes and every link in this repository opens.
    raw = re.sub(r'"uploads/(\d+)/([^"/]+)"',
                 lambda m: '"https://images.aidungeon.com/user_content/%s/images/uploads/%s"' % (m.group(1), m.group(2)), raw)
    doc = json.loads(raw)
    world = doc["data"]["world"] if "data" in doc else doc
    world = json.loads(json.dumps(world))
    v38 = "entities" in world["initialGameState"]
    if not v38:
        world["initialGameState"] = to_new(world["initialGameState"])
    G = world["initialGameState"]
    S = sections_of(G)
    unknown = sorted(set(S) - set(SECTIONS))
    if unknown:
        sys.exit("ERROR: sections without a category in SECTIONS: " + ", ".join(unknown))

    for d in (SECTIONS_DIR, ENTRIES_DIR):
        if os.path.isdir(d):
            shutil.rmtree(d)
        os.makedirs(d)
    os.makedirs(os.path.dirname(FULL), exist_ok=True)
    os.makedirs(RELEASES_DIR, exist_ok=True)

    open(FULL, "w", encoding="utf-8", newline="\n").write(dump({"data": {"world": world}}))
    open(STUDIO, "w", encoding="utf-8", newline="\n").write(dump(G))

    # 2026-11-14: a player pasted a hashes file into the State Editor ("characterArchetypes > Survivor: Expecting
    # string ... but instead got: {\"file\":\"Survivor.json\" ...}"), so every hashes file says what it is.
    hashes = {"_note": "Fingerprints for comparing releases. NOT game data: never paste this file into the State "
                       "Editor or Studio. Copy from sections/ or entries/ instead.",
              "label": a.label, "sections": {}, "entries": {}}
    rows = []
    for name in sorted(S):
        v = S[name]
        txt = dump(v)
        open(os.path.join(SECTIONS_DIR, name + ".json"), "w", encoding="utf-8", newline="\n").write(txt)
        hashes["sections"][name] = sha(json.dumps(v, ensure_ascii=False, sort_keys=True))
        n_entries = ""
        if name in ENTRY_SECTIONS and isinstance(v, dict):
            d = os.path.join(ENTRIES_DIR, name)
            os.makedirs(d)
            used, idx, eh = set(), [], {}
            for key in v:
                fn = safe_name(key, used)
                open(os.path.join(d, fn + ".json"), "w", encoding="utf-8", newline="\n").write(dump({key: v[key]}))
                eh[key] = {"file": fn + ".json", "name": label_of(key, v[key]),
                           "sha": sha(json.dumps(v[key], ensure_ascii=False, sort_keys=True))}
                # csha: the record itself (a v38 entity's main component, without the id/Order wrapping), so a
                # release compares content with an older layout's release instead of flagging every record
                vc = v[key]
                if isinstance(vc, dict) and isinstance(vc.get("components"), dict):
                    cs = vc["components"]
                    if any(t in cs for t in ("Name", "Description")):
                        # v39: the record spans several components; hash them all (Order/Template aside). The first
                        # v39 release therefore lists every record as changed against a v38 one.
                        vc = {t: c for t, c in cs.items() if t not in EXTRA_TYPES}
                    else:
                        vc = next((c for t, c in cs.items() if t not in EXTRA_TYPES), vc)
                eh[key]["csha"] = sha(json.dumps(vc, ensure_ascii=False, sort_keys=True))
                idx.append((label_of(key, v[key]), key, fn))
            hashes["entries"][name] = eh
            n_entries = len(v)
            lines = [f"# {name}: {len(v)} entries ({a.label})", "",
                     "Each file holds one entry as `{\"key\": value}`. Copy the value into the entry with the same key.",
                     "", "| Entry | Key | File |", "|---|---|---|"]
            for lab, key, fn in sorted(idx, key=lambda x: x[0].lower()):
                lab_s = lab.replace("|", "\\|")
                key_s = key.replace("|", "\\|")
                lines.append(f"| {lab_s} | `{key_s}` | [{fn}.json](<{fn}.json>) |")
            open(os.path.join(d, "INDEX.md"), "w", encoding="utf-8", newline="\n").write("\n".join(lines) + "\n")
        rows.append([name, SECTIONS[name][0], SECTIONS[name][1], len(txt.encode("utf-8")), n_entries])

    # 2026-11-14: a running save's NPCs carry a "status" string the world files lack, and a save also holds the
    # NPCs its story created (a tested save had 319 against the world's 299), so no NPC file here is ever pasted
    # over a save's whole npcs section; the guide says to update NPCs field by field. save/ is not generated.
    if os.path.isdir(SAVE_DIR):
        shutil.rmtree(SAVE_DIR)
    prev = json.load(open(a.previous, encoding="utf-8")) if a.previous else None
    changed = {}
    if prev:
        for name in sorted(set(hashes["sections"]) | set(prev["sections"])):
            if hashes["sections"].get(name) == prev["sections"].get(name):
                continue
            new_e, old_e = hashes["entries"].get(name), prev["entries"].get(name)
            if new_e is not None and old_e is not None:
                # a record that only changed key (v38 gave it an 8-character id) is "modified", not added + removed
                # only a name that is unique on both sides counts (hundreds of quest triggers are "Quest progress")
                n_old = collections.Counter(x["name"] for x in old_e.values())
                n_new = collections.Counter(x["name"] for x in new_e.values())
                old_by_name = {old_e[k]["name"]: k for k in old_e if n_old[old_e[k]["name"]] == 1}
                pair = {k: (k if k in old_e else old_by_name.get(new_e[k]["name"]) if n_new[new_e[k]["name"]] == 1
                            else None) for k in new_e}
                shown = lambda x, k, n: x[k]["name"] if n[x[k]["name"]] == 1 else f'{x[k]["name"]} (`{k}`)'
                matched = {v for v in pair.values() if v}
                added = [shown(new_e, k, n_new) for k in new_e if not pair[k]]
                removed = [shown(old_e, k, n_old) for k in old_e if k not in matched]
                modified = [shown(new_e, k, n_new) for k in new_e if pair[k] and new_e[k].get("csha", new_e[k]["sha"])
                            != old_e[pair[k]].get("csha", old_e[pair[k]]["sha"])]
                changed[name] = {"added": added, "removed": removed, "modified": modified}
            else:
                changed[name] = None

    with open(os.path.join(ROOT, "SECTIONS.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write(f"# Sections ({a.label})\n\n")
        f.write("Every section of the world, as one file in [`sections/`](sections/). The big sections are also split\n"
                "into one file per entry in [`entries/`](entries/). **content** and **settings** sections are safe to\n"
                "copy into your own save; leave **meta** sections alone.\n\n")
        f.write(f"| Section | Category | What it holds | Size | Entries | Changed in {a.label} |\n|---|---|---|---|---|---|\n")
        for name, cat, desc, size, n in rows:
            mark = "—" if not prev else ("**yes**" if name in changed else "no")
            link = f"[{name}](sections/{name}.json)"
            if n != "":
                link += f" · [entries](entries/{name}/INDEX.md)"
            f.write(f"| {link} | {cat} | {desc} | {size:,} B | {n} | {mark} |\n")

    json.dump(hashes, open(os.path.join(RELEASES_DIR, a.label + ".hashes.json"), "w", encoding="utf-8", newline="\n"),
              ensure_ascii=False, indent=1)

    with open(os.path.join(RELEASES_DIR, a.label + ".changes.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write(f"# {a.label}: changed sections and entries\n\n")
        if not prev:
            f.write("Baseline release: every section is new to this repository.\n")
        elif not changed:
            f.write(f"No section changed since {prev['label']}.\n")
        else:
            f.write(f"Against {prev['label']}. Copy only these into your save.\n\n")
            for name, c in changed.items():
                f.write(f"## {name}\n")
                if c is None:
                    f.write(f"Whole section changed: copy [sections/{name}.json](../sections/{name}.json).\n\n")
                    continue
                for kind in ("added", "removed", "modified"):
                    if c[kind]:
                        f.write(f"- **{kind.capitalize()} ({len(c[kind])}):** " + "; ".join(sorted(c[kind])) + "\n")
                f.write("\n")

    files = {}
    for rel in ("world/Marvel_DC_Combined.json", "world/Marvel_DC_Combined.studio.json"):
        files[rel] = sha(open(os.path.join(ROOT, rel), encoding="utf-8").read())
    manifest = {"world": world.get("title"), "worldId": world.get("shortId"), "release": a.label,
                "published": a.published, "heroesVersion": G.get("heroesVersion"),
                "compatibilityRevision": G.get("compatibilityRevision"), "layout": f"Voyage engine v{G.get('heroesVersion')} (initialGameState.entities)" if v38 else "Voyage 2.52 (triggerDefinitions, parties)",
                "sections": len(S), "files": files}
    json.dump(manifest, open(os.path.join(ROOT, "MANIFEST.json"), "w", encoding="utf-8", newline="\n"),
              ensure_ascii=False, indent=2)
    print(f"release {a.label}: {len(S)} sections, {sum(len(v) for v in hashes['entries'].values())} entry files")
    if prev:
        print("changed sections:", ", ".join(changed) or "none")
        for name, c in changed.items():
            if c:
                print(f"  {name}: +{len(c['added'])} -{len(c['removed'])} ~{len(c['modified'])}")


if __name__ == "__main__":
    main()
