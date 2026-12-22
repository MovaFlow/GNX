# Changelog

## Unreleased

### New Features

- GNX intro at boot: after the Bad Color Palette and editor logos, the GNX logo fades in and spins for 3 seconds, then the menu opens.
- Mod sets per save: loading a save made with other mods than are on now (missing ones, or extra ones such as a vanilla save while mods are on) offers MATCH, which turns on exactly the mods the save was made with, turns the others off and loads it. The MODS menu has ALL ON and ALL OFF. Asked for by Zapp3d (Mayor).
- Several monsters on one captive: in a cell with `physical.prisoners`, a seat's `places` list gives one captive a monster at each of those places, all playing with her at once. She follows the first of them that is there (her phase and frame are its), the others play their own strips over her, each one pays, and `preg_places` decides which of them can make her pregnant. Asked for by Mav.
- One monster for several captives: in a cell with `physical.prisoners`, seats with the same `place` share one monster place, so two or three captives play with a single monster at once and are each paid when it leaves. `physical.shared_preg` decides who may get pregnant then: `"each"` (default), `"one"` (one of them at random) or `"none"`.
- Standard and XL underground pits: an underground cell (`ug_breed`) can be standard or XL size with `"ug_size"`, built on a slot of that size; it brings its own wall, floor and tentacle, since GNX's are made for big cells. Asked for by Grandmaster Of Ein.
- Mod pages in the in-game guide: a mod's `guide.json` (manifest key `guide`) adds buttons to a new MODS tab of the guide; each opens its pages in the dialogue box, with a speaker and portrait. Asked for by PJ.
- Dialogue log: settings > DEBUG > DIALOGUE lists the dialogues seen in the save (story, tutorial, bosses, mod quests), newest first, and plays one again in the dialogue box without completing or firing anything. Asked for by That_Pyra_Main.
- Captive guide: settings > DEBUG > CAPTIVES lists the base game's classes and every mod's, each with her head, a `lore` text (new class key), the monster each type of father gives with her (`?` until it happened once) and the cells made for her. Asked for by Uzi, NoelProel, Grandmaster Of Ein and Thorgrom.
- Cell sound types: a cell with `"sfx_type": "none"` plays no moans or orgasm clips, and `"sfx_type"` can name a sound set of your own (`sfx_sets` in sounds.json) whose `thrust`, `finish` and `slap` clips replace the moans, the orgasm clip and the slap sounds in that cell. Asked for by Pyrokine.
- Breed and birth counter: every captive counts how often she got pregnant and how often she gave birth. Her hover window in a cell or the prison shows `BRED n  BIRTHS n`, and the counts are saved with her. Asked for by GOO MAX.
- Move a floor anywhere: MOVE on a floor's starting pillar (after UP and DOWN) opens a number pad; OK moves the floor to that place and the floors in between shift by one, keeping their order. While a slot menu or the pad is open, every floor shows its number (FLOOR 1 at the top). Asked for by Grandmaster Of Ein.
- Repeatable raid loot: a loot entry with `"repeat": true` can drop on every raid; it is never used up and the chest count leaves it out. `"chance"` (1-100) makes an entry drop less often. Asked for by Dalith.
- Worker cells: a cell with `worker` calls monsters from its floor to work in it. Each walks in, works for `work_frames` while its place draws the `art`, then goes home, and the cell's new `on_work` triggers run (make food, milk, items, gold...); `on_work_start` runs when it arrives. Several workers at once with `places`; with `when` the cell takes no captive (pump houses, forges, kitchens) or has workers beside its captive's scene; `behind` draws them behind the cell. A cell turned off sends its workers home. See GNX_MODDING 29.8. Asked for by Ian.

### Bug Fixes

- Crash "mood_shift_y not set" in obj_mon's draw: some monsters (the M.PRESS goblin among them) had no mood bubble offset, so a mood bubble on them, from a mod's `mood` side effect or an angry goblin, stopped the game. Every monster now has one, saves included. Found by Cody56, narrowed down with Thiatyr.
- The HOME and LOOP rows of a cell's window showed the dark button when on and the lit one when off, the opposite of the game's own rows. They now show lit when on. Found by NoelProel.
- Tools: `unlock_raid` now shows the raid button at once (before, it only showed after a reload), and `unlock_breeds` also lists mod classes in the breeding tips. A toggle saved ON (such as MOOD LOCK) now gets its effect back when the save loads; before, it showed ON but did nothing until clicked off and on. Found by Dark Doomers.

## v1.6.1

### New Features

- Travel type `"none"`: a map mod's `map_info.travel` can be `"none"`. Nothing (gold, food, monsters, prisoners) is taken along on a trip to or from that map, whatever the other map allows; items still travel. `raise_travel` with `"simple"` or higher lifts it. A `travel` value GNX does not know is now a mod error (it still works as `"simple"`). See GNX_MODDING.md sections 21.2 and 21.4.
- Squirt and splash per monster placement: `physical.place_fx` gives each placement of a cell its own squirt and splash spot, or none (`false`). The squirt comes from the placements with a monster inside, an ejaculation's from its monster's placement, the splash from the placements used in the scene. Asked for by B-Imp.
- Item costs for cells: `item_price` makes a cell cost items on top of its gold, such as a mod item dropped by a raid, or COW BELL, HELL ORB and MILK (of any grade or a set `lvl`). The build button needs every item; the price tag shows each one with its icon, and `have/need` when short. The cell remembers what it took (saved), and selling it gives back `refund` of each (default: all), shown as floating item icons. COPY DOWN takes the items of every cell it copies (none with FREE COPY). Works through a patch on vanilla cells too. Guide 8.8.
- **Art that changes during play:** `sprite_replace` can be a list of blocks, each with quest conditions, so a game sprite changes while the game runs: a new shop icon from day 2, other art on one map, a look a quest unlocks with a state key. The last block that holds wins; when none holds, the sprite shows what it showed before. Classes and cells get the same with `sprite_variants` next to their `sprites`: its keys are keys of `sprites`, and a value is a file, fields laid over the key's own entry, or `{"atlas": "<entry>"}`. Keys packed in the mod's atlas change in place, without a copy, when the variant's art is packed in the same atlas. State changes show at once, other conditions within a second. The old object form of `sprite_replace` works as before. See GNX_MODDING 5.10.
- Cells left out of the build menu per map: `disabled_cells` in `manifest.json` lists cells the player cannot build on the maps the mod loads on, or on one map with `{ "<map>": [cells] }` (for a mod on the village and its own map). Vanilla cells by number, mod cells as `"mod.NAME"` or the mod's own `"NAME"`. The cells stay unlocked and show on other maps; cells already built keep working. See GNX_MODDING 21.5.
- A class kept to its own cells can be freed by a quest: `free_cells_when` (a quest condition, such as a state the quest sets) lifts `only_listed_cells` while it holds. The save keeps it with the mod's state. For a captive who starts in one cell and is allowed everywhere as a reward. See GNX_MODDING 6.3. Asked for by Dalith.
- More floors on a map without the Tower: `map_start.floors_allowed` and the quest side effect `allow_floors` let the raid shop sell floors up to that count (10 at most) without the Tower's conditions, at the usual price. Kept per map. Asked for by PJ.
- Music per map, track by track: sounds.json `music.drop_vanilla` leaves single game tracks (1-3) out of the rotation where the mod loads, with or without tracks of its own. If nothing would be left to play, the game's tracks play. Guide 18.9. Asked for by PJ.
- GNX DEBUG toggle SELL ANY: the trader buys every captive sold one by one, for a player stuck with captives that no class rule lets him sell. Asked for by PJ.
- Custom monster types in TRANSFER: the TRANSFER cell's `mon_types` (a patch of the vanilla cell) chooses which monsters carry captives, in order of preference; a custom type `like` a hobgoblin can carry, with its own carry walk and pole (`monsters.json` keys `carry` and `log`). Without `mon_types` hobgoblins carry, as before. Guide 28.2 and 28.5. Asked for by MyDude.
- Custom monster types in PATROL, and one type for both jobs: PATROL's `mon_types` (a patch of the vanilla cell) chooses who patrols, ogre-like types patrol with their own walk (`monsters.json` key `patrol`), and `"jobs": ["carry", "patrol"]` lets one type do the job of the other monster too: it carries with the hobgoblin's code in a TRANSFER and patrols with the ogre's in a PATROL, and stays its `like` everywhere else. Guide 28.2 and 28.5. Asked for by MyDude.
- Moving captives between cells (guide 29.6): the side effect `send_captive` moves a cell's captive into the nearest empty cell of a type, by the game's own drop rules, for example a pregnant captive to a birth cell at the end of a scene. Asked for by CBT_Survivor.
- Cell timers and nearby milking (guide 29.1, 29.6): `triggers.every` runs side effects every N frames for each built cell, with or without a captive; the side effect `milk_nearby` milks the captives in the cells around it, as the tentacle CLEAN cleans them. Asked for by CBT_Survivor.
- Monsters among a cell's layers (guide 9.4): a `physical.layers` entry `[14, placement]` draws that placement's monster at that point, behind or in front of the captive, and sets which of two monsters covers the other. Asked for by B-Imp.
- Shrine food and DRINK for mod cells (guide 9.10): `food_every` gives food on a timer like R.SHRINE, `"like": "DRINK"` lets a standard cell work as a DRINK cell (goblins come to drink, food on leaving, milk refill, TRANSFER). Asked for by Pyrokine.
- Cells that use up and make resources (guide 29.6): a cell's `scene_requires` (conditions) holds its scene back until they hold, so a cell can need an item, food or milk to work. New side effects `add_milk` (by grade; a negative amount takes milk) and `unlock_prop`, new conditions `food_gte` and `milk_gte`, for cell triggers and quests. Asked for by Pyrokine.
- A mod cell's blueprint now has the colour of its build category, as in the base game (standard blue, big, XL and underground red, tentacle green, `b_other` special). Before, every mod cell showed the shrine marble. Asked about by PJ.
- The `Mod loading problem(s)` box ends with the GNX and game versions (`GNX 1.6, game 1.40`), so a screenshot shows which builds it came from. Asked for by Dalith.
- Breeding keys for classes: `always_preg` (every pregnancy succeeds, as Morrigan), `birth_class_by_father` (the child's troop type follows the father, also under `preg_mon_type_override`), `birth_count` (several children per birth, with a chance for each extra one) and `milk_by_father` (the milk level moves with the father's type). The father of a pregnancy is kept for classes that use these keys. Guide 14.3.1. Asked for by Thorgrom.
- Worker monsters: `"mood": false` in `monsters.json` keeps a type's monsters from changing the nest's mood (carrying, wandering without a cell, dirty cells). A type no cell names already never has sex. Asked for by MyDude.

### Bug Fixes

