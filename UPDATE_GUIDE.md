# Updating your save or remix

> **Engine v38 (since 2026-12-02).** Voyage now stores worlds and saves as *entities*: every record (NPC, location,
> area, trigger, quest, event ...) is one entity `{"id", "components": {"<Type>": {...}}}`. Releases from 12.03 on are
> written in that layout: each entry file is `{"<id>": <entity>}`, keyed the way the world keys it.
>
> - In the State Editor the sections are `entities.*`. The world's trigger definitions are
>   `entities.triggerDefinitions`, keyed by name; running triggers are separate entities with an 8-character id.
> - A **new** record you add to a save needs an unused 8-character id (letters and digits), never a name key.
> - Typed location references are **location ids** in v38 (party-location conditions, NPC placement, travel
>   effects). Area names and script text stay names.
> - **Game → Advanced → "Auto-update world settings"** refreshes world content (traits, NPC and location text and
>   similar) when the save loads, but **not** triggers or events.
>
> This update changes many triggers, so **starting a new game is by far the safest choice.** The step-by-step below
> was written for the older layout; the same idea (back up, copy only what changed, review, save, reload) still
> applies.

This is the same method as the tested guide for Dsar's *My Hero Academia: Your Story* repository (a trigger copied
into a real save with the in-game State Editor took effect on the next turn). Marvel - DC Combined uses the same
editor and the same save structure.

```mermaid
flowchart TD
    A([New update published]) --> B{Starting fresh<br/>or keeping a save?}
    B -->|Starting fresh| N([Start a new game:<br/>you get everything])
    B -->|Keeping a save or remix| C[Back up first:<br/>copy your save or remix JSON somewhere safe]
    C --> D[Open CHANGES.md<br/>find every update newer than your save]
    D --> E{Where are you updating?}

    E -->|Running game| F[Settings → Creator Tools → State Editor]
    E -->|Remix in Studio| R[Open your remix's world JSON in Voyage Studio]

    F --> G{Which section changed?}
    G -->|triggerDefinitions,<br/>quests, questTriggers,<br/>arcs, narrativeEvents| H[In the save these live under<br/>parties → your party → triggers / quests /<br/>questTriggers / arcs / narrativeEvents]
    G -->|Any other content or settings section<br/>npcs, traits, abilities, aiInstructions ...| I[Same name in the sidebar:<br/>npcs, traits, aiInstructions ...]

    H --> J[Copy ENTRY BY ENTRY:<br/>open entries/section/INDEX.md, find the name,<br/>paste its file's value over the entry with the same key,<br/>add new keys, delete removed ones]
    I --> K{Small change or whole section?}
    K -->|A few entries| J
    K -->|Whole section changed| L[Select all in that section,<br/>paste sections/section.json]

    J --> M[Review changes:<br/>check it lists only what you meant,<br/>e.g. 1 change across 1 section]
    L --> M
    M --> S[Save changes]
    S --> T[Reload the game, play one turn]
    T --> V{Did it take?}
    V -->|Yes| W([Done])
    V -->|Not sure| X[Settings → Creator Tools → Logs:<br/>search the trigger name, look for<br/>effect applied]
    X --> W
    V -->|Something broke| Y[Restore your backup,<br/>or send /feedback in game on that turn]

    R --> R1[Replace whole sections from sections/<br/>or single entries from entries/,<br/>triggerDefinitions can be replaced whole here;<br/>keep quests and events at the top level]
    R1 --> R2[Save, then start a new game on your remix]
    R2 --> W

    classDef warn fill:#fff3cd,stroke:#d4a106,color:#000;
    class C,H,Y warn;
```

## Step by step (running game)

1. **Back up.** In game, **Settings → Game → Save a Copy** (the copy appears on your home page), or copy your
   save's JSON before changing anything.
2. **Find what changed.** [`CHANGES.md`](CHANGES.md) lists every update; [`releases/<release>.changes.md`](releases/)
   names each added, modified and removed entry.
3. **Open the editor.** In game: **Settings → Creator Tools → State Editor**. The sidebar lists the save's sections
   with the same names as the files in [`sections/`](sections/).
