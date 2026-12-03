# Release notes

Each published update lists the sections and entries it changed, so you can copy only those into your save or remix
(see the [README](README.md) for how). The machine-generated list for every release is in [`releases/`](releases/).

---

## 12.03 — Fights That Fight Back (2026-12-03)

Smarter fights, calmer conversations, a world clock that keeps up with the story, and the world moved onto Voyage's
new engine (v38). Built from your reports and comments since 12.01.
Machine list: [`releases/12.03.changes.md`](releases/12.03.changes.md).

**Repository layout change:** Voyage moved every world to engine v38 on 2026-12-02, so this release is the first one
written in the v38 layout (records as entities, keyed by id; see the [README](README.md) and the
[UPDATE_GUIDE](UPDATE_GUIDE.md)). The machine list compares each record's content with 12.01, so a record that only
changed form is not listed. Records that v38 rewrote on its own still show up: names in links became ids (abilities
and traits that require a race or skill, NPC home locations, region realms), location `areas` became a list of the
area records, and world lore entries carry their `name`. Those are engine changes, not new content.

**What changed and why**
- **Enemies fight like they mean it** (`aiInstructions`: `generateNPCIntents`; `gameModes`: all 11): enemy moves are
  now combat only. Out of a fight the list is empty and the narrator plays everyone. Four hard rules come first: no
  more than two hostiles attack the player in one turn, every attack carries a damage type, the player's own
  companions, crew and goons never hit the player, and an order to wreck an object hits the object, not a person.
  Then targeting, matchups and counters, and a clean end to the fight.
- **Talking stays talking** (`aiInstructions`: `generateStory` "Marvel DC Social Play", `generateActionInfo`): a
  successful persuasion or bluff always pays off, a success is never turned against the player, and hostility stays
  with the people actually involved. Each game mode's social flavor moved into a "People in This Mode" part of its
  narrator text; Dsar's two modes keep their attitude there.
- **Training is training** (`aiInstructions`: `generateActionInfo`, `generateNPCIntents`; `triggerDefinitions`:
  `Turn: watch`, `Clock: Skip`, `Clock: Sleep`): spars, drills, Danger Room sessions and friendly bouts pull
  every blow both ways, and a skip or sleep right after training is no longer held as if a fight had just ended. A
  real fight still hurts and still holds them for about three turns.