- A mod cell with `physical.dirt_fix_inc` or `death_fix_inc` now gives the effect back when it is sold; before, it lasted until the game was reloaded.
- `add_food` with a negative amount now stops at 0 food; before, food could go negative.
- A `\n` in dialog text now starts a new line in the textbox; before, the text after it was laid out wrong (mangled). Each line wraps by width as usual. Found by PP-Grafter.
- `gnx_pack_strips.py` (and `build_mod.py`'s check) now packs the sprite folders of `props.json` and `items.json` too; it only read `cells.json` and `classes.json`, so a prop or item sprite given as a folder of frames stayed unpacked. Found by B-Imp.
- The tutorial no longer stops after "Build a 'WALL 1' type cell." when a mod quest is in the quest list: its hidden next step waited for an empty list, so a mod quest added before or during the tutorial held it back for good. Fixed by Green.
- A special class with no clothing map (`clothing_standard`, `clothing_big`, `clothing_tent`, `clothing_giant`) crashed the game in a vanilla captive cell (`clothing_standard not set before reading it`) or was drawn with vanilla code in big and tentacle cells. She is now kept out of every cell that draws the captive from her clothes, on every way in (drag, transfer, prison refill); cells that draw her themselves (`fixed`, `class_map`) or list her in `required_class` still take her. Reported by Dalith.
- When an intermission ended, one frame showed the wrong picture before the next phase: in a tentacle scene, the idle between `idle_start` and the slow loop; elsewhere, the intermission's first frame. The next phase now starts in the same frame. Reported by Dalith.
- Docs: the `sprite` row of the items table says that an item picture without `xorig` / `yorig` is centred in its slot since 1.6 (on 1.5.x, set them to `"center"` / `"middle"`). Reported by Dalith.

## v1.6

**Game version:** 1.40

### New Features

- **Several captives in one cell** (`physical.prisoners`): a cell holds two or three captives, each in her own seat with the monster of her own place: her own start, loop and ejaculation, pay and pregnancy roll, head, drop spot and MOD window, drawn with her own `human_spr` or one picture per phase, with `loop_solo` for a pair alone in its loop. Saves keep every seat; a save whose cell lost seats (or its mod) sends those captives to the prison. `remove_spent` and cell triggers (`on_mon_enter`, `on_ej`, phase actions) work seat by seat, with that seat's captive. `loop_variants` work with seats: each seat picks its own variant, and a variant's `prisoners` gives the seats their loop art. HOME works per seat: TRANSFER brings a captive back into her own seat while the other seats stay busy. Tentacle seats (`tent_loop`): a seat's own tentacles play the tentacle scene, make her pregnant with the cell's `tentacle_type` and let `monsters_join` monsters join that seat; a pregnant captive is carried to a BIRTH cell. See GNX_MODDING.md section 11.6. (Mav)
- **Mod item names in saves:** a save names every mod item number its records hold (inventory, raid bag, quest rewards, stage loot, raid shop), and a load or a trip checks them: when the mods or their order changed so that a number means another item, the log says which records changed meaning (nothing in the save is changed). Saves made before this have no names; the next save writes them. (Mav)
- **Tower lures:** an item with `tower_lure` (`class`, `guaranteed` 0-5, `chance` 0-100) makes the Tower bring that captive while the player holds it: `guaranteed` enemies of each Tower fight are surely her and each other one has `chance` in 100 to be her, once her boss is beaten (or her `tower_boss_condition` holds). The raid on those enemies spends one item. See GNX_MODDING.md section 25.3. (Mav)
- **Mod items in the raid shop:** an item with `shop` (`condition`, `charges`, `price`) is offered among the blueprints while its condition holds; a purchase gives `charges` items. See GNX_MODDING.md section 25.3. (Mav)
- **Tower quest conditions:** `tower_floor_every` (the last raid took the Tower to a multiple of `value`) and `tower_climbed_gte` (floors climbed; in a quest's completion since the quest appeared). `tower_floor_gte` and `tower_climbed_gte` show their progress in the quest text, e.g. `(7/10)`, and a count written as text (`"10"`) is read as a number. See QUESTS_SCHEMA.md. (Mav)
- **Cell triggers:** a cell's `triggers` reacts to what happens in the nest (a monster arriving or leaving, a scene or phase starting or ending, births, milking, the quest hooks, events other mods emit) with conditions and side effects. See GNX_MODDING.md section 29 and QUESTS_SCHEMA.md. (SoupGit, PR #9)

### Bug Fixes

- Loading a save puts one monster in each place of a cell. A cell whose mod now has another number of places (`max_mon_num`) gets that number; a monster saved in a place the cell no longer has, in a place another one holds, or with a damaged place number walks out of the cell after the load instead of stacking on a place or stopping the load. Carriers and patrols keep their task. Before, two monsters on one place of a two-place cell both stayed. A cell monsters join (`monsters_join`) keeps its places' scene state. (Mav)
- A mod cell on the tentacle scripts no longer stops the game after a save is loaded in the middle of its fast loop ("Variable Index [0] out of range" in scr_create_sq_effect); `extra_spawn_part` is no longer needed for that.
- A new special class with no `clothing_standard`, `clothing_big` or `clothing_tent` stops the game as soon as she enters a vanilla cell (only the self-test showed it). The log warns at load now: keep her out of vanilla cells or give her her own clothes.
- Misses that were silent are mod errors now: a raids.json stage with an empty `label` (its id is shown), an `on_discover` that names no event, and a `map_start` prisoner whose class names no class (class names are case-sensitive). A class `hand_color` that names no sprite gets a log warning.
- The schemas accept `"middle"` for `xorig` and `"center"` for `yorig`, as GNX always did.
- A save made on a mod's map, loaded from the menu, came back with the village's map art, without that map's raids, and with the shop, trader and stages of the village; travelling away and back fixed it. Loading such a save now loads the mods for its map, as a trip there does. The same mismatch kept a village-only mod (the Christmas mod) on a mod map after a load, though a trip there leaves it out.
- Moving the shop or the trader low on a mod's map (`map_info.shop` / `trader`) gave a mod error about a level bar they do not have.
- A `"like": "tentacle"` monster type got a counter in the nest's top bar; like the game's tentacles, it never walks in, so it has none now.
- A `sprite_replace` frame folder with a gap in its numbers (milk_1, _2, _4) put the frames after the gap one place too early. Files now go to the frame their number names; a missing number, and any frame past the last file, keeps the game's own art, so a folder can replace only some frames.
- `human_spr` `phase_birth_ej` in a cell that cannot play it (human_spr mode other than `fixed` or `class_map`, or no GIANT birth scripts) was ignored without a word; it is a mod error now.
- Memory: every load (a trip, a load from the menu, APPLY in the mod menu) baked the ring glows of props again and kept the old ones until the game closed, and every trip left the game's lists of the map it left behind. Both are freed or reused now.
- A custom monster type in a GIANT cell no longer stops the game when the cell is drawn past the start of its scene: it is drawn as the type it is `like`. (Mav)
- In a breed-and-birth cell with several monster places, the birth starts only when the last monster has left. (Mav)
- Mod item pictures without their own origin sit in the middle of their slot, like the game's items, in the inventory, the shop and the raid rewards. (Mav)
- The underground part of a cell (below the floor line) takes clicks, the hover highlight and a dropped captive. (Mav)
- In a tentacle cell with `tentacle_type`, `by_mon_type` voices use the cell's tentacle type; a custom type with no `by_mon_type` entry of its own uses its `like`'s. (Mav)
- A mod with `season_notice` is left out of the MODS menu before its first season only if it holds nothing but seasonal art; a mod with cells, classes, quests or items stays listed, and so does one with a loading problem. (Mav)
- New log warnings (the mod still loads): `season_notice` without valid `active_dates`; an `active_dates` date that is no day of the year; `tent` or `tent_ej` on a monster type that is not `like` tentacle (that sheet is left out); `tentacle_type` in an underground cell, where it does nothing. (Mav)

## v1.5.6

**Game version:** 1.40

### New Features

- **Many more strips before mods turn invisible:** mod strips load with one texture per strip instead of one per frame, so the game's limit of about 32,700 is reached far later (four strip mods from the test set went from 19,964 to 643). They load in the background with less memory (a boot with those four mods: about 240 MB instead of 1 GB); the title screen waits for them. A damaged strip PNG is now a mod error instead of a possible crash. The old loading stays available with `-gnx-sync-strips` or an empty `GNX_mods/sync_strips.txt`. The MODS page and the limit error now say textures. See GNX_MODDING.md section 5.8.
- **Cells that let spent captives go:** a cell with `"remove_spent": true` in `physical` lets a captive who can no longer get pregnant leave the game when a scene ends there, instead of staying or going to the frog shrine. Bosses and special classes stay unless the cell also has `"remove_bosses": true`. Works on vanilla cells through a patch. See GNX_MODDING.md section 9.9.
- **Monsters joining tentacle cells:** a cell on the tentacle scripts with `"monsters_join": true` calls monsters while the tentacles are busy; each plays its own scene next to them, as in independent places, and leaves. `join_preg` says who may make her pregnant there: the tentacles (default), the monsters, or both. The tentacles' child is born in the cell; a monster's child in a BIRTH cell, where TRANSFER hobgoblins carry her (or the player drags her). Works on the vanilla tentacle cells through a patch, and on underground pits (tentacles in the pit, monsters on top, each on its own clock). See GNX_MODDING.md section 9.11.
- **Shop upgrades in `map_start`:** a map mod's first visit can start with raid shop upgrades already bought: `prison` (5 to 66 places), `range`, `troop_size`, `cages` and `cart_speed`. The prison grows before the `prisoners` go in, so a map can start with more than 5. See GNX_MODDING.md section 21.
- **Raise a map's travel tier during play:** the quest side effect `raise_travel` (`"map"`, `"travel": "advanced"` or `"complex"`) opens the TROOPS or CAPTIVES tab of a mod map's travel for good, so a map can start apart and open up later. See QUESTS_SCHEMA.md.
- **Girls who pay more in some cells:** the class key `cell_bonus` raises or lowers the gold and mood a class pays in the cells it lists (`{"cells": [11], "gold": 0.5}` = +50 % gold in DRINK). Vanilla girls take it through an override. See GNX_MODDING.md section 8.6.
- **Random loop poses:** a mod cell can list `loop_variants`, other loop poses for the captive and the monsters; each loop picks one at random (weights), and the pick holds through its ejaculation. See GNX_MODDING.md section 10.11.
- **Longer births in breed-and-birth cells:** a cell on the GIANT birth scripts takes `frames.birth` and `birth_rounds` for its labour, and a `human_spr` table `phase_birth_ej` (with `frames.birth_ej`) plays her own art after the labour before the newborn comes out. A monster cell that lists the tentacle or underground birth scripts now gets a mod error pointing to the GIANT ones. See GNX_MODDING.md section 9.5.
- **Shop and trader on a map mod's map:** `map_info.shop` and `map_info.trader` hide, move or re-skin them on that map, show them only while a condition holds (a quest can reveal them), and give the trader its own classes. See GNX_MODDING.md section 27.6.
- **Home cell:** a HOME row in the cell window makes that cell a captive's home: after a birth, milking or recovery, TRANSFER carries her back to it instead of the nearest free cell, when it is free and in reach. See GNX_MODDING.md section 9.4.
- **Repeat a scene:** the cell key `scene_repeat` keeps a monster for several rounds of the loop and ejaculation, each round paying gold and mood like a finished scene. Players get a LOOP switch in the cell window of most breed and pleasure cells, vanilla ones too: the monster stays and the scene repeats until it is turned off. See GNX_MODDING.md sections 9.4 and 9.9.
- **Lock a class again:** the quest side effect `lock_class` undoes `unlock_class`, so a class can leave the raids (or a boss stay uncatchable) until a later quest unlocks her again. See QUESTS_SCHEMA.md.

### Bug Fixes

- The game crashed ("local variable _mon_spr_head_l not set", in scr_draw_slot_giant) when a GIANT cell with an ogre or tentacle past its start came on screen while a monster swap applied (`mon_sprite_swap`, `monster_art`, or GNX Christmas set to ALL YEAR). Since 1.5.3.
- A cell no monster comes to (`max_mon_num` 0) that keeps the underground or tentacle birth scripts, such as an underground display cell that only changes `scr_idle`, was reported as a mod error ("only works with scr_idle ...") although nothing can hang there. Seen with py_more_cells 3.5 (DISPLAY G).

## v1.5.5

**Game version:** 1.40

### Bug Fixes

- Selling a slot built left of a floor's entrance (build side on the left) also removed the entrance, so the floor lost its controls: no FLOOR menu, no up/down, and COPY DOWN no longer worked on it. The sale now takes that slot's own passage, on its left. Saves where an entrance was already lost get it back on load: the floor's first passage becomes the entrance again, in the same style.

## v1.5.4

**Game version:** 1.40

### New Features

- **Tentacle monster types:** a `monsters.json` type can be `"like": "tentacle"` (refused in 1.5.3). Like the game's tentacles it has no walking body: it is a troop count with its own numbers, raid rows, skills and food. A tentacle cell with `"tentacle_type": "<name>"` (a vanilla tentacle cell through a patch, or a mod one) breeds it: captives get pregnant with that type there, and its moving tentacle is drawn with the type's new `tent` / `tent_ej` art, else tinted. A cell that lists a tentacle type in `mon_types` gets a mod error. See GNX_MODDING.md section 28.10.
- **Several cells files:** the manifest's `"cells"` can be a list, `["cells1.json", "cells2.json"]`, loaded in that order, so a big cell mod can split its cells over several files. `build_mod.py`, the strip packer and the manifest schema take the list too. See GNX_MODDING.md section 4.4.
- **Breed and give birth in one cell:** any cell whose `scr_h` ends with `scr_slot_h_giant_birth` and `scr_slot_h_giant_birth_ej` (as the vanilla GIANT cell) now goes on to the birth when the monster leaves a pregnant captive. Before, only the GIANT cell did; a mod cell's scene ended after the ejaculation and never reached the birth. See GNX_MODDING.md section 9.5.
- **Cell names on hover:** with the mouse on a built cell that holds no captive, its name is written over it, in the player's language, mod cells included. It keeps its size at every zoom, and is not shown while the mouse is on the counters, the clock or the other parts of the screen's frame. Also while dragging a captive over a cell she can go into.
- **Re-skins drawn from an atlas:** a `sprite_replace` entry can be `{"atlas": "<entry>"}`: the art in the mod's atlas is drawn in place of that captive's game sprite, with no sprite frames used (they count three times otherwise), so a mod can dress every girl. Atlas frames can be trimmed: `ox` / `oy` per frame and `w` / `h` per entry in `uv.json`. See GNX_MODDING 5.9 and 20.3.
- **Frog shrine on or off per floor and per cell:** the FLOOR menu of an entrance has FROG: ON / OFF on floors with an F.SHRINE. Off, the shrine swaps no captive of that floor. Pressing it sets every cell of the floor; a cell can then be set apart with the frog row of its window (dark, crossed out frog = no swap). Cells kept out have a crossed out frog next to the captive's head (hidden with the heads). Saved, and moved with the floor.

### Bug Fixes

- A captive whose face sat under the scroll bar (right edge of the screen, zoomed out) was hard to drag out of her cell: the press went to the scroll bar. Only the bar's handle takes the mouse now; the rest of its track leaves the press to the game (the mouse wheel and camera drag still scroll).
- Monsters piled up on a cell past its places (WALL 1 with 4 to 8, G.BANG 1 with 3 and more) and stood there overlapping. It hit cells that stand in for the cells of a removed mod: their rebuild was repeated on every load, each time emptying the cell's list while its monsters stayed, adding its places again, and putting a new peasant in if a captive had been there when the mod was removed. Such a cell is now rebuilt once. Saves that already have it are put right when they load: the extra monsters walk out.
- Loading a save with a cell mod removed could drop the wrong monsters (other cells' ones) and keep those of the removed cells. The monsters of the removed cells are the ones dropped now.
- Mod cells showed "-1" as their name when the game was not in English: in the CUSTOM build list, as the cell window title, in item names and in quest rewards. The game's name tables list only vanilla cells; a mod cell now shows its own name (translated when the mod has a lang file).
- Raid map: a stage button showing a vanilla stage's picture (a mod stage's or a map's `"icon": 0-4`) turned into the Village's picture once clicked, until the map was opened again. It keeps its picture now.
- Swapping two captives could put a girl into a cell that does not allow her. Dragging a girl out of a cell with its own class list (`required_class`, such as a mod's TVs or MILK BAR) onto an occupied cell sent the other girl into that cell, whatever her class. The swap is now refused unless she is allowed there (the cell's list and her `only_listed_cells`).

### Removed

- Unused GMLC helper scripts are removed from the build (11 files, called by nothing).

## v1.5.3

**Game version:** 1.40

### New Features

- **Custom monster types** (`monsters.json`, manifest key `monsters`): a mod adds a monster type, such as a wolf, with its own name, raid strength, food, walking speed, raid rows, raid skills and art. The smallest type is `{"wolf": {"like": "goblin"}}`: it behaves as a goblin, walks in a blue tint until it gets art, and draws the art of the game monster it is `like` (goblin, hobgoblin or ogre). Mods name types in their JSON (`mon_types`, `mon_placements`, `by_mon_type`, `preg_mon_type_override`, `birth_class`, `birth_spr`, `spawn_mon`, `map_start` troops); the numbers 0-3 keep meaning the game's four and a number from 4 up is a mod error (modding guide 28). Format and ideas by Mav.
- **Saves and removed mods for custom types:** a save keeps each custom type under its name, so adding or removing other mods does not mix up the monsters. When a type's mod is off, its counts, levels and experience wait in the save and come back with the mod; its live monsters leave the board, formation rows are refunded, and pregnant captives and newborns become the type's `like`. The MODS page counts a mod's monsters, so the load page warns about a removed mod that holds some.
- **Custom types in the game's screens:** SPAWN > MONSTERS lists every type, the top bar shows the unlocked ones while they fit, the raid window pages its categories by 4 with arrows, and the travel selector pages troops by 4 and carries them by type name. A type is offered only when its mod loads on the destination map, and a village mod's cell may name the type of a map mod.
- **Custom types in a cell's `monster_art`:** a block named after the type (`"wolf"`) gives it its own art per phase; without one it draws its `like`'s block. Class and manifest `monster_art` do not take custom names (a mod error): `goblin.*` there re-skins a wolf that draws goblin art.
- **Custom types and sound:** the sound species is the type's name (`sounds.json` ambience `species` and `by_mon_type` voices); a custom type with no clips is silent and the other species keep playing. Raid victory and defeat lines count custom types like the game's.
- **`monsters.json` art and placement keys:** `icon`, `heads` and `infant_head` strips with no `xorig` / `yorig` take the origin of the game sheet they replace (`spr_mon_icon`, `spr_mon_icon_head`, `spr_infant_ui_head`); sprites take `shift_x` / `shift_y` in pixels; a type takes `mood_shift_x` / `mood_shift_y` for its mood bubble. `raid_cat_spacing` from older wolf builds is accepted and ignored, with one `[GNX-INFO]` line per mod.
- Quest dialogs with their own music: an event's `music` key (an OGG file in the mod's `sounds/` folder) plays in a loop while its dialog is open. The gameplay track is paused and goes on where it stopped once the dialog closes. A missing file is a mod error.
- Quest condition `tower_floor_gte`: the highest Tower floor reached >= `value`, e.g. a quest firing once Tower floor 10 is won (`floor_gte` counts the nest's floors).
- GNX DEBUG > NEW VOICES (tool action `reroll_voices`): every captive gets a new moan voice, picked as when she first got one. Captives keep their voice, so a moan mod installed or updated later was heard only from new captives.

### Bug Fixes

- A patch that changed only `mon_types`, or only `mon_placements`, of a cell that names a custom monster type raised a mod error; it no longer does.
- A patch from a map mod that resolves the pending custom type of a cell from a mod loaded at the start (a type only that map mod declares) now keeps that cell's own sprite sets.
- Loading a save could stop with "slot_data not set before reading" in `scr_set_mon_spr_data`: a monster saved outside a cell still carried its last cell's sprite data, and since 1.4.7 the load applied it to a cell that was not there. Only a monster still in a cell gets it back now.
- `raids.json`: a level without `units` still put 1 or 2 peasants in every encounter. It now has no enemy units and nobody to capture: the fight is against the level's `enemy_ap` alone, a sure win without `enemy_ap`.
- MILK 1 froze for good at game speed 7 or more (only a mod tool's `set_speed` goes that fast): the milking scene skipped the frame it waits on and never moved again. It now runs at any speed. A base game bug the game's own speeds never reach.
- Two different girls could not swap between copies of a special cell (DAIRY, GIANT, CHAINS, LILITH SHRINE): dragging one onto the other said the unit is incompatible, as the base game only lets a girl dragged out of these cells swap with one of the same class. The swap now also works when the special cell is the other girl's own cell: the boss it belongs to, or a mod girl its `required_class` lists (Hathorverse's Lili variants in the Lili Temple, Emira and Hathor in DAIRY). A girl the cell does not let in is still refused.
- A captive whose moan voice came from a mod that was removed stayed silent. She now gets a new voice.
- A cell's clothing variant came back as the plain clothing after loading a save. The choice was saved, but the cell set up its layers before the saved choice was read back; it is now shown again once the save has loaded.
- The boot test T21 reported every fixed-mode cell with clothing variant lists as having bad sprites. It now checks each sprite inside the lists.
- LILITH SHRINE with Lilith or another base game boss: the goblin, hobgoblin and ogre were drawn without the game's shrine enter and touch sprites, so the goblin's groin looked wrong. Only mod special classes without shrine art leave them out now.
- A mod keyboard shortcut pressed on the main menu could stop the game with "obj_raid not set before reading" (tool actions that reroll the shop, the trader or the encounters, and the `on_screen` guard, read the raid window, which only exists in a running game). Shortcuts now act only in a running game, and those actions do nothing when there is no raid window.
- A cell whose scene names a script the game does not have (misspelled, or from a newer GNX) was only a line in the log, and the game stopped with "Trying to execute non-existing script" once a scene reached it. It is now a mod error when the mod loads, and the cell ends that scene and idles instead.
- Loading a save could stop with "x_pos not set before reading" when a cell listed a prop that was already gone when the game saved. That prop is now left out.
- Raid map: the warning that a mod stage's button covers a vanilla stage's went by the vanilla places only, so on a map that hides or moves a vanilla stage (`map_info.vanilla_stages`) a stage on the old place got the warning, and one next to the new place did not. It now uses the vanilla stages where that map has them.
- Atlas packing: `gnx_atlas_pack` stored every frame on the page, also the empty frames and the repeats of a layer drawn the same way over many frames. Identical frames are now stored once and share their place, which works with any GNX version. A large character mod went from 15 pages (about 960 MB of video memory) to 5 (about 320 MB) with the same pictures; mods packed again need less video memory, which a graphics card running out of it shows as `CreateTexture2D` failing with `0x8007000e`.
- `monster_art`: `"hand_xscale": "random"` in a `loop` block could flip the hand when the ejaculation started, because the ejaculation also plays the loop's parts and picked again. Each monster now keeps one side for its whole scene, as a random list does.
- `monster_art` in a cell: an anal block with no body for an intermission or for `ej_end` (only an `ej` pen, say) passed the frame check, but in the anal scene the cell then plays its other monster art at that phase's frame count, so it showed wrong frames. It is now a mod error, as it already was for the normal scene.
- `monster_art` on cells 21 and 22: an ogre body with a line on several legs or classes gave the same mod error once per leg or class. It is now given once per phase.
- `monster_art` in a cell was judged against the monsters the cell took when that mod loaded, so art for ogres on a cell that a later mod opens to them (`mon_types`, `mon_placements`) was refused. Cell art is now judged once every mod's cells are in.
- Quests: the `side_effects` of a `"type": "quest"` event were never applied, only those of notifications (the example mod's witch quests unlocked nothing). They now run once, when the quest completes, before its `next_event`.
- Quests: an event without `type`, or a quest without `quest_text`, stopped the game while the mod loaded, and a quest without `reward` stopped it when it fired. A missing `type` or `quest_text` is now a mod error (the event is left out, or the quest shows its name), and a quest without `reward` gives no reward.
- Conditions (quests, triggers, raid spawns, cage escape, tower bosses, map and stage unlocks): a condition without a key its type needs (`gold_gte` without `value`, `state_equals` without `key`, `stage_cleared` without `min_level`, ...) stopped the game when it was checked, and a misspelled `type` never matched without a word. Both are now a mod error when the mod loads, and the condition never matches.
- `build_mod.py` run on a mod that already sits in `<game>/GNX_mods/<mod_id>` deleted that folder, sprites included, before copying it. It now checks and packs that folder in place and copies nothing; a source inside that folder is refused.
- `gnx_atlas_pack` read frame counts and origins from classes.json, cells.json and `monster_art` only, so an animated strip named in props.json or items.json was packed with a guessed frame count. It now reads every data file the manifest names.
- `scaffold_cell.py --help`, `gnx_pack_strips.py` and the other modder tools printed characters a default Windows console cannot show and stopped with `UnicodeEncodeError`. They print plain ASCII now.

## v1.5.2

**Game version:** 1.40

### New Features

- **Replacing game sprites** (`sprite_replace`): a mod puts its own art in place of game sprites by name (a folder of frames, a strip or a sprite entry), and every cell, phase and screen that draws them draws the mod's art. The game's own art comes back when the mod is turned off (modding guide 5.9).
- **Raid stages per map** (`raids.json` stage `map`): a mod that loads on several maps can put each stage on some of them only, e.g. its own map, while the rest of the mod also loads in the village (modding guide 27.1).
- **Hover outline for stage icons**: an icon `crypt.png` with a `crypt_sel.png` next to it gets that outline while pointed at, like the vanilla buttons.
- **Monster sprites with `monster_art`**: one key, with the same rules everywhere, for the sprites of goblins, hobgoblins and ogres. In a cell it gives each monster its own parts per phase (body, hand, head, pen, touch, enter) with leg and class variants, random lists, outline pairs, `"none"`, anal blocks and per-place blocks, and it works on vanilla cells too (one row per phase). In a class or in the manifest it swaps vanilla monster sprites by address, on the captives of that class or on every captive; the manifest's `world` block replaces how goblins, hobgoblins and ogres stand, walk and carry, at any size. Wrong shapes, unknown addresses and art that a cell would not draw are mod errors, not silent. The old `mon_spr` keys keep working and moved to an appendix; the guide has a new "which key do I use" table and the list of every address with the other places each sprite is drawn (modding guide 10.8, 16.7 to 16.9, Appendix C). Set `min_gnx_version` to `1.5.2` for a mod that uses it.

### Bug Fixes

- Atlas pages used far more memory than they needed: a 4096 x 4096 page held 128 MB of RAM from the start and 256 MB once drawn, and now about 64 MB. With 14 community mods, the game settled at 1.7 GB of memory instead of 3.4 GB. Pages now load in the background, so their sprites can take a moment to appear right after the game starts (about 2 seconds after loading with those 14 mods), and video memory for all pages is used from the start.
- A damaged atlas page could crash the game on loading. Each page's PNG checksums are now checked first: a damaged page counts as a page that failed to load, and its sprites use their strips if the mod still has them.
- Raid units on the first three stages came at higher levels than in the base game, which made early raids harder and captives worth more: GNX picked each level evenly where the game favours the lower one. They now have the game's odds. A mod's `raid_spawns` entries still pick any level from `min_lvl` to `max_lvl` evenly.
- A stage's name on the raid map, shown while it is pointed at or selected, could be covered by the other stage buttons; that button is now drawn in front.
- Atlas packing: when a mod's JSON and a strip's file name differed in capitals, `gnx_atlas_pack` ignored the declared `frames` and guessed, so birth, DAIRY and idle sprites could play wrong frames (a 30-frame strip of 45 x 90 cut into 15 frames of 90 x 90). The packer now ignores capitals and warns about every guess. GNX compares an atlas with the JSON: it uses the strip if the mod still ships it, otherwise a mod error asks the author to pack again.
- Too many mods turned cells and characters invisible with no error: the game can show about 32,700 sprite frames from mods, and past that sprites load but draw nothing. Every frame of a strip counts, an atlas page counts as one. GNX now reports going over as a mod error naming the mods with the most frames, and the MODS page shows how full it is, as a percentage with the count.
- The sprite and memory counts in the log and the perf HUD read 0 after a save was loaded or a map changed.
- A mod installed by dragging its zip onto the installer got a folder named after its `mod_id`, not the zip's own folder as with a manual extract. Class and cell references written with the folder name (`"MyMod.GIRL"` in a folder `mymod`) then matched nothing, so quests never finished, with no error. The installer now uses the zip's folder and replaces an installed copy of the same mod; references also accept the mod's `mod_id` or `name`, so mods already installed that way work as they are (quests, cells and tool actions).
- A class named in a quest or trigger condition that an installed mod does not have is now a mod error, as cells already were (a class of a mod that is not installed is only logged).
- A cell named in a class's condition (`raid_spawns`, `cage_escape`) was reported as not found while classes loaded, before any cell existed.
- In cells with independent places, the first frame of the captive's idle drip showed when one monster left and others stayed. It now plays only once the cell is empty.
- Captives of a removed mod stayed in the raid cage after loading a save: the wrong portrait, and invisible once put in a cell. They now become peasants on load, as they already did in the prison and in cells.
- COPY DOWN refused a floor whose cells had been removed ("the floor below is not empty"): removing a cell leaves its empty slot. Empty slots in the same layout as the floor above now get its cells (only the cells are paid for); empty slots in another layout get a message saying so.
- A mod patching an existing cell (`h_type` of a cell that is already registered) could not give it its own ej art: `human_spr.phase_3` was ignored in a patch and the ej kept the loop pictures. It is now read, as it already was for a new cell.
- Raid skills: the same skill twice in one row counted only once, and a second back-row skill 1 replaced the first instead of adding to it. No raid result changes in this version, for vanilla or modded troops: each troop has its own skill, and a row merges stacks of one troop, so no formation holds a skill twice. It only matters for a future troop type that shares a skill.
- `sprite_replace` in a mod that has an atlas, with a file name that matches an atlas entry, gave a wrong size error, or could assign wrong art when the sizes matched. The art is now baked from the atlas first.
- `build_mod.py` did not copy the art that `sprite_replace` names, so a deployed mod lost it. It now copies the files that the manifest's `sprite_replace` and `monster_art` name, from any folder.
- A `sprite_replace` after another mod's replacement of the same sprite compared size, origin and frame count with the earlier mod's art; it now compares with the game's own sprite.
- A carrying ogre with its own walk art (an old `patrol` override, or a `mon_sprite_swap` of the carry walk) got that art's collision box and frame count after a save was loaded. After loading it now keeps the game's, the same as when the ogre starts carrying in play.

### Contributed by Mav

- **Clothing variants**: a place of `spr_c_array` can be a list, `["gnx:loop_breast_c", "gnx:loop_breast_c_maid"]`. The first entry is the clothing as before, the others are variants: the cell's clothing button then goes clothing, variant 1, variant 2, ..., no clothing, each variant with a button colour of its own. Works in every table with `spr_c_array`; the choice is saved with the cell. GNX 1.5.1 draws such a place without clothes (modding guide 7.7a).
- **Adding classes to another mod's cell** (`extend`): a cells.json entry `{"extend": "<folder>.<cell name>", "sprites": {...}, "human_spr": {"classes": {...}}}` adds a mod's classes to another mod's `class_map` cell without editing it, in any load order. The entries use the extending mod's sprites; a class the cell already has keeps the cell's art unless the entry has `"replace": true` (modding guide 12.4a).
- **`sell_lvl`** (classes.json): the lowest level at which the raid trader buys a captive of the class (0-7), `-1` = never. It replaces the 1.5.1 rule for that class (special classes from level 6), vanilla classes included through an `override`, and also counts in the trader's "sell all" buttons.
- **Leg entries in `class_map`**: `leg_1`, `leg_2`, `leg_0` and `leg_any` in a `classes` entry or `default`, so the bodies of one class can be drawn differently. In underground cells they can carry their own `milk_spr`, `infant_spr` and `tent_spr`.
- **A tentacle per class in underground cells**: each `class_map` entry and `default` can bring its own `tent_spr`, so a bigger captive gets a bigger tentacle in the same cell.
- **Skin tones for milk and newborns**: a milk or `infant_spr` strip marked `"skins": 3` in `sprites` holds one block per skin tone, and a captive gets hers. Without the mark nothing changes; a multi-row milk strip on its own clock needs `"loop": <frames of one row and tone>`.
- **Quests with several objectives**: `completion` can be a list, done when all hold, each showing its progress after the quest text (`(DRINK 1/3, DISPLAY 0/2)`, optional `label`). `build_count`, `cell_built`, `cell_count` and `cell_occupied` take `h_type` lists and `category`; `cell_occupied` takes `value`. New reward `{"type": "unit", "class", "level"}` puts a captive into the prison when claimed, and the side effect `create_unit` does so when its event fires (QUESTS_SCHEMA.md).
- `by_mon_type` in a phase of a `class_map` entry now works (it was dropped when the cell loaded).
- Crash fixes: `day_gte` / `day_every` without `value` (now 1) and `class_unlocked` without `class`; a cell `h_type` written as text (a number in text is now read as that number, other text, a negative or a fraction is a mod error and the cell gets its hashed id); `map_info.vanilla_stages.<STAGE>.pos` with fewer than two numbers.
- Raid bosses: `until_captured` now goes by that boss (stage, level and class), not by any unit of its class, and works for bosses of vanilla classes; a boss counts once she is in the cage after the raid (not when freed by Selene's grace or escaping on the way home). The boss of a `no_capture` level can be captured. A 1.5.1 save has no record, so a boss captured there comes once more.
- The inventory's sort button deleted blueprint pieces of cells not on the build lists (`xl_breed` and `ug_breed` cells, cells of a mod on another map or removed); they are now kept.
- A `map_info.unlock`, or a quest condition or side effect after a menu load or RELOAD MODS, naming a map mod's cell never matched; these names are now read again once every cell is loaded. Conditions in classes.json and `map_info.unlock` naming a mod cell no longer report "cell not found" at every start.
- A save made mid-scene, loaded after the cell's mod shortened its scene list: the scene's monsters stayed and the cell never called anyone again. They now leave.
- A cell turned off passed its off switch to the next cell built in its slot.
- Coordinates that are no numbers (stage `pos`, `path` points, `map_info.nest`) were read as 0; they are now mod errors, and a `map_info.nest` off the raid map is reported. A `raids.json` stage `unlock` that is no condition is a mod error and the stage stays hidden.
- A multi-row milk strip on its own clock in a cell drawn on a later row showed frames of other rows.
- Translations: `build_count` quests stayed in English; translated prop group names never showed the "new" dot; mod texts drawn by GNX (MODS menu, mod stage names, tool window title) now use the language's font.
- Diagnostics: an unknown item name is reported once instead of every frame; an undeclared `raids.json` is logged; `"skins"` values and strips that do not fit are mod errors, each reported once.

## v1.5.1

**Game version:** 1.40

### New Features

- **Mod file checking** (`tools/schemas/`, `tools/check_mod.py`): JSON schemas for every mod file type (manifest, classes, cells, quests, tools, sounds, props, items, lang). Editors such as VS Code underline unknown keys and wrong types as you type; `check_mod.py` reports them from the command line, and `build_mod.py` runs it before deploying (an unknown key where it decides what a mod or an entry is blocks the deploy unless `--deploy-anyway`) (modding guide 26).
- **RELOAD MODS** (GNX DEBUG): saves to the autosave slot (the autosave it replaces is kept as `save_file_a.json.bak_reload`), reads every mod's files again and loads the game back, without the menu (modding guide 17.3).
- **Daily hook**: quest triggers can run when a new day starts (hook `day_start`), with the conditions `day_every` (every n days) and `day_gte`: daily income, upkeep, events on a given day (QUESTS_SCHEMA.md).
- **Turn a cell off**: a cell's window has a new last row, with the giant cell's breeding icon, that turns the cell on or off (yellow = on). A cell turned off keeps its captive, but no monster comes in; monsters already inside or already on their way finish. Offered on cells that call walking monsters (not tentacle, underground, birth or transfer cells). Saved with the cell.
- **`-gnx-load <slot>`** (launch option): starts straight into save slot 1-6 (or `a`, the autosave), skipping the logo, credits and menu. For modders restarting the game often. A save that needs mods which are not loaded starts the game normally instead, so the menu can warn (modding guide 3.6).
- **Mod music** (`sounds.json` `music`): a mod can add tracks to the gameplay music, or replace the game's tracks with its own. On a map mod's map the music is that map's own (modding guide 18.9).
- **Mod items and raid loot** (`items.json`): a mod can add inventory items (a name and a 20 x 20 picture) and put them, or blueprint pieces and complete blueprints of its cells, into the finds of raid stages. Each find is added once per save, old saves included. Quests check, give and take items (`has_item`, `give_item`, `take_item`, reward `item`) and tools give them. The names of mod items and of mod-cell blueprints now show in every language (modding guide 25).
- **Mod translations**: a mod can ship `lang/<code>.json` files (`fr`, `ja`, `zh`, `de`, ... ) mapping its English texts to another language. Cell, prop and class names, quest texts and dialogs, popups, tool menus, map names and the MODS menu then show in the player's language, and follow a language change at once; names used as references are not affected (modding guide 4.6).
- **`min_gnx_version`** (manifest key): the oldest GNX a mod works with. An older GNX does not load the mod (it would silently miss the newer keys), shows it as "needs GNX x" in the MODS menu and asks the player to update GNX; mods that require it are skipped too (modding guide 4.2).

- **Mod raid stages** (`raids.json`): a mod adds raid locations of its own to the raid map, each with a position, a button picture, a name, an unlock condition (with a "New raid location" notice and an optional quest event) and any number of levels. A level sets its enemies (a pool like `raid_spawns`, other mods can add to it), enemy strength, an optional boss that stops coming once captured, gold and food finds, a win reward, one-time loot, no-capture and the wins needed for the next level. Raids there work like vanilla raids; the cart can follow a route of your own (`path`, `curve`) with its own picture. Stages are named in quests, tools, `raid_spawns`, loot and `trade_stage` as `vanilla.FOREST` or `my_mod.CRYPT`. Saves keep them by name, so removing and reinstalling the mod keeps their progress. GNX DEBUG > RAID ROUTES shows the routes while placing them (modding guide 27, tutorial §8).
- **Quest condition `last_raid`**: the last raid on the map went to a given stage, at a given level, and was won or lost; with the `post_raid_win` hook it makes "win a raid at the Crypt" quests (QUESTS_SCHEMA.md).
- **Vanilla raid stages on a map mod's map** (`map_info.vanilla_stages`): hide, move or re-route a vanilla stage, give it its own button picture, replace its enemies or its win reward, on the mod's own map only. `map_info.nest` sets where raid carts leave from on a custom map picture (modding guide 27.5).

### Bug Fixes

- A cell whose `spawn_info` was text (`"coin 2 mood 1"`) or missed a field crashed the game in the build menu or at its first payout. Text is now a mod error and left out; missing fields default to 0 / false.
- A quest reward missing a field (`amount`, `h_type`, `prop_id`, `type`) crashed the game when the quest was completed; it now gives nothing and logs a mod error.
- The example mod: several tool buttons crashed the game (actions with wrong field names); its Siren's clothing, monster sprites of its cells and its ogre overrides used formats GNX does not read; its cell `spawn_info` was text; its "reference" trigger was live; its patch forced vanilla WALL 2 into fixed mode. All fixed, and its files now check clean.
- `build_mod.py` did not deploy `items.json` or the `lang/` folder, and refused a mod without `mod_id` (it now deploys under the source folder's name, with a warning).
- Docs: QUESTS_SCHEMA.md used a side effect that does not exist (`increment_state`) and mentioned a `popup` side effect; `unit_count` / `cell_count` default `value` to 1; manifest `author` / `description` and voices per monster type (`by_mon_type`) are now documented.
- Docs: QUESTS_SCHEMA.md said a trigger fires at most once per save; it fires every time its hook runs and its conditions hold (guard one-time events with a state key).
- Mod characters (and other classes without a skin tone) in WALL 3 and WALL 4: the goblin's and hobgoblin's touch and enter overlays showed another cell's pose. The game's generic overlays hold one row per skin tone; these characters now read their own cell's row.
- COPY DOWN refused to copy a floor built partly to the left (cells added from the starting pillar with the build side on the left) with "the floor below is not empty", even onto an empty floor. It now copies the whole layout, and also builds the cell of the floor's start slot, which it left out before.
- Wording: the FLOOR button is on each floor's starting pillar (the one every new floor comes with, also the one with UP / DOWN), not on the vanilla entrance; that pillar is not always the leftmost one.
- In any language but English, the quest log showed mod quests through the game's own quest list, which only knows vanilla quests; it now shows their own text.
- The quest side effect `unlock_class` did nothing (the docs said it added the class to the raid encounters). It now unlocks the class for good (saved, shared by every map), and the new condition `class_unlocked` reads it: put it in a `raid_spawns` entry's `condition` to keep a class out of raids until a quest unlocks it (QUESTS_SCHEMA.md, modding guide 13.2).
- A map mod's raid loot (`items.json` `loot`) was missing after loading a save made on that map from the menu, until the next trip; it is now there right after the load.
- An `items.json` with only `loot` (no `items` of its own) was refused with "items must be a list"; it now loads.
- A save made while a cell was mid-scene stopped the game every frame ("Variable Index [2] out of range [1]" in `scr_slot_state`) when the cell's mod had since been updated with a shorter scene list (`scr_h`). The scene now ends and the cell goes back to idle.
- Range tools (`set_speed` `"range"`, `set_val` `add_range`, used by range mods and some character mods) wrote the shop's own CELL RANGE+ counter. The shop prices that upgrade from it and only makes its late FLOOR+ and PRISON SIZE+ offers when it is exactly 4, so a tool range of 5, 10 or 20 hid those offers and made CELL RANGE+ free; RESET removed the upgrades the player had bought. Tools now add their range on top of the shop's, and a save where a tool did this is repaired when it loads.
- A quest or trigger condition naming a cell GNX cannot find (for example another mod's cell written without its folder, `"MILK BAR"` instead of `"py_more_cells_mod.MILK BAR"`) never matched, without a word. It is now a mod error. A cell of a mod that is not installed is only logged, so a quest can name an optional mod's cells.

### Contributed by Mav

- **ej return frame** (`physical.ej_return`): the frame the ej goes back to for its next hold (default `ej_start`). Works with the vanilla scene scripts using `frames`, underground cells and cells with independent places.
- **Intermissions in cells with independent places**: each monster plays its own `idle_start`, `start_loop`, `loop_ej` and the new `ej_end`, on its own clock and with its own strips (`mon_spr.<name>`). A monster coming in later skips `start_loop`; `"join_skip": true` starts it where the captive is. The captive now plays the ej of a monster alone in the cell (her `phase_3` table, else her loop).
- **Speeds in cells with independent places** (`physical.speed`: `idle`, `start`, `loop`, `loop_fast`, `ej`, frames per second, 0.1-60). Left-out keys keep the old speeds.
- **Milk and newborn per class in underground cells**: in `class_map` mode each `classes` entry and `default` can bring its own `milk_spr` and `infant_spr`.
- **Quest condition `build_count`** (`h_type`, `value`): cells of a type built by the player (build menu, CUSTOM, COPY DOWN), counted from when the quest appeared when used in its completion. The quest shows its progress, e.g. `Build more Titfuck cells. (2/4)`.
- **Milk level per class** (`milk_lvl`: 0-4 or `"lvl"`), used wherever milk is made. Without it, mod classes give level 1 as before.
- Crash fixes: a save that cannot be read (broken JSON, missing fields) on the load page and in the save window now shows as an empty slot and is kept; broken mod records in a save; `cell_built` / `cell_occupied` / `cell_count` on passages, stairs and floor entrances, and without `h_type`; a quest event without `completion`; a condition that is not an object or has no `type`.
- Monsters still on their way to a multi-monster cell were given sprites at every phase start: they stood in the cell unseen and walked out at the end, so more monsters left than were seen (ogres among them). Only monsters inside get sprites now.
- Goblins leaving a DRINK cell could be sent to a BIRTH 1 / BIRTH 2 cell with a captive, where they walked on the spot until the captive was taken out. Birth cells are no longer picked.
- Special captives (vanilla bosses, mod classes with `"is_special": true`) sell to the trader from level 6 as in vanilla; the rule never held before. Other classes sell at any level.
- An ej hold on the strip's last frame was never reached, and fast game speed could step over a held frame.
- An underground `class_map` cell with a `default` entry now lets every class in, as the guide says.
- FLOOR style for the whole floor changes the narrower passages first, checks the result and undoes everything on a failure. COPY DOWN charges only for what it built, says what is missing on a partial copy, and changes only the decoration places the source fills.
- A `map_info.unlock` that is not a condition object or list made the map open from the start; it is now a mod error and the map stays hidden.
- New mod errors and warnings: ej key frames outside the ej strip (moved in, with 0- and 1-based frame numbers), `physical.speed` where it cannot apply, birth/milk keys in cells with independent places, `ej_end` strips checked per place and species, underground milk and newborn strips checked before the mod loads, `cell_*` conditions without `h_type`, quest events without `completion`, non-text `completion_hook`. A save the load page cannot show logs why (`[GNX-SAVES]`).

## v1.5.0

**Game version:** 1.40

### New Features

- **From Mav (1.4.9.5):**
  - **Underground cells** (`"category": "ug_breed"`): the captive sits in a pit below the floor and a tentacle works her from below, with its own scene: start, loop, ej, birth rounds, milking while she has milk. The floor holding one gets a deeper band and the floors below move down. Built from CUSTOM. GNX ships the pit's walls, floor, tentacle and band. See the modding guide, section 24.
  - **Own frame counts per phase** (`physical.frames`) for any mod cell with its own art, with `loop_scale`, `start_loops`, `ej_holds`, `ej_start` and `ej_hold`; a load-time check names every strip whose frame count does not fit its phase.
  - **Intermissions**: short phases between idle and start, start and loop, loop and ej, ej and birth (`physical.intermissions`), with their own captive and monster art.
  - **A second wall** (`sprites.wall_2`), switched with the cell's swap button, and **`physical.transfer`** to keep TRANSFER hobgoblins away from a cell.
  - **Independent places**: in a cell with several monsters, each place can run its own scene. A monster comes in, plays its start, loops and ejaculates on its own clock and leaves alone while the others go on (modding guide 11.5).
  - **Decoration props come alive**: multi-frame props loop on their own, and props can pulse, float, rotate, swing, cycle colours and glow (light or pixel-art rings). They can react to the cell next to them (a monster leaving, a scene starting or ending, a birth, milk) and show a counter, saved with the game. Props are named by name in quest rewards and tools, and placed props are saved by name, so they survive a change in mod load order (modding guide 19.7 to 19.12).
  - **Sprite origins by name** (`"xorig": "center"`, `"yorig": "bottom"`...) for any GNX sprite.
  - Mod values written as text (`"400"`) are read as numbers in more places, `map_start` and the quest map conditions skip a missing `map` with a log line instead of failing, a mod cell without `spawn_info` no longer stops the game at the end of a scene, and an atlas entry on a page that did not load is rejected (the vanilla sprite is used) instead of drawing nothing. Many more crashes on malformed mod data are now mod errors instead (birth class lists, prop entries, glows, atlas files without frames, monster places without species), and a save whose placed props belong to a removed mod loads and keeps them for when the mod comes back.
- **Edit a whole floor**: the entrance's menu has a FLOOR button. It opens the usual edit menu, and the style, the top / middle / bottom props and CLEAR then apply to the entrance and every passage of that floor. A style that would not fit changes nothing; a prop every passage already has is taken off all of them. Moving a floor UP or DOWN is now on its entrance only (from the second floor on); passages offer NEW and EDIT.
- **Documented:** how a mod cell offers a hand pose, a leg pose and clothing on/off in its MOD window (modding guide 9.4), with a test cell.
- **Raids with nothing to capture** (map mods): `map_info.no_capture` lists raid encounters of the mod's own map that can be won for loot and quest progress but capture nobody (bosses excepted, so boss progress is never blocked); the player is told when the raid ends (modding guide 21.2).
- **Copy a floor down**: COPY DOWN in the entrance's FLOOR menu builds the floor's layout on the empty floor below (every slot with the same cell, the passages' styles and props) for the price of building it by hand. Refused, with a message, when the floor below is not empty, when there is none, or when gold is short. The GNX DEBUG toggle FREE COPY makes it free. Captives, monsters and cell upgrades are not copied.
- **Prison sorting**: a sort button on the prison window. Each press sorts by the next order: class, level, milk ready, fertility (can get pregnant now, most pregnancies left first). Empty places go last.
- **6 save slots**: the in-game save buttons and the main menu's load page show 3 slots per page, with page arrows (slots 4-6 are `save_file_4.json` ... next to the vanilla files). The mod menu's "used by" list counts every slot.
- **Own ejaculation pose**: a `fixed` or `class_map` cell's `human_spr` can have a `phase_3` table; the captive's ejaculation is then drawn with it instead of the loop art (it plays the loop's frames). Before, only underground cells could do this (modding guide §10).
- **Prop menu groups**: a prop row that holds props of several mods or categories first lists the groups (VANILLA, then each prop's `category`, else its mod's name), so the long prop list is split into short pages. New prop key `category` (modding guide 19.4).
- **`mon_sprite_swap`** (class key): replace vanilla monster sprites by name wherever they are drawn on a captive of the class, in every cell and phase, like the game does for the Cow. Lets a class with another body shape get goblins, hobgoblins and ogres that fit it. It also reaches the sprites the GIANT, DRINK and G.BANG cells pick themselves and the ogre carrying the captive.

### Bug Fixes

- `preg_mon_type_override` must be 0 to 3; another value is now reported and ignored (`-1`, used by the example mod, made the class never get pregnant).
- A new class that defines no `clothing_standard`, `clothing_big` or `clothing_tent` no longer crashes the game when it enters a cell of that size (`scr_set_class_spr_data`: `clothing_standard` not set); it wears the vanilla Peasant's clothes there, with a warning in the log.
- The GNX DEBUG toggle CAPTURE100 did nothing: its flag was set but the raid's capture roll never read it. Every capture roll now succeeds while it is on.
- In a mod cell with several monsters, monsters still walking to the cell when the scene ended were moved into it and sent back out as if they had taken part; they now just wander off from where they are. A monster call also no longer picks a place no free monster can fill (from Mav).
- A captive taken out for a trip that is cancelled goes back to the first free prison place when her old place has been taken since. Before, she was let go.
- The monster guide's hover again shows the mod girls who gave birth to that monster after you load a save. The list was never saved, so those portraits only came back after a new birth.

## v1.4.9

**Game version:** 1.40

### New Features

- **Shared inventory across maps**: items (milk, blueprints and their torn pieces, bells, orbs) travel with the player on every trip and join the destination's inventory, so pieces found on different maps can complete a blueprint. Saves that already hold separate inventories per map merge them on the next trip.
- **Modded cells in existing slots**: an empty slot's menu ends with CUSTOM when a modded cell fits its size, so a modded cell can go into a slot already built (the NEW menu's CUSTOM still builds slot and cell together).
- **Travel cost and time** (`map_info.travel_cost`): a map can make trips to or from it cost gold and food and take days. The selector shows the cost; a trip that cannot be paid is refused, and the selector's warning line says why.
- **`map_info`**: the manifest key `map_button` is renamed `map_info`, since it now holds the map's settings (name, picture, travel tier, unlock) rather than a button. `map_button` still works; a mod declaring both gets `map_info` and a warning.
- **Map-aware quests**: trigger hook `map_arrive` (once after every trip), conditions `on_map`, `map_visited` and `map_unlocked`, and side effect `unlock_map` (opens a map from a quest, saved and shared like a `map_info.unlock`). `build_mod.py` knows the new conditions.
- **`map` can be a list**: `"map": ["vanilla", "outpost"]` loads a mod on each listed map and nowhere else; its classes and cells keep their hash IDs across those maps. `map_info` / `map_start` need exactly one mod map in the list.
- **Richer `map_start`**: `troops` (hobgoblins, tentacles, ogres and any goblin kind), `prisoners` (captives by class and level) and `unlock_cells`; `cells` and `unlock_cells` accept cell names (`"my_mod.MY CELL"`) as well as numbers. `build_mod.py` checks the new fields.

### Documentation

- **New modding guide** by Mav: `docs/GNX_MODDING.md` is rewritten for beginners, with a glossary, an example for every feature, field tables with types and defaults, the exact log line for common mistakes, and vanilla ID tables. The tutorial and quest schema link to its sections.

### Bug Fixes

- Removed `scr_gnx_claim_quest_reward`, never called: wiring it up would have fired a quest's next event twice (completion already fires it).
- The `give_item` and `give_blueprint` tool actions gave nothing: they never passed the item to the game.
- Extra-large (XL) cell unlocks are synced between maps with the same check as the other categories, so a map mod's XL cell no longer reaches the village's build lists.
- **Modded cells missing from the build menu** (reported by players after 1.4.8): cells whose `h_type` is hash-assigned (no `h_type` in `cells.json`, the usual case) were left out of the NEW > CUSTOM list, so only cells with a fixed `h_type` could be built. Hash-assigned class, cell and prop IDs were stored as 64-bit integers, which the CUSTOM list's check rejected; they are plain numbers again.
- Fixed a crash (`scr_ogre_spd_b`: `slot_data` not set) when a patrolling ogre passes an idle transfer hobgoblin whose cell no longer exists.
- Fixed a crash on load or when a captive enters a cell (`scr_set_slot_spr_part`: "trying to index a variable which is not an array", or index out of range) when a mod cell's `spr_array` / `spr_c_array` is not a list or has fewer than 7 places. Missing places now draw nothing.
- Fixed the frame rate dropping the longer the game stays open, worst in big nests: drips and +/- pop-ups spawned by off-screen cells never finished, so they piled up (about one per frame). They now only pause off-screen when cell culling is turned on, like the cells themselves.
- Fixed goblins getting stuck in a cell after loading a save (pacing in a birth or service cell until the captive is removed, mood dropping). A goblin saved on its way into a cell was put straight inside it on load without the cell starting, so both waited forever. It now finishes walking in and the cell starts normally, and saves already in that state are repaired on load.
- Fixed a second, vanilla goblin drawn over the captive's face in mod cells with their own art (e.g. service cells). It happened on anal scenes with vanilla captives (cells declaring `"anal": false` still roll it, like vanilla WALL 1-4) and for kneeling captives (Shaman, Warrior) when the cell's goblin sprites only cover leg poses 1 and 2. Cells with their own art (`fixed`, `class_map`) now keep their goblin sprites, and a missing leg pose uses the cell's other leg sprites.
- Fixes from Mav's review of 1.4.8:
  - Overriding another mod's class now replaces its `carry_head` / `carry_hair` sprites; the old ones used to stay.
  - `physical.mon_positions` in a patch of a vanilla cell now moves its monsters. It was stored where nothing read it.
  - Two sprite entries using the same PNG with different `frames` or origins are now two sprites; both used to get the settings of the first one loaded.
  - The `unlock_all_cells` tool action now unlocks XL cells too.
  - Fixed a rare crash (`.skin not set`) when a hobgoblin carries a captive whose data is incomplete.
  - Fixed an error when an infant in BIRTH 2 or in a tentacle birth cell is restored from a save without its mother (BIRTH 1 already handled it).
  - The quest log and inventory scroll bars no longer break with many quests (22 or more) or item types (about 75 or more): the bar keeps a minimum size and still scrolls to the last row.

## v1.4.8

**Game version:** 1.40

### New Features

- **Game version 1.40**: GNX is rebased on Goblin Nest 1.40 and keeps the game's own fixes (tentacle cells' mood, the coin number on the shaman goblin). Mods made for 1.38 and 1.39 still load without manifest changes; new mods can declare `"1.40"`.
- **Multi-map travel re-enabled**: `global.gnx_multimap_enabled` is on again. Mods declaring `map`, `map_button` and `map_start` in `manifest.json` get a travel button on the vanilla map.
- **Travel menu**: a map button in the top-left corner of the raid panel's world map, on every map, opens a menu listing every other map, so you can travel from any map to any other (not just between the village and a map). Picking one opens the usual pre-travel selector. The per-map buttons on the world map are gone: the menu replaces them, and `map_button.x` / `y` are ignored.
- **Mod menu** (main menu > MODS): turn mods on and off without touching `GNX_mods`, applied instantly. It is a game-wide setting. Saves now record the mods they were made with and what they use from each; the mod menu shows which saves use a mod and asks before turning a used one off, mods that saves use but are no longer installed are listed as missing, and the load page warns (and asks) before loading a save whose mods are off or missing. Saves from before this version get a count of content no installed mod owns instead.
- **`requires`** in `manifest.json`: mods a mod needs. If one is off the mod is skipped with it; if one is not installed it is skipped and reported.
- **Clearer travel and mod screens**: the pre-travel selector has ALL / NONE per row and shows what stays behind; the travel menu names the map you are on and marks each destination "new" or "last here day N"; the mod page names mods instead of folder ids, says "used by Save 1, autosave", shows details (author, what a mod adds, what it needs) for the mod under the mouse, lights APPLY up while changes are pending and asks before BACK discards them, and shows a mod that failed to load (e.g. made for another game version) as "not loaded" instead of ON. The main menu corner counts mods on and off.
- **Guide entry**: RAIDING > TRAVEL explains travelling between maps (shown when map mods are installed).
- **Pre-travel selector, three tiers** (`map_button.travel`): BASIC (gold, food; goblins on simple maps) with -100/-10/-1/+1/+10/+100, ALL and 0; TROOPS on advanced maps (goblins, hobgoblins, tentacles and ogres, one section per type with every kind side by side; the number under a kind opens the game's number pad); CAPTIVES on complex maps (drag prisoners into the destination's free prison slots). Tabs, a "stays here" line and a warning when the map left would keep no food or no monsters. One layout for every tab: tabs in their own band, bordered panels, a single hint line and the warning above CANCEL / TRAVEL.
- **Shared unlocks**: anything unlocked on one map (cells, raid, shop, timer...) is unlocked on every map, merged in on arrival. A map mod's own cells stay out of other maps' build menus, and boss progress stays with each map.
- **Maps that unlock later**: `map_button.unlock` takes a quest-style condition (or an array of them). The map stays hidden from the world map and the travel menu until it holds once; then it unlocks for good on every map, with a notice.
- **`build_mod.py` checks map mods**: map/map_button/map_start fields, unlock condition types, button positions, map_start cells on floors that do not exist, and the map image. It now also deploys a mod's quests, tools, sounds and props files, its map image, and its `atlas/`, `sounds/` and `portraits/` folders (it only copied classes, cells and strips before, so sound mods and portrait quests deployed broken).
- **Tutorial chapter 8, "A map of your own"**; GNX_MODDING section 20 corrected (map_start `floors` is extra floors below floor 0, default 0; `cells` documented).
- **Travel transition**: travelling fades to black while a goblin with a backpack walks along a dotted route ("Travelling to ..."). It stops and waits while the map loads (the load freezes the picture for a moment, which then reads as a pause instead of a stutter), then walks off as the destination fades in ("Arrived at ...").
- **`human_spr` is now optional on new cells**: omitting it gives `base+class` mode, with `base_body` picked from the cell kind (`b_*` categories / slot type 2 = `big`, `t_*` / slot type 3 = `tent`, otherwise `standard`). This matches what the docs already said.

- **Voice by monster type**: `by_mon_type` in a class's `voice` (or a `sounds.json` `voice_map` entry) picks the moan bank from the monster using her cell: goblin, hobgoblin, tentacle or ogre, each with an optional pitch. Unlisted types keep her usual voice; captured bosses use it too. Voice banks can also carry their own `orgasm` clips, which follow the same choice (banks without them use the shared orgasm pool).

### Contributed by Mav (1.4.7.5)

- **CUSTOM build list**: modded cells get their own CUSTOM button in an empty spot's NEW menu instead of mixing into the vanilla build lists. Picking one builds the slot and the cell together.
- **Staged mod loading**: mods load in three phases (classes of every mod, then cells, then quests, tools, sounds and props), so a cell's `required_class` or a quest condition can name a class or cell from any mod, whatever the folder names. Conditions in `classes.json` that name cells are resolved once every cell exists. IDs and saves are unchanged.
- **Modded classes go to their own cell**: TRANSFER, birth and milking send a modded class to any cell whose `required_class` lists it (like Lilith to the SHRINE or the cow to the DAIRY).
- **Ogres with a line layer** on modded cells: an ogre given `alpha` + `line` sprites by the cell JSON is drawn like goblins (outline, monster transparency settings). Ogres without `line` keep the vanilla look.
- **Shrine loop hands for modded classes**: `mon_spr_overrides.shrine_loop_hand` (and `shrine_loop_hand_c`) draws a modded class's hands during the LILITH SHRINE loop.
- **Atlas fixes**: case-insensitive atlas lookup; folder-only sprite entries use the atlas; a JSON origin (`origin_from`, `xorig`/`yorig`) wins over uv.json without changing other entries; a missing atlas page no longer shifts later pages; rotated atlas sprites turn around their origin; atlas sprites now work for birth sprites, `carry_base_spr`, naked layers, raid boss icons, cell decoration buttons, the BIRTH infant prop and a carrying ogre after loading.
- **Crash fix**: a hobgoblin delivering from a TRANSFER cell that lost its unit crashed (`skin not set before reading it`). The delivery is now cancelled.

### Bug Fixes

- Clicking a newborn in a cell where it was not the last prop (seen in DRINK cells) crashed with `Variable Index [1] out of range [1]` in `scr_mouse_click`. A vanilla bug: the game deleted props while walking the list forwards.
- Loading a save from an older game version now runs the game's own save upgrade steps again: GNX's copy of them had stopped at 1.33.
- The selector's Goblins row counted every kind of goblin but only took basic ones, so taking many could leave a negative count. It now counts basic goblins; other kinds travel through TROOPS.
- **Load and map-change lag**: loading a save or changing maps with many mods took ~2 s, almost all of it writing the GNX debug log (each line re-opened the log file, ~20 ms a time, and the loader writes ~600 lines on every load and map change). The log is now buffered and written once per frame: the loader goes from ~1.9 s to ~0.1 s with 14 mods, a map change from ~2.3 s to ~0.45 s.
- Load page and "map not available" notice: a map whose mod is off or gone is named after its mod (from the save's mod record) instead of its internal id.
- Removed a debug log line written on every mouse click while the pre-travel selector was open.
- The menus parse each save file once (the load page and the mod page share it) instead of every time a page opens.
- The load page's map label (e.g. "Harness Map" for a save made on a mod map) overlapped the slot title and the day count; it now sits left of the save panel.
- **Vanilla sprite fallback**: a mod with missing or unloadable sprite files no longer crashes the game. A class override takes whatever it leaves out, or fails to load, from the vanilla class it replaces (a new class from the vanilla peasant); a fixed-mode cell entry with nothing usable falls back to the cell's normal sprites; and a sprite that does not exist is skipped when drawn. Each case is logged as a `[GNX-WARN]` naming the mod. Before, loading a save on a map where such a mod applied could crash on the first cell holding a peasant.
- The pre-travel selector's buttons shared an id with the build menu's side toggle, so every +/- click also flipped which side the build menu opens on. Opening the selector from outside the raid map also opened the raid window on Cancel.

All of these were in code that only runs when a map mod loads (map mods are deferred at boot), so they crashed the game the first time a player travelled to a map:

- Fixed crash when a new cell has no `physical` block. The cell is now skipped and reported in the "Mod loading problem(s)" popup, together with the list of missing required fields.
- Fixed crash when a new cell has no `human_spr` block (see above).
- Fixed crash when a new cell has no `category` or `name`. A missing `category` is now reported as a mod error; a missing `name` falls back to the cell's h_type in logs.
- Fixed crash when `by_class`, `by_mon_type` or class_map `classes` sections contain `"_comment"` notes. Non-object entries are now skipped.
- Fixed hobgoblins multiplying and a crash (`scr_draw_hobgoblin_carry`) after loading a save made while transfer cells were mid-transfer. The v1.4.7 load fix restarted every transfer cage, so each cage spawned a second hobgoblin team next to the restored one; when one team delivered the prisoner, the other was left carrying an empty cage. Now a cage whose team survived the load just finishes its transfer; only a cage with no team or half a team is cancelled and restarted.
- Two mods declaring a travel button or `map_start` for the same map no longer produce two buttons with the last-loaded `map_start` silently winning: the first mod in load order owns the map, the other's button and `map_start` are ignored (its content still loads there) and the conflict is reported.
- The "Mod loading problem(s)" popup is shown once per session instead of again on every travel and every return to the menu.
- Removed leftover debug text (green button numbers) drawn over the pre-travel selector's +/- buttons.
- The pre-travel selector no longer opens when travel is impossible (raid out, a blocking window open, something held, travel already under way): it used to take the chosen gold, food and goblins and hide the raid window before the travel was refused. A short notice now says why.
- Fixed gold, food and goblins taken along with the pre-travel selector being lost: they were deducted at departure but never arrived (a travel reset the carried amounts, and they were applied before the destination map loaded, which overwrote them). The day counter now also carries over to a map visited for the first time.
- Loading a save made on a mod map whose mod is no longer installed now puts the player back in their village (the vanilla map stored in the save) instead of stranding them on a map with no way back. The missing map is kept in the save untouched, so reinstalling the mod brings it back as it was. A short in-game notice tells the player why they are back in the village.
- Fixed modded content disappearing when loading a save made on a mod map. The save's map is now restored, and that map's mods loaded, before the load-time sanitizer runs; previously the sanitizer saw the map mod's cells and units as orphans and replaced them. The old menu-time "peek" workaround read the wrong save slot in practice and has been removed.
- Fixed crash on first visit to a map whose `map_start` lists `cells`: the cell data was written to the separator slot instead of the new cell.
- T69 (return entries) now checks the map you are actually on. On the vanilla map it is skipped instead of failing for every map mod, since return buttons only exist while on a modded map.

### Example Mod

- Every cell in `GNX/example_mod` and `docs/example_mod` now has a complete `physical` block (standard, large, tent and XL templates). Previously most cells had none and could not load.
- The example map's travel button moved from x 185 to 210, so its label is no longer cut off by the raid panel's edge.
- `compatible_game_versions` updated to `1.39`. Doc examples in `GNX_MODDING.md` and `TUTORIAL.md` updated to match.
- `GNX_MODDING.md` section 7 now lists the required `physical` fields for new cells.

### Tooling

- **`tools/gnx_test.py`**: automated test harness. Patches `GNX/gml` into a dedicated test copy of the game with the UTMT CLI, boots it, and reports the in-game test suite. A GML compile error, a runtime error, or a mod-loading popup is reported with its full text instead of hanging.
- **Scenarios** (`tools/scenarios/*.json`): scripted in-game tests (save/reload round-trip, multi-map travel, save/load and menu flows, followers staying attached to off-screen cells, off-screen cells keeping running, transfer cells across save/reload, loading a save whose mods were removed, example mod loading). The harness backs up and checks the player's save slots around every run. They use their own save slot and never touch player saves. A small `harness_map` test mod covers multi-map without depending on the example mod.
- Patch files (`GNX/diffs/`, `GNX/gnx.patch`) are now generated per changed `.gml` file only, by `tools/regen_patches.py`. The previous `gnx.patch` also contained unmodified vanilla files, backup copies and a local settings file.

## v1.4.7

**Game version:** 1.39

### New Features

- **`only_listed_cells` class constraint**: classes declaring `"only_listed_cells": true` in `classes.json` can only enter cells whose `required_class` includes them. Enforced across all slot availability checks, carry range checks, and type checks.
- **`clothing_giant` tier**: new clothing sprite set for GIANT cells (h_type 37), alongside the existing `clothing_standard`, `clothing_big`, and `clothing_tent` tiers. Declare `clothing_giant` in `classes.json` with the same phase/sprite structure as the other tiers.
- **Dairy and giant cell sprite overrides**: modded classes can now override sprites on dairy cells (`dairy_blink` key in `mon_spr_overrides`) and giant cells (body, pen, touch, enter, head sprites for goblin, hobgoblin, and ogre). Giant cell clothing is also overridable via `giant_cloth`.
- **Folder sprite loading**: `gnx_resolve_sprite` now supports `"mode": "folder"` to load numbered PNGs from a subdirectory as animation frames, sorted numerically. Also adds `"origin_from"` to copy origin from a vanilla sprite, and `"from_game"` to reference sprites already in data.win.

### Bug Fixes

- Fixed transfer cells not working after loading a save. Carry state (`char_state`, `h_step`) and carry/load flags are now reset on load so the cell re-dispatches transfers from scratch.
- Fixed "only 1 hobgoblin" bug on transfer cells after load. Saved `h_step=1` skipped the load phase that spawns the second hobgoblin.
- Added `instance_exists()` guards on all 5 sites that dereference `carry_start_id` / `carry_end_id` without checking the instance is alive (s_mouse_action, s_slot_function x2, s_mon_remove, s_mon_draw).
- Fixed two vanilla copy-paste bugs in `scr_occupy_slot` case 17: the `carry_end_id` cleanup block wrote to `carry_start_id.slot_data.carry` instead of `carry_end_id`, leaving the end cell's carry flag stuck.
- Added carry/load flag sweep on save load. Clears orphaned flags on cells that no hobgoblin actually references.
- Added `gnx_slot_purge_dead_refs()` to clean dead monster refs from cell placement and unit lists. Runs on cell wake-up from off-screen sleep, unit removal, and monster arrival.
- Fixed `scr_slot_carry_idle` milk class check: any class with `scr_unit == 0` now qualifies, not just hardcoded class 9.
- Relaxed T16 test so classes providing `clothing_giant` instead of `clothing_standard` pass mod class validation.
- Reverted the off-screen culling from v1.4.6 that broke gameplay: buttons, monsters, tents and props now follow their cell every frame again, on or off screen (prisoners no longer disappear or end up on the wrong floor), and step culling is off by default (`gnx_cull_step_off`), so mood, prison and cell logic no longer depend on where the camera is. Draw culling stays, which keeps most of the FPS gain.

## v1.4.6

**Game version:** 1.39

### New Features

- **XL Cell** (slot type 6): 150px wide cell with dedicated background sprites. Build menu adds a 5th option "XL CELL" (500 gold). Clicking an empty XL cell opens the `xl_breed` category list; occupied XL cells open the cell mod window. Background cycles between default, pillar, rock, and brick styles. Mod cells opt in via `"category": "xl_breed"` in `cells.json`.
- **Shrine monster sprite overrides**: goblin, hobgoblin and ogre sprites (body, hand, pen, outlines, touch, enter) on the shrine cell can be replaced per class via `mon_spr_overrides` in `classes.json`. Shrine background, dirt and sign are also replaceable per class (`shrine_bg`, `shrine_dirt`, `shrine_sign`).
- **Chains ogre body override**: the ogre body on the chains cell can be replaced per class (`ogre_chain_body` in `mon_spr_overrides`).
- **Cell patch merging**: multiple mods can now patch the same vanilla cell. `required_class` and `by_class` entries merge instead of being overwritten; the later-loaded mod wins only for classes it explicitly defines. A phase without `spr_array` keeps existing arrays.

### Performance

- Camera Y culling on `obj_slot` Draw and Step events — skips all processing for off-screen slots. On a 74-floor save (4883 slots), only ~100 slots per frame run draw/step logic instead of all 4883.
- Camera Y culling on `obj_mon` Draw and Step events — same treatment for ~880 monster instances.
- Camera Y culling on `obj_button` Draw and Step events — 1625 world-space buttons culled, GUI buttons unaffected.
- Camera Y culling on `obj_empty` Draw and Step events — ~250 empty slot instances culled.
- Camera Y culling on five per-frame `with()` loops in `scr_main_end_step` (button follow, mon follow, tent position, prop position, slot cleanup).
- Throttled ambient speaker scan (`scr_gnx_goblin_visible_speakers`) from every frame to every 15 frames.
- Replaced vanilla zoom-based 4-condition bounds check with fast Y check in slot and mon draw.
- Perf counters moved from individual draw functions to Draw_0 event level for accurate culling stats.
- Net result on a 74-floor endless tower save: **12 FPS → 35-38 FPS** (1080 Ti / i7 / 16GB).

### Bug Fixes

- Fixed crash when loading a save with a goblin mid-drink: `spr_data` is now restored for every `mon_step` value (added `default` case to the restore switch).
- Fixed crash when clicking a quest notification whose event lost its dialog (e.g. after editing `quests.json` between saving and loading). Silent notifications are now skipped during restore, and `scr_gnx_dialog_render` exits cleanly when the event has no `dialog` field.
- Fixed watchdog spamming hundreds of log lines every 60 frames for walking/wandering monsters. Walking monsters (state 5/6) legitimately use `draw_self()` and no longer trigger the repair loop.
- Fixed `instance_exists(-1)` bug in watchdog and monster draw code. In GameMaker, `instance_exists(-1)` returns true (means "all instances"), so slot_id must be checked for -1 before calling `instance_exists()`.
- Fixed crash in tent draw function when `mon_data.h_type` is not set on orphaned tent monsters.
- Fixed monsters walking in place after loading a save. Post-sanitize sweep now snaps walk/wander-state monsters within 10px of their slot to the slot position and sets them to hold state.
- Fixed crash when toggling UI debug unit trace on monsters without `slot_width` in their `spr_data`.
- Shrine touch/enter sprites are no longer drawn for `is_special` classes without their own override (they picked the wrong frame because of `skin = -1`).
- Lilith's vanilla breast overlay on shrine is now drawn only for class 8.
- Fixed false `required_class ref 'N' not found` warning on cell patches. Class numbers are stored as numbers, no longer looked up as names.
- Fixed scrollbar not rendering: `instance_exists(obj_window)` always returned true because the raid window singleton is permanently alive. Removed the window check; scrollbar now shows whenever the nest is taller than the viewport.
- Fixed scrollbar color leak: `scr_gnx_draw_scrollbar` set brown `draw_set_color` without resetting to `c_white`, causing gold amounts, unit names, and other text to render in wrong color.
- Fixed carry/transfer cell regression: watchdog was detaching carry hobgoblins (states 7/8/9) and repairing walking goblins (state 0), breaking carry animations and causing invisible/teleporting goblins.
- Fixed crash in `scr_mon_state_carry_idle` when the lead hobgoblin was destroyed mid-carry (`mon_placement[0]` held a dead instance ref).
- Watchdog hardened: simplified skip logic from fragile state skip-list to `mon_state != 1` (only state 1 goblins need repair/detach). Added `continue` after DETACH to prevent cascade into later checks.
- Watchdog moved from per-frame (every 60 frames) to once-after-load in `scr_patch_update_post` — the only time broken draw states exist is right after save restore.
- Fixed dead watchdog Block 4: was checking `slot_data.unit_data` (never exists) instead of instance-level `unit_data` on `obj_slot`.
- Fixed tool action crash when spawning modded classes: `int64` hash IDs from `gnx_class_name_to_id` caused type mismatch. Now cast to `real()`.
- Tool `spawn_unit` action now accepts string class refs (`"mod_name.ClassName"`) in addition to numeric IDs.
- Fixed `class_name` display in tool/debug UI: resolves numeric class_id to registry name.
- Tool actions on unknown class IDs now show an error popup instead of crashing silently.
- Added `mod_name` field to cell and class registry entries for better debug traceability.
- Fixed `mon_step` save guard: drink-state goblins no longer crash on load when `mon_step` has an unrecognized value.
- Fixed crash on malformed atlas `uv.json`: `json_parse` in `gnx_load_atlas_mod` now wrapped in try/catch with logged error, preventing crash on corrupted mod atlases.
- Fixed potential crash in `scr_unit_removal` for multi-monster cell (h_type 36): `mon_placement` swap now guards each slot access with `!= -1` check before accessing `.mon_data`.
- Fixed `scr_unit_removal` missing `break` after `h_unit_list` placement match — loop continued iterating unnecessarily after finding the target.
- Fixed `scr_set_mon_spr_data` crash when `anim_struct` is uninitialized (-1): now falls back to `frame_c = 0`.
- Added `default: return` to `scr_delete_save` switch to guard against out-of-range save slot index.
- Removed dead `var _spr = spr_idle` assignment in save-load hobgoblin state restore.

## v1.4.5

**Game version:** 1.39

### New Features

- **Multi-monster cells**: cells can hold 2+ goblins. Set `max_mon_num` in the `physical` block, use `mon_placements` to control which species goes in each slot, and `mon_positions` to offset draw positions. Per-slot sprite overrides via `mon_spr_p1`/`mon_spr_p2`/etc.
- Modded classes can now appear as **tower bosses**. Add a `tower_boss_condition` to `classes.json` (state_equals, has_unit, quest_complete, etc.) and the class enters both floor 1 and endless tower encounter pools.
- **Locked cells**: set `"locked": true` in `cells.json` to keep a cell out of the build menu until an `unlock_cell` quest side effect grants it.
- Fixed-mode cells now support `by_class` and `by_mon_type` in phase sprite blocks, overriding the `spr_array`/`spr_c_array` when a specific class or monster type occupies the cell. Nest `by_mon_type` inside `by_class` for class + monster combos.
- `required_class` accepts an array of class refs, so one cell can allow multiple specific classes. Also fixes vanilla special cell class restrictions not recognising modded classes.
- `compatible_game_versions` now uses intersection matching against `gnx_accepted_versions`. Mods targeting `"1.39"` keep working on future 1.39.x patches without manifest updates.

### Bug Fixes

- Fixed invisible goblins on pleasure and tittyfuck cells: the last goblin wasn't drawing. Touched `s_mon_data.gml`, `obj_mon_Draw_0.gml`, and several sprite dispatch/draw files.
- Uninitialized `spr_data` on modded cells was causing fallback to wrong sprites.
- Missing `start_frame` defaults for multi-phase cells. Animation started at frame 0.
- Unit removal on cells with 2+ monsters wasn't cleaning up all slots.

### Documentation

- Modding reference updated: multi-monster cells, tower boss condition (new section 14), locked cells, by_class/by_mon_type overrides, per-placement sprites, required_class arrays.
- Tutorial updated with tower boss, locked cells, and multi-monster cell examples.
- Example mod updated: new DOUBLE PIT multi-monster cell, locked SIREN POOL, tower_boss_condition on SIREN class, by_class/by_mon_type on RITUAL cell.

## v1.4.2

**Game version:** 1.38

### Bug Fixes

- **Atlas packer: wrong frame counts**: the packer looked for `"path"` in classes.json but GNX uses `"strip"`, causing every sprite to fall through to heuristic frame-count inference. Most multi-frame strips got wrong counts, producing misaligned frames, wrong cell types, and skin-tone cycling in atlas mode.
- **Atlas packer: trailing comma tolerance**: classes.json files with trailing commas (valid in JS, not JSON) caused a silent parse failure, compounding the frame-count bug.
- **Atlas packer: missing sprite origins**: the packer did not read `xorig`/`yorig` from classes.json, so all atlas sprites rendered with (0,0) origin instead of their declared offsets (typically bottom-aligned). Origins are now written into uv.json and applied at load time.
- **Atlas runtime: origin fallback**: if an atlas SprRef has no origin but the caller's JSON declares one, the resolver now applies it. Covers atlases packed before the origin fix.

### Tools

- Updated `gnx_atlas_pack.py` with all fixes above. Mods using atlas mode should re-pack with the updated tool.

## v1.4.1

**Game version:** 1.38 (rebased from 1.33)

Everything below is new since the last public release (v1.3.11, game 1.33).

### New Features

- **Rebased to game version 1.38**: full rebase of all 49 patched scripts from vanilla 1.33 to 1.38. All new vanilla content (cells, sprites, UI changes) is preserved. Existing mods only need to update `compatible_game_versions` in their manifest.

- **Standalone Installer**: GNX now ships as a single `.exe` that patches the game directly  - no mod manager, no downloads, no command line. Drop it next to `GoblinNest.exe` and run. Supports install, update-in-place (run a newer exe), restore/uninstall, and drag-and-drop mod `.zip` install. Based on fossil-delta binary patching (inspired by Jadwick's GBF).

- **Multi-Map Travel** (`map`, `map_button`, `map_start` in `manifest.json`): mods can declare a second map  - a fully independent dungeon the player travels to and from via a button on the gameplay screen. Each map has its own floor layout, cells, monsters, raid state, quests, and economy. State is frozen on departure and restored on return. Day counter is shared across all maps. First visit applies configurable starting state (floors, gold, food, mood, goblins). Deferred mod loading ensures map-specific content only loads when needed. Save/load fully supported with map label shown on save-select screen.

- **Custom Decorative Props** (`props.json`): mods can now add custom props to the edit-mode menu with custom sprites, placement offsets, random flip, and per-group positioning (top/mid/bot). Full save/load support with orphan sanitize on mod removal.

- **Custom Birth Sprites** (`birth_spr` in `classes.json`): modded classes can define per-cell-type, per-species infant/birth prop sprites. Supports birth_1, birth_2, bind, tent walls, and giant cells.

- **Unsaved Progress Warning**: "Return to Menu" now shows a confirmation dialog ("Unsaved progress will be lost!") before quitting to the menu.

- **Atlas Packing** (optional performance): texture atlas system (`gnx_atlas_pack.py`) packs sprite strips into large atlas PNGs, cutting texture pages from hundreds to single digits, VRAM by ~45%, and boot time from 94s to 1.8s. Fully backwards-compatible.

### Bug Fixes

- **SprRef/Atlas draw regression** (Bug #7/#9): fixed invisible sprites when 4+ mods loaded in atlas mode. Restored `gnx_draw_sprite_ext` wrappers on all registry-sourced draw calls.
- **Hand position regression** (Bug #10): custom `hand_x`/`hand_y` values now apply correctly.
- **Birth sprite regression** (Bug #17): SprRef-aware infant prop rendering via `scr_draw_prop_infant_gnx`.
- **Debug overlay removed**: disabled `show_debug_overlay(true)` that was causing the GameMaker debug menu bar and FPS counter to appear.

### Documentation

- Full modding reference updated for 1.38 (all JSON schemas, new sections for props, birth sprites, multi-map, atlas packing).
- Fixed `cells.json` schema errors in docs.
- Updated tutorial and example mod compatibility from 1.33 to 1.38.
- Updated README with standalone installer as recommended install path.
