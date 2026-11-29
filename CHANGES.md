# Release notes

Each published update lists the sections and entries it changed, so you can copy only those into your save or remix
(see the [README](README.md) for how). The machine-generated list for every release is in [`releases/`](releases/).

---

## 11.28 — Realms, Reign of Doom, world clock, combat and crafting (2026-11-28)

The big one. Everything built since 11.16 ships together: Earth and the cosmos rebuilt as 33 layered realms, a new
arc, a real calendar clock, the combat and item overhaul, and fixes from live testing.
Machine list: [`releases/11.28.changes.md`](releases/11.28.changes.md).

**What changed and why**
- **Realms and maps** (`realms`, `regions`, `locations`): 2 realms became 33 (plus a testing zone). Earth is a 24x12 world map; The Cosmos
  is a star map with an orbit point for every planet; 15 planet realms (Apokolips, Oa, Viltrum, Hala ...), 12
  dimensions (Dark Dimension, Phantom Zone, Negative Zone ...), and four city realms with district maps:
  Greater New York, Greater Gotham, Greater Metropolis, Greater Chicago. 76 regions became 604, 603 with painted map
  art. Each city has a "City Limits" pin on the Earth map that leads into it.
- **Travel** (`triggerDefinitions`: `Travel:` and `Clock: native follow`): trips land where you name, with the right
  realm. Powers decide whether you can reach orbit on your own.
- **The Reign of Doom** (`quests`, `questTriggers`, `narrativeEvents`, `storyStarts`): a new arc after the Infinity
  War, with a hub quest and five quests, five events, and a new start, Guest of Latveria.
- **World clock** (`triggerDefinitions`: `Clock:`): a world-owned calendar from Monday, November 17, 2025, with time
  of day, sleep, skips that stop before arcs, and a dated line each turn.
- **Combat** (`triggerDefinitions`: `Combat:`, `abilities`, `npcTypes`, `npcs`, `otherSettings`, `traits`): turning
  points, Breaking Point, the downed stay down, damage types on 231 attacks, ability cooldowns, tougher NPCs, an
  attack cap per turn, Viltrumites no longer shrug off force.
- **Items and crafting** (`itemTypes`, `itemSettings`): 36 new items (materials such as Vibranium Ingot and Uru Shard,
  consumables such as Medkit and Combat Stim, kits), refinement, item values; Datapad merged away.
- **Characters** (`traits`, `premadeCharacters`, `worldVoices`): premade identity markers, a Custom Powerset pick, 147
  character voices.
- **Crowding fix** (`npcs`, `locations`, `aiInstructions`): 223 named NPCs moved into the venues they belong to, and
  the story stops pitching characters who aren't there.
- **Portraits:** unchanged. The Invincible portraits from 11.16 are still the newest; Marvel and DC portraits come in
  a later update.

**What to copy**

This update touches most of the world, including realms, regions and the clock's per-save storage. **Start a new
game to get it.** A running save can't take the new map and clock cleanly. A remix can copy the sections listed in
the machine list; take `realms`, `regions`, `locations` and `triggerDefinitions` together, never one without the
others.

---

## 11.16 — Baseline (published 2026-11-16)

The first release in this repository: the world exactly as published on 2026-11-16, every section and entry in its own
file. That update added the default story start (Open Call), 69 Invincible character portraits, the current attribute
and item-tier formats, and restored the full quest and event set (248 quests, 69 narrative events).
Machine list: [`releases/11.16.changes.md`](releases/11.16.changes.md).

Nothing to copy: this is the starting point. Later releases list what changed against it.