4. **Triggers, quests and events live inside `parties` in a save.** The repository's `triggerDefinitions` is
   `parties → (your party) → triggers`, and `quests`, `questTriggers`, `arcs`, `narrativeEvents` are
   `parties → (your party) → quests / questTriggers / arcs / narrativeEvents`. In a remix's world JSON they are
   top-level sections with the same names as the files here.
5. **Copy entries, not the whole `parties` section.** A running save keeps its own state inside its party (which
   events already ran, which loaders already unpacked, your storage values), so pasting a whole trigger list over
   it would reset your game. Replace only the entries the release lists: open `entries/<section>/INDEX.md`, find the
   entry by name, and paste its value over the entry with the same key. Add new keys; delete removed ones.
   - **Adding a new trigger:** triggers run in the order they are listed, so put a new one where the release says
     (the release notes name the trigger it follows). Search the trigger it
     follows, go to the `}` that closes it, type a comma, and paste the new entry as `"Name": { ... }`. Paste it
     exactly as published: don't add fields such as `embeddingId`.
6. **Other sections can be pasted whole** (for example `aiInstructions`, `traits`): select everything in that
   section and paste `sections/<section>.json`. The editor compares by value, so an identical section shows
   "0 changes".
   - **NPCs are different: never paste over a save's whole `npcs` section.** A running save also holds the
     people your story created (a story easily adds dozens) and gives every NPC a
     `"status"` field the world files don't have, so a whole-section paste is refused, and if it went through it
     would delete those people. Update NPCs **field by field**: type the NPC's name and the field in the State
     Editor search (for example `Peter Parker basic info`), open the result, and paste the new text from
     `entries/npcs/` (`basicInfo`, `hiddenInfo`, `personality`, `abilities`, `visualDescription`, `portraits`).
     Leave `status`, the location and the health fields alone. A brand-new NPC is easiest to meet in a new game.
   - **Never paste a file from `releases/`.** The `*.hashes.json` files are fingerprints used to compute the change
     lists. They look like sections but hold file names and hashes, not game data.
7. **Review changes**, check that it lists only what you meant (a single trigger showed as
   "1 change across 1 section" with a before/after), then **Save changes**.
8. **Reload and play a turn.** To confirm a trigger works, open **Logs**, search its name, and look for
   "effect applied".
9. **Never copy meta sections** (`compatibilityRevision`, `heroesVersion`) and never paste over `characters`,
   `chatLog` or other save-only sections.

## If the editor says "State edit did not save"

| Error | Cause | Fix |
|---|---|---|
| `npcs > <name> > status: Expecting string ... but instead got: undefined` | A whole `npcs` file was pasted into a save; save NPCs need `status`, and the save has NPCs of its own. | Discard. Update the NPCs field by field instead (step 6); never paste a whole `npcs` file into a save. |
| `<section> > <name>: Expecting string ... but instead got: {"file": "<name>.json", "name": ..., "sha": ...}` | A file from `releases/` (a fingerprint list) was pasted. | Discard, then paste `sections/<section>.json` instead. |
| `parties > ... > systemResults > memory > playerMemories / relevantMemoryResults / storyMemoryResults > ... > embeddingId: Expecting string ... but instead got: undefined` | Not your edit. As of November 18, 2026 the editor on voyage.io rejects **any** change to `parties` because of the save's own memory lookup results (reproduced on a fresh 8-turn save). Adding `"embeddingId": ""` or a made-up id does **not** get past it. | In the same edit, empty the three lookup lists under `parties → (your party) → systemResults → memory`: `"playerMemories": {}`, `"relevantMemoryResults": { "memories": [] }`, and `"storyMemoryResults": { "memories": [] }` (keep any other keys inside them). Then Review changes → Save. These are the memories the game looked up for the last turn (every entry has a `score`); the game rebuilds all three on your next turn (tested: 4, 8 and the story list were back after one turn). Your story, summaries and relationships are stored elsewhere and are not touched. |

Nothing is saved when the editor shows this message, so your game is unchanged: press **Discard** and try again
with the right file.

## Notes

- Updates that change many triggers are still easiest on a **new game**: a world arc whose day already passed
  in your save won't start, even with its trigger copied in.
- If something goes wrong, restore your backup, or send a report with **/feedback** in game on that turn.
