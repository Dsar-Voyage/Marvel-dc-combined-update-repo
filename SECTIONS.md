# Sections (12.14-v39)

Every section of the world, as one file in [`sections/`](sections/). The big sections are also split
into one file per entry in [`entries/`](entries/). **content** and **settings** sections are safe to
copy into your own save; leave **meta** sections alone.

| Section | Category | What it holds | Size | Entries | Changed in 12.14-v39 |
|---|---|---|---|---|---|
| [abilities](sections/abilities.json) · [entries](entries/abilities/INDEX.md) | content | Every power technique and ability, with unlock levels and effects | 629,857 B | 848 | no |
| [aiInstructions](sections/aiInstructions.json) · [entries](entries/aiInstructions/INDEX.md) | settings | Narrator and engine instruction blocks (story, NPCs, encounters, starts) | 208,532 B | 18 | no |
| [areas](sections/areas.json) · [entries](entries/areas/INDEX.md) | content | Every area inside a location (v38 keeps areas as their own records) | 1,838,125 B | 1654 | **yes** |
| [attributeSettings](sections/attributeSettings.json) | settings | Attributes and their modifiers | 1,039 B |  | no |
| [authorSeeds](sections/authorSeeds.json) | content | Writing-style seeds for the narrator | 7,082 B |  | no |
| [characterArchetypes](sections/characterArchetypes.json) · [entries](entries/characterArchetypes/INDEX.md) | content | Templates for generated characters | 77,629 B | 58 | no |
| [characterCreationMusic](sections/characterCreationMusic.json) | settings | Music used during character creation | 10 B |  | no |
| [characterCreationSettings](sections/characterCreationSettings.json) | settings | Character creator steps and options | 74 B |  | no |
| [combatSettings](sections/combatSettings.json) | settings | Damage types and combat rules | 2,912 B |  | no |
| [compatibilityRevision](sections/compatibilityRevision.json) | meta | Voyage layout revision | 2 B |  | **yes** |
| [death](sections/death.json) | settings | What happens when a character goes down | 3,913 B |  | no |
| [encounterElements](sections/encounterElements.json) · [entries](entries/encounterElements/INDEX.md) | content | Building blocks for generated encounters | 10,982 B | 26 | no |
| [endGame](sections/endGame.json) | settings | Ending narration | 539 B |  | no |
| [factions](sections/factions.json) · [entries](entries/factions/INDEX.md) | content | Teams, agencies, empires, cults and other groups | 129,808 B | 123 | **yes** |
| [gameModes](sections/gameModes.json) · [entries](entries/gameModes/INDEX.md) | content | Play modes and their narrator rules | 72,373 B | 11 | no |
| [gameplayMusicSettings](sections/gameplayMusicSettings.json) | settings | Gameplay music | 18,992 B |  | no |
| [heroesVersion](sections/heroesVersion.json) | meta | World schema version | 3 B |  | **yes** |
| [imageModelSource](sections/imageModelSource.json) | settings | Image model choice | 20 B |  | no |
| [imagePromptConfiguration](sections/imagePromptConfiguration.json) | settings | Image prompt routing for portraits and scenes | 15,090 B |  | no |
| [itemSettings](sections/itemSettings.json) | settings | Item categories, tiers and slots | 71,415 B |  | no |
| [itemTypes](sections/itemTypes.json) · [entries](entries/itemTypes/INDEX.md) | content | Every item: gear, relics, consumables, materials, currency | 223,832 B | 319 | no |
| [locationArchetypes](sections/locationArchetypes.json) · [entries](entries/locationArchetypes/INDEX.md) | content | Templates for generated locations | 39,305 B | 27 | no |
| [locationSettings](sections/locationSettings.json) | settings | Location rules | 263 B |  | no |
| [locations](sections/locations.json) · [entries](entries/locations/INDEX.md) | content | Every place, its areas, pictures and hidden info | 1,011,374 B | 278 | **yes** |
| [mods](sections/mods.json) | meta | Installed mods | 60 B |  | no |
| [nameFilterSettings](sections/nameFilterSettings.json) | settings | Name filter rules | 30,432 B |  | no |
| [narrativeEvents](sections/narrativeEvents.json) · [entries](entries/narrativeEvents/INDEX.md) | content | World arc events and side events | 185,610 B | 74 | **yes** |
| [narratorStyle](sections/narratorStyle.json) | settings | Narrator voice | 2,015 B |  | no |
| [npcTypes](sections/npcTypes.json) · [entries](entries/npcTypes/INDEX.md) | content | Types used for generated NPCs | 225,409 B | 84 | no |
| [npcs](sections/npcs.json) · [entries](entries/npcs/INDEX.md) | content | Every character: profiles, stages, looks and hidden info | 2,420,710 B | 735 | **yes** |
| [objectives](sections/objectives.json) · [entries](entries/objectives/INDEX.md) | content | World arc objectives (the steps of the long arcs, v38 keeps them as their own records) | 12,673 B | 67 | no |
| [otherSettings](sections/otherSettings.json) | settings | Miscellaneous numbers | 53 B |  | no |
| [premadeCharacters](sections/premadeCharacters.json) · [entries](entries/premadeCharacters/INDEX.md) | content | The premade player characters | 224,541 B | 92 | **yes** |
| [progressionSettings](sections/progressionSettings.json) | settings | Levelling cadence | 3,001 B |  | no |
| [questTriggers](sections/questTriggers.json) · [entries](entries/questTriggers/INDEX.md) | content | Quest progress triggers | 317,397 B | 443 | no |
| [quests](sections/quests.json) · [entries](entries/quests/INDEX.md) | content | Every quest | 456,499 B | 367 | no |
| [randomNames](sections/randomNames.json) | content | Random name pools | 5,180 B |  | no |
| [realms](sections/realms.json) · [entries](entries/realms/INDEX.md) | content | Earth, the cities, the star map, planets and dimensions | 53,922 B | 34 | **yes** |
| [regionArchetypes](sections/regionArchetypes.json) · [entries](entries/regionArchetypes/INDEX.md) | content | Templates for generated regions | 50,183 B | 40 | no |
| [regions](sections/regions.json) · [entries](entries/regions/INDEX.md) | content | Map regions on every realm | 827,293 B | 604 | **yes** |
| [relationshipStages](sections/relationshipStages.json) | settings | Relationship stages | 1,089 B |  | no |
| [resources](sections/resources.json) · [entries](entries/resources/INDEX.md) | settings | Health, Stamina and the species resources | 16,327 B | 4 | **yes** |
| [skillSettings](sections/skillSettings.json) | settings | Skill rules | 584 B |  | no |
| [skills](sections/skills.json) · [entries](entries/skills/INDEX.md) | content | Every skill | 203,376 B | 184 | **yes** |
| [storySettings](sections/storySettings.json) | settings | Story settings | 8,440 B |  | no |
| [storyStarts](sections/storyStarts.json) · [entries](entries/storyStarts/INDEX.md) | content | Every story start | 533,092 B | 86 | no |
| [successLevelSettings](sections/successLevelSettings.json) | settings | Success level narration | 8,385 B |  | no |
| [tipSettings](sections/tipSettings.json) | settings | Loading tips | 8,795 B |  | no |
| [traitCategories](sections/traitCategories.json) · [entries](entries/traitCategories/INDEX.md) | content | Trait categories (races, powersets, roles, backgrounds ...) | 130,346 B | 13 | **yes** |
| [traits](sections/traits.json) · [entries](entries/traits/INDEX.md) | content | Every trait: races, powersets, roles, backgrounds and their narrator rules | 2,140,091 B | 1725 | no |
| [triggerDefinitions](sections/triggerDefinitions.json) · [entries](entries/triggerDefinitions/INDEX.md) | content | Every trigger: the clock, world arcs, events, travel, combat ... | 1,818,179 B | 1034 | no |
| [worldLore](sections/worldLore.json) · [entries](entries/worldLore/INDEX.md) | content | World lore entries | 791,853 B | 460 | **yes** |
| [worldVoices](sections/worldVoices.json) · [entries](entries/worldVoices/INDEX.md) | settings | Voice assignments | 272,792 B | 147 | **yes** |
