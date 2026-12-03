# Sections (12.03)

Every section of the world, as one file in [`sections/`](sections/). The big sections are also split
into one file per entry in [`entries/`](entries/). **content** and **settings** sections are safe to
copy into your own save; leave **meta** sections alone.

| Section | Category | What it holds | Size | Entries | Changed in 12.03 |
|---|---|---|---|---|---|
| [abilities](sections/abilities.json) · [entries](entries/abilities/INDEX.md) | content | Every power technique and ability, with unlock levels and effects | 853,675 B | 1154 | **yes** |
| [aiInstructions](sections/aiInstructions.json) · [entries](entries/aiInstructions/INDEX.md) | settings | Narrator and engine instruction blocks (story, NPCs, encounters, starts) | 205,827 B | 18 | **yes** |
| [areas](sections/areas.json) · [entries](entries/areas/INDEX.md) | content | Every area inside a location (v38 keeps areas as their own records) | 1,532,705 B | 1643 | **yes** |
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
| [factions](sections/factions.json) · [entries](entries/factions/INDEX.md) | content | Teams, agencies, empires, cults and other groups | 117,508 B | 123 | **yes** |
| [gameModes](sections/gameModes.json) · [entries](entries/gameModes/INDEX.md) | content | Play modes and their narrator rules | 72,373 B | 11 | **yes** |
| [gameplayMusicSettings](sections/gameplayMusicSettings.json) | settings | Gameplay music | 18,992 B |  | no |
| [heroesVersion](sections/heroesVersion.json) | meta | World schema version | 3 B |  | **yes** |
| [imageModelSource](sections/imageModelSource.json) | settings | Image model choice | 20 B |  | no |
| [imagePromptConfiguration](sections/imagePromptConfiguration.json) | settings | Image prompt routing for portraits and scenes | 15,090 B |  | no |
| [itemSettings](sections/itemSettings.json) | settings | Item categories, tiers and slots | 71,415 B |  | **yes** |
| [itemTypes](sections/itemTypes.json) · [entries](entries/itemTypes/INDEX.md) | content | Every item: gear, relics, consumables, materials, currency | 208,262 B | 302 | **yes** |
| [locationArchetypes](sections/locationArchetypes.json) · [entries](entries/locationArchetypes/INDEX.md) | content | Templates for generated locations | 39,305 B | 27 | no |
| [locationSettings](sections/locationSettings.json) | settings | Location rules | 263 B |  | no |
| [locations](sections/locations.json) · [entries](entries/locations/INDEX.md) | content | Every place, its areas, pictures and hidden info | 969,326 B | 274 | **yes** |
| [mods](sections/mods.json) | meta | Installed mods | 60 B |  | no |
| [nameFilterSettings](sections/nameFilterSettings.json) | settings | Name filter rules | 30,432 B |  | no |
| [narrativeEvents](sections/narrativeEvents.json) · [entries](entries/narrativeEvents/INDEX.md) | content | World arc events and side events | 183,908 B | 74 | **yes** |
| [narratorStyle](sections/narratorStyle.json) | settings | Narrator voice | 1,627 B |  | no |
| [npcTypes](sections/npcTypes.json) · [entries](entries/npcTypes/INDEX.md) | content | Types used for generated NPCs | 225,409 B | 84 | **yes** |
| [npcs](sections/npcs.json) · [entries](entries/npcs/INDEX.md) | content | Every character: profiles, stages, looks and hidden info | 2,305,208 B | 735 | **yes** |
| [objectives](sections/objectives.json) · [entries](entries/objectives/INDEX.md) | content | World arc objectives (the steps of the long arcs, v38 keeps them as their own records) | 12,673 B | 67 | **yes** |
| [otherSettings](sections/otherSettings.json) | settings | Miscellaneous numbers | 53 B |  | no |
| [premadeCharacters](sections/premadeCharacters.json) · [entries](entries/premadeCharacters/INDEX.md) | content | The premade player characters | 224,110 B | 92 | **yes** |
| [progressionSettings](sections/progressionSettings.json) | settings | Levelling cadence | 3,001 B |  | no |
| [questTriggers](sections/questTriggers.json) · [entries](entries/questTriggers/INDEX.md) | content | Quest progress triggers | 241,695 B | 338 | **yes** |
| [quests](sections/quests.json) · [entries](entries/quests/INDEX.md) | content | Every quest | 310,311 B | 257 | **yes** |
| [randomNames](sections/randomNames.json) | content | Random name pools | 5,180 B |  | no |
| [realms](sections/realms.json) · [entries](entries/realms/INDEX.md) | content | Earth, the cities, the star map, planets and dimensions | 50,794 B | 34 | **yes** |
| [regionArchetypes](sections/regionArchetypes.json) · [entries](entries/regionArchetypes/INDEX.md) | content | Templates for generated regions | 50,183 B | 40 | no |
| [regions](sections/regions.json) · [entries](entries/regions/INDEX.md) | content | Map regions on every realm | 751,019 B | 604 | **yes** |
| [relationshipStages](sections/relationshipStages.json) | settings | Relationship stages | 1,089 B |  | no |
| [resources](sections/resources.json) · [entries](entries/resources/INDEX.md) | settings | Health, Stamina and the species resources | 16,231 B | 4 | **yes** |
| [skillSettings](sections/skillSettings.json) | settings | Skill rules | 584 B |  | no |
| [skills](sections/skills.json) · [entries](entries/skills/INDEX.md) | content | Every skill | 199,880 B | 184 | **yes** |
| [storySettings](sections/storySettings.json) | settings | Story settings | 8,440 B |  | **yes** |
| [storyStarts](sections/storyStarts.json) · [entries](entries/storyStarts/INDEX.md) | content | Every story start | 532,517 B | 86 | **yes** |
| [successLevelSettings](sections/successLevelSettings.json) | settings | Success level narration | 8,385 B |  | no |
| [tipSettings](sections/tipSettings.json) | settings | Loading tips | 8,795 B |  | no |
| [traitCategories](sections/traitCategories.json) · [entries](entries/traitCategories/INDEX.md) | content | Trait categories (races, powersets, roles, backgrounds ...) | 129,722 B | 13 | **yes** |
| [traits](sections/traits.json) · [entries](entries/traits/INDEX.md) | content | Every trait: races, powersets, roles, backgrounds and their narrator rules | 2,050,130 B | 1670 | **yes** |
| [triggerDefinitions](sections/triggerDefinitions.json) · [entries](entries/triggerDefinitions/INDEX.md) | content | Every trigger: the clock, world arcs, events, travel, combat ... | 1,519,216 B | 972 | **yes** |
| [worldLore](sections/worldLore.json) · [entries](entries/worldLore/INDEX.md) | content | World lore entries | 769,313 B | 460 | **yes** |
| [worldVoices](sections/worldVoices.json) · [entries](entries/worldVoices/INDEX.md) | settings | Voice assignments | 269,411 B | 147 | **yes** |