- **Finishing a downed foe** (`triggerDefinitions`: new `Combat: finishing blow` and `Combat: downed watch`,
  `Combat: turning points`; `aiInstructions`: `generateActionInfo`): "I end him.", "I end the mugger.", "I end <name>.",
  "stab him to end <name>" and "end <name>'s life" kill a foe the story shows down and helpless (pinned, subdued,
  face down, crawling, bound, out cold), even on a Failure roll, and the foe stays dead. The pick is the downed foe:
  never a companion, an officer or a bystander standing by. Thanks to report 547F8AFCC9 (M.O.D.O.K. survived "I stab
  him to end modok") and SunSoifong.
- **The clock keeps up** (`triggerDefinitions`: new `Clock: opening time` and `Clock: settle in awake`,
  `Clock: Time Line Note`, `Clock: native sync`, `Clock: Night Catch-up`, `Clock: Sleep [asked]`, `Almanac: day`): the
  clock starts at the time the opening shows, every turn ends with the current time (skips included), after midnight
  the time line shows the new date, checking in or heading to your quarters is not sleep, and a sleep asked in another
  language counts (thanks Nich1b0tsu).
- **Smoother trips and starts** (`triggerDefinitions`: new `Setup: opening place`, the travel and door triggers;
  `locations`: Hall of Justice): a Write Your Own opening starts at the place it is set in, a portal or the Bifrost
  lands you there the same turn, a trip "from A to B" ends at B, and the Hall of Justice is in Washington, D.C.,
  about three hours from New York by train.
- **Quests finish on results** (`storySettings`: quest generation guidance; `quests`: The First Thread and others):
  objectives complete when the meeting, handoff or answer happens on screen, never on arrival or on asking.
- **The Viltrum war waits for you** (`narrativeEvents`: War of the Two Empires, Zod Invades Viltrum and their
  follow-ups; `triggerDefinitions`: `Arc: hub two_empires`): the call to arms comes once you are on Viltrum.
- **Engine v38** (`heroesVersion`, `compatibilityRevision`; every record section): the world was converted to v38
  and its own systems (travel, the clock, training, the almanac, bonds, realms, Mutant characters) were checked
  against it in live games. Most of the race, power, handoff, level and travel triggers in the machine list changed
  only because their conditions now name traits and places by v38 id.
- **Images:** none changed.

**What to copy**

Start a new game: this update changes over a hundred triggers, the NPC intent and story rules, and every game mode.
For a running save, turn on **Game → Advanced → "Auto-update world settings"** to pick up the narrator rules and text;
triggers don't update that way (see the UPDATE_GUIDE).

---

## 12.01 — The Rebalance (2026-12-01)

A full rebalance built from your comments since 11.30, plus the fixes found along the way.
Machine list: [`releases/12.01.changes.md`](releases/12.01.changes.md).

**What changed and why**
- **Power scale** (`npcs`: every record above level 40, `level` and `damageReductionModifier`; `locations` and
  `regions`: `npcLevelRange`; `npcTypes`: level bands in the descriptions): the strongest characters sat 20-30 levels
  above the player's level cap behind 85-90% damage reduction. Levels above 40 are now pressed onto the player's
  scale (Batman 51, Superman 65, Thanos 67, Odin 68, nobody above 70) and damage reduction is 25 for headliners, 50-55
  for gods.
- **NPC health** (`npcs`: `healthMultiplier`): Deathstroke 0.7, other very tanky NPCs 0.9, street and elite villains
  a further 0.85.
- **Mutation Types** (`traitCategories`: `Mutation Type`, `Appearance Builder`; `traits`: `Mutation: Physical`,
  `Energy`, `Psionic`, `Kinetic`, `Adaptive`, `Covert`, `Mutant`, `Meta-Human`): a Mutant-only tab after Race, and real
  skill bonuses for Mutant and Meta-Human. Appearance Builder allows 24 picks (Voyage's 40-pick cap).
- **Weapons and damage types** (`itemTypes`: every weapon's description ends with its damage type; `abilities`: the
  eight weapon Strikes and four more typed attacks; `traits`: `Wielder: <weapon>`; `triggerDefinitions`:
  `Gear: wield <weapon>`; `npcTypes`: Amazon, Atlantean, Green Martian, White Martian, Frost Giant, Czarnian Hybrid,
  Unopan resist physical damage, Viltrumite is weak to disease).
- **Rules** (`aiInstructions`: `generateActionInfo`, `generateNPCIntents`, `ItemGenerationAndUsage`, the
  generated-NPC rules; `resourceSettings`: health usage): what attributes and skills mean, how race, stats, skills,
  gear and abilities stack, counters, every attack typed, no health taken for an unresolved blow, a purchase charged
  once. Three new loading tips (`tipSettings`).
- **Images:** none changed.

**What to copy**

Starting a new game gets everything. For a running save, copy the `aiInstructions` entries named above and the
`npcTypes`, `abilities`, `itemTypes` and `triggerDefinitions` entries listed in the machine list. NPC levels, damage
reduction and health live on each NPC record, and a running save keeps its own NPCs, so the new scale fully applies
only to a new game. A new Mutation Type can only be picked in character creation.

---

## 11.30 — Bases, fights and fixes (2026-11-30)

Fixes and features built from your reports and comments since 11.28.
Machine list: [`releases/11.30.changes.md`](releases/11.30.changes.md).

**What changed and why**
- **Build your own base** (`quests`, `questTriggers`, `triggerDefinitions`: `Offer: A Place of Our Own [engage]`,
  `Offer note:`, `Note: after Open for Business`, `Travel: go home [base]`): a three-quest chain the player starts by
  asking for a base, lair, hideout, safehouse or HQ: A Place of Our Own -> Make It Ours -> Open for Business. After
  the chain the base is home in that city ("go to my base" always works).
- **Fights** (`triggerDefinitions`: `Combat: turning points`): kill words (kill, slay, behead, "finish him off",
  "finish <name> off", killing blow) finish a foe, even one already knocked out, and the story shows the death;
  Parademons, Chitauri, Outriders, the Brood and other shock troops die at 0 HP instead of being knocked out.
- **Fencing** (`skills`: `fencing`, `melee`, `martial_arts`): a new agility skill for rapiers, sabers, épées and sword
  canes; melee and martial arts hand those blades to it.
- **Gear and money** (`aiInstructions`: `ItemGenerationAndUsage`): built-in weapons spend ammo or energy, never the
  item; new loot never removes held gear; paying takes Credits that turn; Legendary crafting needs a real master maker.
- **Arcs that move on without you** (`triggerDefinitions`: `Event: twins [1]`-`[10]`): a stage that plays out while
  the party is elsewhere no longer completes, reveals or sets the party's objectives; the quest still closes.
- **Batgirl** (`premadeCharacters`, `traits`): the premade has her own portrait, and playing her no longer removes
  Barbara Gordon from the world.
- **Images:** only the entries listed in the machine list changed.

**What to copy**

Starting a new game gets everything. For a running save, copy the listed entries: the `ItemGenerationAndUsage`
instruction, the new quests with their quest triggers and the `Offer`/`Note`/`Travel: go home` triggers together,
the `fencing`, `melee` and `martial_arts` skills, and `Combat: turning points`. The `Event: twins` triggers are
rebuilt inside a save's party as events start, so an old save keeps its old twins for an event already running.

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
