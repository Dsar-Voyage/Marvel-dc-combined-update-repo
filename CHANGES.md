# Release notes

Each published update lists the sections and entries it changed, so you can copy only those into your save or remix
(see the [README](README.md) for how). The machine-generated list for every release is in [`releases/`](releases/).

---

## 12.29 — Better Gear (2026-12-29)

Crafting is more reliable, and "I finish <name>" is understood as a finishing blow.
Machine list: [`releases/12.29.changes.md`](releases/12.29.changes.md), compared with 12.25.

**What changed and why**
- **Crafting and upgrades** (`aiInstructions`: ItemGenerationAndUsage; `itemSettings`: tiers): crafted gear carries a real
  bonus and is Uncommon or better unless the roll fails, an upgrade raises the number on the same item, a better version
  should beat the old one, and each finished piece is its own item. Copy both together.
- **"I finish <name>"** (`triggerDefinitions`: Combat: finishing blow, Combat: turning points): only "finish him" and "finish X
  off" were understood before. Copy both together.
- **Registration Act** (`narrativeEvents`: cw_ne_act_passes; `triggerDefinitions`: Arc: open civil_war, Arc: hub civil_war
  [The Vote], Arc: texts; `quests`: The Vote): if the story still has the Act as a bill, the vote happens in the scene or the story
  explains how it passed early.
- **News** (`triggerDefinitions`: Arc: news daily [1] and [2], Arc: news on request [1] and [2]): the subject you ask about
  comes first.
- **Quest cards** (`quests`: The Vote, Underground Signal, What It Costs, Five Years Gone, The Long Road, He Will Return): the
  internal name "tlStoryDay" is gone.
- The version marker trigger is new for every build; it changes nothing in play.

**Known issue:** now and then the story says an item is finished or upgraded and the inventory doesn't change.

---

## 12.25 — Down for Good (2026-12-25)

A foe you finish off stays dead, and talking about past days no longer moves the calendar.
Machine list: [`releases/12.25.changes.md`](releases/12.25.changes.md), compared with 12.22.

**What changed and why**
- **Finished foes stay dead** (`triggerDefinitions`: Combat: the dead stay dead (new), Combat: finishing blow, Combat:
  downed watch, Combat: turning points; `aiInstructions`: generateActionInfo, generateNPCIntents): Voyage could bring
  a dead character back while the story still treated them as alive. The named foe now dies in the story on the turn of
  the killing blow and stays dead. An ally or bystander at 0 health is knocked out instead. Copy these six together.
- **Talking about past days no longer skips time** (`triggerDefinitions`: Clock: Skip): "I spent a week eating wings"
  jumped the calendar seven days. Requests like "Skip 3 days" and "I spend two days resting" still move time.
- To repair a save that already jumped, set C Day in the State Editor to the right day (day 1 is November 17). Changing
  the party's Day won't hold, because the world sets it from C Day.
- Three switched-off quest triggers with no effects are gone (`questTriggers`); play is the same.
- The version marker trigger is new for every build; it changes nothing in play.

---

## 12.22 — Stay Where You Are (2026-12-22)

City strangers keep ordinary levels, sending others away leaves you where you are, and a quest offer goes to the right
characters. Also moved to Voyage's 39/24 format.
Machine list: [`releases/12.22.changes.md`](releases/12.22.changes.md), compared with 12.18 converted to 39/24, so
records that only changed layout are not listed.

**What changed and why**
- **People the game invents fit the place they are in** (`locations`, `regions`: level ranges): most regions had no
  range and big cities went up to about 40, so a street vendor could be near your own level. Cities and other everyday
  places on Earth are now 1-8, guarded places such as prisons and headquarters 3-15, and places full of powered people
  8-30. Most other worlds go up to 40. This also covers thugs, guards and soldiers the game invents there. Written
  characters keep their own levels.
- **Sending others away leaves you where you are** (`triggerDefinitions`: Travel: sent away (new), Travel: resolver,
  Travel: resolver [layers], Clock: Time Line; `aiInstructions`: generateStory): when you sent people through a portal
  and stayed behind, the game could move you too. Say that you stay. Copy these five together.
- **A name you share with a hero means you** (`aiInstructions`: generateStory): a new narrator rule for characters with
  a name like Danny.
- **The Informant Problem is offered only to villains** (`triggerDefinitions`: Offer: The Informant Problem, Offer: The
  Informant Problem [after Rooftop Witness Run]; `questTriggers`: chain/Rooftop Witness Run/The Informant Problem): the
  quest is about an informant inside your own organization.
