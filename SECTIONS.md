# Sections (11.28)

Every section of the world, as one file in [`sections/`](sections/). The big sections are also split
into one file per entry in [`entries/`](entries/). **content** and **settings** sections are safe to
copy into your own save; leave **meta** sections alone.

| Section | Category | What it holds | Size | Entries | Changed in 11.28 |
|---|---|---|---|---|---|
| [abilities](sections/abilities.json) · [entries](entries/abilities/INDEX.md) | content | Every power technique and ability, with unlock levels and effects | 609,085 B | 1146 | **yes** |
| [aiInstructions](sections/aiInstructions.json) · [entries](entries/aiInstructions/INDEX.md) | settings | Narrator and engine instruction blocks (story, NPCs, encounters, starts) | 207,744 B | 18 | **yes** |
| [arcs](sections/arcs.json) | content | Long story arcs | 3 B |  | no |
| [attributeSettings](sections/attributeSettings.json) | settings | Attributes and their modifiers | 1,039 B |  | no |
| [authorSeeds](sections/authorSeeds.json) | content | Writing-style seeds for the narrator | 7,082 B |  | no |
| [characterArchetypes](sections/characterArchetypes.json) · [entries](entries/characterArchetypes/INDEX.md) | content | Templates for generated characters | 77,629 B | 58 | **yes** |
| [characterCreationMusic](sections/characterCreationMusic.json) | settings | Music used during character creation | 10 B |  | no |
| [characterCreationSettings](sections/characterCreationSettings.json) | settings | Character creator steps and options | 74 B |  | no |
| [combatSettings](sections/combatSettings.json) | settings | Damage types and combat rules | 2,912 B |  | **yes** |
| [compatibilityRevision](sections/compatibilityRevision.json) | meta | Voyage layout revision | 3 B |  | **yes** |
| [death](sections/death.json) | settings | What happens when a character goes down | 3,913 B |  | no |
| [encounterElements](sections/encounterElements.json) · [entries](entries/encounterElements/INDEX.md) | content | Building blocks for generated encounters | 10,982 B | 26 | no |
| [endGame](sections/endGame.json) | settings | Ending narration | 539 B |  | no |
| [factions](sections/factions.json) · [entries](entries/factions/INDEX.md) | content | Teams, agencies, empires, cults and other groups | 99,525 B | 123 | no |
| [gameModes](sections/gameModes.json) · [entries](entries/gameModes/INDEX.md) | content | Play modes and their narrator rules | 90,160 B | 11 | **yes** |
| [gameplayMusicSettings](sections/gameplayMusicSettings.json) | settings | Gameplay music | 18,992 B |  | no |
| [heroesVersion](sections/heroesVersion.json) | meta | World schema version | 3 B |  | no |
| [imageModelSource](sections/imageModelSource.json) | settings | Image model choice | 20 B |  | no |
| [imagePromptConfiguration](sections/imagePromptConfiguration.json) | settings | Image prompt routing for portraits and scenes | 15,090 B |  | no |
| [itemSettings](sections/itemSettings.json) | settings | Item categories, tiers and slots | 71,410 B |  | **yes** |
| [itemTypes](sections/itemTypes.json) · [entries](entries/itemTypes/INDEX.md) | content | Every item: gear, relics, consumables, materials, currency | 147,136 B | 302 | **yes** |
| [locationArchetypes](sections/locationArchetypes.json) · [entries](entries/locationArchetypes/INDEX.md) | content | Templates for generated locations | 39,305 B | 27 | no |
| [locationSettings](sections/locationSettings.json) | settings | Location rules | 263 B |  | no |
| [locations](sections/locations.json) · [entries](entries/locations/INDEX.md) | content | Every place, its areas, pictures and hidden info | 2,189,287 B | 274 | **yes** |
| [mods](sections/mods.json) | meta | Installed mods | 60 B |  | no |
| [nameFilterSettings](sections/nameFilterSettings.json) | settings | Name filter rules | 30,432 B |  | **yes** |
| [narrativeEvents](sections/narrativeEvents.json) · [entries](entries/narrativeEvents/INDEX.md) | content | World arc events and side events | 165,893 B | 74 | **yes** |
| [narratorStyle](sections/narratorStyle.json) | settings | Narrator voice | 1,627 B |  | no |
| [npcTypes](sections/npcTypes.json) · [entries](entries/npcTypes/INDEX.md) | content | Types used for generated NPCs | 209,104 B | 84 | **yes** |
| [npcs](sections/npcs.json) · [entries](entries/npcs/INDEX.md) | content | Every character: profiles, stages, looks and hidden info | 2,106,302 B | 733 | **yes** |
| [otherSettings](sections/otherSettings.json) | settings | Miscellaneous numbers | 53 B |  | **yes** |
| [premadeCharacters](sections/premadeCharacters.json) | content | The premade player characters | 201,036 B |  | **yes** |
| [progressionSettings](sections/progressionSettings.json) | settings | Levelling cadence | 3,001 B |  | no |
| [questTriggers](sections/questTriggers.json) · [entries](entries/questTriggers/INDEX.md) | content | Quest progress triggers | 51,055 B | 96 | **yes** |
| [quests](sections/quests.json) · [entries](entries/quests/INDEX.md) | content | Every quest | 261,422 B | 254 | **yes** |
| [randomNames](sections/randomNames.json) | content | Random name pools | 5,180 B |  | no |
| [realms](sections/realms.json) | content | Earth, the cities, the star map, planets and dimensions | 46,256 B |  | **yes** |
| [regionArchetypes](sections/regionArchetypes.json) · [entries](entries/regionArchetypes/INDEX.md) | content | Templates for generated regions | 50,183 B | 40 | no |
| [regions](sections/regions.json) · [entries](entries/regions/INDEX.md) | content | Map regions on every realm | 624,537 B | 604 | **yes** |
| [relationshipStages](sections/relationshipStages.json) | settings | Relationship stages | 1,089 B |  | no |
| [resourceSettings](sections/resourceSettings.json) | settings | Health and other resources | 15,372 B |  | **yes** |
| [skillSettings](sections/skillSettings.json) | settings | Skill rules | 584 B |  | no |
| [skills](sections/skills.json) · [entries](entries/skills/INDEX.md) | content | Every skill | 168,424 B | 183 | no |
| [storySettings](sections/storySettings.json) | settings | Story settings | 8,412 B |  | **yes** |
| [storyStarts](sections/storyStarts.json) · [entries](entries/storyStarts/INDEX.md) | content | Every story start | 509,366 B | 86 | **yes** |
| [successLevelSettings](sections/successLevelSettings.json) | settings | Success level narration | 8,385 B |  | **yes** |
| [tipSettings](sections/tipSettings.json) | settings | Loading tips | 8,331 B |  | no |
| [traitCategories](sections/traitCategories.json) · [entries](entries/traitCategories/INDEX.md) | content | Trait categories (races, powersets, roles, backgrounds ...) | 115,358 B | 12 | **yes** |
| [traits](sections/traits.json) · [entries](entries/traits/INDEX.md) | content | Every trait: races, powersets, roles, backgrounds and their narrator rules | 1,636,995 B | 1656 | **yes** |
| [triggerDefinitions](sections/triggerDefinitions.json) · [entries](entries/triggerDefinitions/INDEX.md) | content | Every trigger: the clock, world arcs, events, travel, combat ... | 1,177,726 B | 954 | **yes** |
| [worldLore](sections/worldLore.json) · [entries](entries/worldLore/INDEX.md) | content | World lore entries | 680,998 B | 460 | **yes** |
| [worldVoices](sections/worldVoices.json) · [entries](entries/worldVoices/INDEX.md) | settings | Voice assignments | 209,426 B | 147 | **yes** |