- **Quest progress moved to Voyage's own triggers** (`questTriggers`): on the first save in the 39/24 format Voyage
  added its own "Quest progress" trigger to 236 quests. Ours for the same quests are switched off, so each quest still
  has one. **Copy all of them or none:** adding the new ones to a save without the changed ones can advance a quest twice.
- **Voyage format update** (`compatibilityRevision`, `traits`, `abilities`, `quests`, `triggerDefinitions`,
  `questTriggers`): 39/14 to 39/24. Names, descriptions, starting items, resistances and quest destinations are stored
  in new fields; the content is the same.
- **Version marker** (`triggerDefinitions`: Version check).

---

## 12.18 — Clean Kills (2026-12-18)

A hotfix for the finishing blow and quoted speech, plus Voyage's own v39.14 format update.
Machine list: [`releases/12.18.changes.md`](releases/12.18.changes.md).

**What changed and why**
- **Talking about killing never kills** (`triggerDefinitions`: Combat: finishing blow, Combat: turning points): a
  spoken line like "those officers tried to kill us" could make the finishing blow strike the NPC you were talking to.
  Words inside quotes are now speech, never a strike, and a knocked-out foe is never finished by a quote.
- **The finishing blow hits the foe you name** (`triggerDefinitions`: Combat: finishing blow): "I finish the downed
  <name>." and numbered foes like "Kryptonian trooper 2" now reach that exact foe. A label such as "Zod trooper 1" no
  longer counts as naming General Zod, allies, companions and anyone standing outside the fight are never the target,
  and a named villain still at full health is attacked normally instead of dying in one blow. A foe killed by a
  finishing blow stays dead. If the game can't place the name, the narrator plays the kill and no ally steps in.
- **Quoted talk adds no crime heat** (`triggerDefinitions`: Heat: crime): a line that is only quoted speech no longer
  raises your crime heat.
- **Voyage format update** (`compatibilityRevision`, `quests`, `storyStarts`, `npcTypes`, `gameModes`, `locations`):
  Voyage moved names and descriptions into new fields (v39.14). The text is the same; only the layout changed, plus
  some list orders the server rewrote.

---

## 12.15 — Powers With Rules (2026-12-16)

Nine traits now come with real rules: what the power can't do, what it costs, how it grows and how it fails. The world
is built natively for Voyage's new v39 engine and was re-checked on Voyage update 2.67.3.
Machine list: [`releases/12.15.changes.md`](releases/12.15.changes.md).

**What changed and why**
- **Nine traits expanded** (`traits`: Kryptonian, Mutant, Meta-Human, Speed Force, Super Intellect, Gadgeteer, Blade
  Discipline, Grappling Arts, Teenager): each trait's narrative effects now spell out its hard limits, how its abilities
  are used, what each one costs in stamina, energy or focus, how it grows with power control and level (matching the
  game's own ability unlocks), what happens on a bad roll or an empty tank, what counters it, and how the world reacts
  to it. The game's numbers (resistances, abilities, unlocks) are unchanged; the narrator now plays them the same way
  every time.
- **Speed Force runs cost stamina** (`traits`: Speed Force): long runs used to be free. Every few minutes at top speed
  now drains stamina, and a run of hours leaves you near empty, starving and shaking until you eat and rest.
- **Finishing a downed foe hits the right one** (`triggerDefinitions`: Combat: finishing blow): with two look-alike
  enemies, "I end him." could kill the healthy one and leave the downed one alive, and "I finish the downed assassin."
  or "I finish him." killed nobody. The kill now goes to the foe the story just put down, never to an ally or companion
  fighting beside you, and no ally steps in to stop the blow (they can react after it).
- **NPC intents setting** (`otherSettings`): Voyage 2.67.3 added the `alwaysRunNPCIntents` world setting; this world
  sets it to `false`, so NPCs plan moves only in combat (as before).
- **Version check** (`triggerDefinitions`): marker `ec6067` replaces `579dc6`.

**Old saves:** paste the changed traits from this release, or start a new game. Traits are picked at character
creation, so an existing character keeps its old trait text unless you paste the new one. The Save Updater
(https://dsar-voyage.github.io/Voyage-save-updater/) can do this for you (experimental).

---

## 12.14 (v39 layout) — same content, Voyage's new format (2026-12-15)

Voyage moved production to engine v39 on 2026-12-15 and converted every world and save to it. This re-cut of 12.14
holds exactly the published 12.14 world, read back from Voyage after that conversion, so the files match what a v39
save looks like. Nothing in the story, rules, triggers, traits or quests changed.
Machine list: [`releases/12.14-v39.changes.md`](releases/12.14-v39.changes.md).

**What changed and why**
- **Layout only**: places (`realms`, `regions`, `locations`, `areas`), `worldLore`, `skills`, `factions`,
  `narrativeEvents`, `traitCategories`, `worldVoices` and `resources` now keep their name and text in shared `Name` and
  `Description` components, and places carry their map data (`Place`, `Transform`, `PlacePaths` ...) the way v39 does.
- **Old saves**: Voyage converted your save already, so it keeps working. When you copy entries from this repository
  from now on, use these v39 files, not the 12.14 ones from before.

## 12.14 — One Step at a Time (2026-12-14)

The narrator lets you call the plays in a getaway, and the base quest starts when you say you want a base.
Machine list: [`releases/12.14.changes.md`](releases/12.14.changes.md).

**What changed and why**
- **Plans move one step a turn** (`narratorStyle`): allies and NPCs no longer haul a captive off, board or drive away on
  their own in a single turn; when you give the order, it happens that turn. In tests the narrator ran a whole getaway
  without the player 0 times in 7, against 1 in 3 before.
- **The base quest starts on a wish** (`triggerDefinitions`: `Offer: A Place of Our Own [engage]`): saying you want,
  need or are looking for a base, lair, hideout, safehouse or HQ of your own now offers A Place of Our Own. Before,
  only actively setting one up counted, so "I want a base" did nothing. Mentioning or visiting an existing base still
  doesn't start it. Thanks GridWalker.
- **Version check** (`triggerDefinitions`): marker `579dc6` replaces `9d96cf`.

**Old saves:** paste the narrator style and the changed triggers from this release, or start a new game. The Save
Updater (https://dsar-voyage.github.io/Voyage-save-updater/) can do this for you (experimental).

---

## 12.11 — Right on Time (2026-12-11)

Arcs open on the turn after the player joins them, and five quests stop counting twice.
Machine list: [`releases/12.11.changes.md`](releases/12.11.changes.md).

**What changed and why**
- **Arcs open right away** (`triggerDefinitions`: `Arc: calendar`, `Door: engage <arc>`, `Door: home <arc>`,
  `Door: knock <arc>`, `Door: place two_empires`): once the player engages an arc, it opens on the next turn instead of
  up to six turns later, including when engaging crosses midnight. Civil War still arrives as news on day 3.
  Thanks Lesaaste.
- **Quests count once** (`questTriggers`: the `_objective` twins of A Place of Our Own, Make It Ours, Open for
  Business, Survive the First Strike and The First Thread removed): the server already tracks these objectives, so the
  world's own copies made progress and completion show twice.
- **Version check** (`triggerDefinitions`): marker `9d96cf` replaces `dd8ebe`.

**Old saves:** paste the changed triggers from this release and delete the five removed quest triggers, or start a
new game. The Save Updater (https://dsar-voyage.github.io/Voyage-save-updater/) can do this for you (experimental).

---

## 12.08 — Ways Out (2026-12-08)

City exits, ordinary people rated as ordinary, and a small trait pass.
Machine list: [`releases/12.08.changes.md`](releases/12.08.changes.md).

**What changed and why**
- **Leaving the city** (`locations`: New York Outbound, Gotham Outbound, Metropolis Outbound, Chicago Outbound on the
  city maps; the four `<City> City Limits` places on Earth; `areas`: `<City> Commuter Lot`, `<City> On-Ramp`;
  `triggerDefinitions`: `Travel: exit <pin>`, the city gateways, `Travel: table [earth]`, the travel resolver): every
  city map had a way in but none out. Arriving at an Outbound pin now puts the party on the Earth map at that city's
  City Limits and keeps it there; a trip to a city's own City Limits from inside it also goes out. The City Limits
  text now says it is outside the city. Requested by Dsar.
- **Ordinary people stay ordinary** (`aiInstructions`: `generateNewNPC`, `generateNPCDetails`): civilians and
  noncombatants are rated `average` even when named or recurring; `strong` only for trained fighters, recurring
  threats and the powered. Thanks Melynna5341304.
- **Trait pass** (`traits`: Blade Discipline +Fencing 5 +Agility 1, Martial Weapon Master +Fencing 5, Chi Mastery
  Martial Arts 5 instead of Brawling, Civilian +Presence 1; `abilities`: Chi Mastery's later steps unlock on Martial
  Arts). Thanks Nich1b0tsu.

**Old saves:** the rating rule comes with "Auto-update world settings"; paste the changed locations, areas,
triggers and traits from this release, or start a new game.

## 12.06 — The RPG Update (2026-12-06)

Powers that grow, races that matter, and a cast that acts like itself: every powerset is a four-step ladder, every
race has its own abilities, a living state and two hidden quests, and all named characters got a living rewrite.
Machine list: [`releases/12.06.changes.md`](releases/12.06.changes.md).

**What changed and why**
- **Powers that grow** (`abilities`: +95 -401 ~492; `traits`): all 80 powersets became a 4-step ladder (320 steps).
  Step 1 comes with the powerset; steps 2-4 open when that power's skill reaches 15, 30 and 45 (step 4 also needs
  level 20). Bonuses rise with the step (15, 20, 25, 32) and so do cooldowns. Every ladder, race and combo ability (587) ends with one
  concrete `Effect:` line that the narrator applies on a success (fighting-style and skill abilities are unchanged) (`aiInstructions`: `generateActionInfo` reads it).
- **Combos that matter** (`abilities`): 121 combos (70 powerset + powerset, 30 race + powerset, 21 discipline +
  powerset) unlock at level 10 and do something neither half can. They replace 364 small flavor combos, which is
  why the ability count fell from 1,154 to 848.
- **Natural Strength** (`itemTypes`: 17 new `Natural Strength: <race or power>` accessories; `traits`: starting items):
  super-strong races and powers start with an item that raises the damage of every blow, +4 for Kryptonian and
  Daxamite, +3 for Viltrumite, Asgardian, New God, Unopan, Super Strength and Gamma, +2 for the other strong races
  and hybrids. It is the character's own body, auto-equipped into a free accessory slot. Thanks NoahPologies and
  Creshosk.
- **Your race matters** (`abilities`: 146 race abilities; `traits`: +55 race states; `quests`: +110;
  `triggerDefinitions`: 55 new `Race: load [<race>]` loaders, the `Power: ... onset/recovery` pairs): each of the 55
  races has a living state the story can tip you into and out of (Kryptonian Solar Depleted, Atlantean Parched,
  Mutant Flagged X-Gene, Amazon Oath-Shadowed and 51 more), and two race-only quests.
- **A cast that feels alive** (`npcs`: ~731): every personality line kept in meaning and order but written as
  behavior, plus a `Bonds:` line (stranger, friend, devoted; villains bond their own way). Relationships play at
  their stage and by that line (`aiInstructions`: `generateStory`, `generateDialogue`); people keep secrets, bets,
  loans and promises exact (`summarization`).
- **Sharper narration** (`narratorStyle`, `aiInstructions`: `generateStory`): a prose pass that won blind
  side-by-side games against the old narrator; a greeting stays a greeting, and an NPC's question to the player
  character can end the turn.
- **You start where you wrote** (`aiInstructions`: `generateInitialStart`; `triggerDefinitions`: `Setup: opening
  place`, `Setup: cleanup`; `storyStarts`: Write Your Own): a Write Your Own start opens in the place it names, even
  with a Random starting location, districts, landmarks and LexCorp / Oscorp / Wayne Enterprises included. A stray
  phrase ("test pilot", "the moon") can no longer move the party to a hidden place.
- **A place of your own** (`areas`: Hell's Kitchen Walk-Ups, Burnley Apartments, Eastside Apartments;
  `locations`: New York City, Gotham City, Los Angeles; `triggerDefinitions`: `Travel: go home [<city>]`): "go home"
  in those cities before you have a base leads to a rented flat, never another family's home.
- **The clock keeps the date** (`triggerDefinitions`: `Clock: Night Catch-up`, `Clock: Time Line`, `Clock: Time Cue`,
  `Clock: opening time`): a closing line dated tomorrow before midnight is the narrator's slip and no longer moves
  the day (a calendar day was lost); Russian and 24-hour time lines are read. Thanks Nich1b0tsu.
- **Images:** none changed.

**What to copy**

Start a new game: this update replaces most abilities, adds race states, quests and loaders, and rewrites the cast.
For a running save, turn on **Game → Advanced → "Auto-update world settings"** to pick up the narrator rules and text;
abilities, traits, quests and triggers don't update that way (see the UPDATE_GUIDE).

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
