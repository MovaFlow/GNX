# GNX Modding Guide

Reference for writing mods for Goblin Nest with GNX (Goblin Nest Extender) 1.6.1, game version 1.40. Written by Mav. Quests have their own reference in `QUESTS_SCHEMA.md`; a step-by-step walkthrough is in `TUTORIAL.md`.

## Contents

- [New stuff (next release)](#new-stuff-next-release)
- [New stuff (GNX 1.6.1)](#new-stuff-gnx-161)
- [New stuff (GNX 1.6)](#new-stuff-gnx-16)
- [New stuff (GNX 1.5.4)](#new-stuff-gnx-154)
- [New stuff (GNX 1.5.3)](#new-stuff-gnx-153)
- [New stuff (GNX 1.5.2)](#new-stuff-gnx-152)
- [New stuff (GNX 1.5.1)](#new-stuff-gnx-151)
- [1. How to read this guide](#1-how-to-read-this-guide)
- [2. Glossary](#2-glossary)
- [3. Mod folder and loading](#3-mod-folder-and-loading)
- [4. manifest.json](#4-manifestjson)
- [5. Sprites](#5-sprites)
- [6. Classes (classes.json)](#6-classes-classesjson)
- [7. Clothing maps: how a class looks in each cell](#7-clothing-maps-how-a-class-looks-in-each-cell)
- [8. Cells (cells.json)](#8-cells-cellsjson)
- [9. The physical block: how a cell behaves](#9-the-physical-block-how-a-cell-behaves)
- [10. Cell sprites: human_spr and monster_art](#10-cell-sprites-human_spr-and-monster_art)
- [11. Multi-monster cells](#11-multi-monster-cells)
- [12. Patching vanilla cells and classes](#12-patching-vanilla-cells-and-classes)
- [13. Raid spawns and the trade shop](#13-raid-spawns-and-the-trade-shop)
- [14. Pregnancy and birth](#14-pregnancy-and-birth)
- [15. Bosses: cage escape and tower](#15-bosses-cage-escape-and-tower)
- [16. Special classes and monster sprite overrides](#16-special-classes-and-monster-sprite-overrides)
- [17. Tools (tools.json)](#17-tools-toolsjson)
- [18. Sounds (sounds.json)](#18-sounds-soundsjson)
- [19. Props (props.json)](#19-props-propsjson)
- [20. Atlas packing](#20-atlas-packing)
- [21. Multi-map travel](#21-multi-map-travel)
- [22. Scene timing: frame counts, start, ej and loop strips](#22-scene-timing-frame-counts-start-ej-and-loop-strips)
- [23. Intermissions](#23-intermissions)
- [24. Underground cells](#24-underground-cells)
- [25. Items and raid loot (items.json)](#25-items-and-raid-loot-itemsjson)
- [26. Checking your mod: schemas and check_mod.py](#26-checking-your-mod-schemas-and-check_modpy)
- [27. Raid stages (raids.json)](#27-raid-stages-raidsjson)
- [28. Custom monster types (monsters.json)](#28-custom-monster-types-monstersjson)
- [29. Cell triggers: reacting to events](#29-cell-triggers-reacting-to-events)
- [30. Guide pages (guide.json)](#30-guide-pages-guidejson)
- [Appendix A. Vanilla IDs and cell list](#appendix-a-vanilla-ids-and-cell-list)
- [Appendix B. Troubleshooting](#appendix-b-troubleshooting)
- [Appendix C. Old monster keys](#appendix-c-old-monster-keys)

## New stuff (next release)

| What | Details |
|---|---|
| Worker cells: `worker`, triggers `on_work_start`, `on_work` | [29.8](#298-worker-cells-monsters-that-work-in-a-cell) |
| MATCH on the load page (the mods a save was made with), ALL ON / ALL OFF in the MODS menu | [4.5](#45-requires-and-the-mods-menu) |
| Raid loot that drops again every time: `repeat`, `chance` | [25.2](#252-raid-loot) |
| Underground pits in standard and XL cells: `ug_size` | [24.8](#248-standard-and-xl-pits-ug_size) |
| Your own pages in the in-game guide: a MODS tab (`guide.json`) | [30](#30-guide-pages-guidejson) |
| DIALOGUE log (settings > DEBUG): every dialogue seen in the save, replayed in the dialogue box | [17.3](#173-built-in-menus-spawn-and-gnx-debug) |
| CAPTIVES guide (settings > DEBUG): every class with her births and own cells; class key `lore` | [17.3](#173-built-in-menus-spawn-and-gnx-debug) |
| Cell sound types: `"sfx_type": "none"` (no voice) and your own sound sets (`sfx_sets` in sounds.json) | [18.5](#185-cell-sound-types-sfx_type) |
| Breed and birth counter on every captive (`BRED n  BIRTHS n` in her hover window) | [14.3.1](#1431-breeding-keys-always_preg-birth_class_by_father-birth_count-milk_by_father) |
| One monster for several captives: seat key `place`, `physical.shared_preg` | [11.6.1](#1161-one-monster-for-several-captives-place) |
| Several monsters on one captive: seat keys `places`, `preg_places` | [11.6.2](#1162-several-monsters-on-one-captive-places) |

## New stuff (GNX 1.6.1)

**In short:** what GNX 1.6.1 adds, in one place. Set `"min_gnx_version"` to `"1.6.1"` in a mod that uses any of this ([4.2](#42-the-version-check)): GNX 1.5.1 to 1.6 then refuse the mod and ask the player to update.

| What | Details |
|---|---|
| Cells that need and make resources: `scene_requires`, side effects `add_milk`, `unlock_prop`, conditions `food_gte`, `milk_gte` | [29.6](#296-cells-that-use-up-and-make-resources) |
| Cells that act on other cells: timers (`triggers.every`), `milk_nearby`, `send_captive` | [29.1](#291-how-a-trigger-runs), [29.6](#296-cells-that-use-up-and-make-resources) |
| Shrine food (`food_every`) and DRINK cells (`"like": "DRINK"`) | [9.10](#910-advanced-vanilla-pattern-fields) |
| Monsters among a cell's layers: `[14, placement]` | [9.4](#94-layers-what-gets-drawn) |
| Squirt and splash per placement: `physical.place_fx` | [11.5](#115-independent-places) |
| Item costs for cells: `item_price` | [8.8](#88-item_price-items-a-build-costs) |
| Art that changes during play: conditional `sprite_replace`, `sprite_variants` | [5.10](#510-art-that-changes-during-play-conditions-and-sprite_variants) |
| Cells left out of the build menu per map: `disabled_cells`; travel type `"none"`; `floors_allowed` / `allow_floors` | [21.5](#215-disabled_cells-cells-left-out-of-the-build-menu-on-a-map), [21.2](#212-map_info), [21.3](#213-map_start) |
| `free_cells_when` frees a class kept to its own cells | [6.3](#63-core-fields) |
| Breeding keys: `always_preg`, `birth_class_by_father`, `birth_count`, `milk_by_father` | [14.3.1](#1431-breeding-keys-always_preg-birth_class_by_father-birth_count-milk_by_father) |
| Monster types that carry (TRANSFER) and patrol, `jobs`, `"mood": false` | [28.2](#282-keys), [28.5](#285-where-a-type-name-works) |
| Music: `music.drop_vanilla` per track | [18.9](#189-music) |
| Mod cell blueprints in the colour of their category; GNX and game versions in the mod error box | [8.4](#84-category-build-menu-tab-and-cell-size), [3.5](#35-the-log-file-gnx_debugtxt) |

## New stuff (GNX 1.6)

**In short:** what GNX 1.6 adds, in one place (most of it by Mav). Set `"min_gnx_version"` to `"1.6"` in a mod that uses any of this ([4.2](#42-the-version-check)): GNX 1.5.1 to 1.5.6 then refuse the mod and ask the player to update.

| What | Details |
|---|---|
| Several captives in one cell: `physical.prisoners`, each captive in her own seat with the monster of her own place, `loop_solo` | [11.6](#116-several-captives-physicalprisoners) |
| Seats with `loop_variants` (a variant's `prisoners`), HOME per seat, `remove_spent` and cell triggers per seat | [11.6](#116-several-captives-physicalprisoners), [10.11](#1011-loop_variants-other-loop-poses) |
| Tentacle seats: `tent_loop`, `tent_ej`; `monsters_join` in a cell with seats | [11.6](#116-several-captives-physicalprisoners) |
| Tower lures (`tower_lure`) and mod items in the raid shop (`shop`) | [25.3](#253-tower-lures-and-the-raid-shop) |
| Tower quest conditions `tower_floor_every`, `tower_climbed_gte` | QUESTS_SCHEMA.md |
| Saves name the mod items they hold, and the log says when a number changed meaning | [25.1](#251-items) |

## New stuff (GNX 1.5.4)

**In short:** what GNX 1.5.4 adds, in one place. Set `"min_gnx_version"` to `"1.5.4"` in a mod that uses any of this ([4.2](#42-the-version-check)): GNX 1.5.1 to 1.5.3 then refuse the mod and ask the player to update; GNX 1.5.0 and older do not know the key and load the mod without the new parts.

| What | Details |
|---|---|
| Re-skins drawn from your atlas: a `sprite_replace` entry `{"atlas": "<entry>"}` costs no sprite frames, so a mod can dress every girl | [5.9](#59-replacing-game-sprites-sprite_replace) |
| Trimmed atlas frames: `ox`, `oy` in a frame and `w`, `h` in an entry of `uv.json` | [20.3](#203-uvjson-format) |
| Tentacle monster types: `"like": "tentacle"`, a cell's `tentacle_type`, the art keys `tent` and `tent_ej` | [28.10](#2810-tentacle-types) |
| Several cells files: the manifest's `cells` can be a list | [4.4](#44-data-file-keys) |
| Breed and give birth in one cell: any cell whose `scr_h` ends with `scr_slot_h_giant_birth`, `scr_slot_h_giant_birth_ej` | [9.5](#95-scr_idle-and-scr_h-the-scene-scripts) |
| A player can keep captives out of the frog shrine, per floor and per cell | [24.7](#247-effects-transfer-and-the-frog-shrine) |

## New stuff (GNX 1.5.3)

**In short:** what GNX 1.5.3 adds, in one place. Set `"min_gnx_version"` to `"1.5.3"` in a mod that uses any of this ([4.2](#42-the-version-check)): GNX 1.5.1 and 1.5.2 then refuse the mod and ask the player to update; GNX 1.5.0 and older do not know the key and load the mod without the new parts.

| What | Details |
|---|---|
| Custom monster types: `monsters.json` and the manifest key `monsters` add a type such as a wolf, with its own name, numbers and art, that behaves like the game monster it is `like` | [28](#28-custom-monster-types-monstersjson) |
| A type name works wherever mods name monster types: `mon_types`, `mon_placements`, `by_mon_type`, `preg_mon_type_override`, `birth_class`, `birth_spr`, `spawn_mon`, `map_start` troops, a cell's `monster_art` and the `sounds.json` species. The numbers 0-3 keep meaning the game's four; a number from 4 up is a mod error | [28.5](#285-where-a-type-name-works) |
| Quest dialogs with their own music: event key `music` (an OGG in `sounds/`) | [QUESTS_SCHEMA.md](QUESTS_SCHEMA.md) |
| Quest condition `tower_floor_gte`: the highest Tower floor reached | [QUESTS_SCHEMA.md](QUESTS_SCHEMA.md) |
| GNX DEBUG > NEW VOICES and the tool action `reroll_voices`: every captive gets a new moan voice | [17.3](#173-built-in-menus-spawn-and-gnx-debug), [17.6](#176-action-reference) |
| Mod errors where the game used to stop: quest events without `type` or `quest_text`, conditions missing a key their type needs or with an unknown `type`, a cell scene naming a script the game does not have | [Appendix B](#appendix-b-troubleshooting), `CHANGELOG.md` |

## New stuff (GNX 1.5.2)

**In short:** what GNX 1.5.2 adds for monster sprites, captive art, classes and quests, in one place. Each part links to the section it extends and says what GNX 1.5.1 does with the same JSON, so one mod can work on both. Set `"min_gnx_version"` to `"1.5.2"` in a mod that uses any of this ([4.2](#42-the-version-check)): GNX 1.5.1 then refuses the mod; GNX 1.5.0 and older do not know the key and load it without the new parts.

| What | Details | GNX 1.5.1 with the same JSON |
|---|---|---|
| `monster_art` in a cell: a monster's sprites per phase, with variants, lists, `"none"`, anal blocks and places, for new cells and patches of vanilla cells | [10.8](#108-monster_art-monster-sprites-in-a-cell) to [10.10](#1010-anal-scenes-places-vanilla-cells-and-where-art-is-not-drawn) | the key is unknown: with min version set, the mod is refused; without it, the cell shows its old `mon_spr` or vanilla monsters |
| `monster_art` in a class: swap a vanilla monster sprite on the captives of that class, by address | [16.7](#167-monster_art-by-class-and-for-all-monsters) | unknown, as above |
| `monster_art` in the manifest: the same for every class, and `world` art for how goblins, hobgoblins and ogres stand, walk and carry, at any size | [16.7](#167-monster_art-by-class-and-for-all-monsters), [16.8](#168-world-art-how-monsters-stand-walk-and-carry) | unknown, as above |
| The list of every address, and which other phases and monsters draw the same game sprites | [16.9](#169-address-list) | not available |
| "Which key do I use": `sprite_replace` or `monster_art` | [§10](#10-cell-sprites-human_spr-and-monster_art) | not available |
| The old monster keys (`mon_spr`, `mon_spr_hob`, `mon_spr_ogr`, `_pN`) moved to an appendix; they work as before | [Appendix C](#appendix-c-old-monster-keys) | works |
| Fixes: `sprite_replace` in a mod that has an atlas, with a file named like an atlas entry; `build_mod.py` deploys the art that `sprite_replace` and `monster_art` name; a `sprite_replace` after another mod's resized sprite compares with the game's own sprite; the frame count of the MODS page includes backups of replaced sprites | [5.9](#59-replacing-game-sprites-sprite_replace), [5.8](#58-packing-tool-and-atlas) | the old behaviour |
| Clothing variants: a place of `spr_c_array` can be a list; the cell's clothing button goes through the variants, each in a colour of its own | [7.7a](#77a-clothing-variants) | a place with a list is drawn without clothes |
| Leg entries `leg_1`, `leg_2`, `leg_0`, `leg_any` in a `class_map` entry, so the bodies of one class can look different | [10.5](#105-class_map) | ignored: the entry's own tables for every variant |
| `by_mon_type` in a phase of a `class_map` entry works | [10.5](#105-class_map) | ignored |
| `tent_spr` per `class_map` entry, and `milk_spr`, `infant_spr`, `tent_spr` per leg entry, in underground cells | [Underground cells](#underground-cells-milk-and-newborn-per-class) | ignored: the entry's or the cell's for everyone |
| Milk and newborn strips with a block per skin tone, marked `"skins": 3` | [24.5](#245-milking-milk_spr), [24.6](#246-birth-and-the-newborn-infant_spr) | ignored: the first block, or the whole strip as one newborn |
| `extend`: add your classes, with their art, milk, egg and tentacle, to another mod's `class_map` cell, in any load order | [12.4a](#124a-adding-your-classes-to-another-mods-cell-extend) | skipped with a mod error |
| Class key `sell_lvl`: from which level the raid trader buys a captive of the class, or never | [Classes](#classes-milk_lvl-and-selling) | ignored: the 1.5.1 rule |
| A class or cell reference also accepts the manifest's `mod_id` or `name` in place of the folder name | [4.1](#41-fields) | only the folder name: another name matches nothing |
| Quests with several objectives, groups of cells (`h_type` lists, `category`), `cell_occupied` with a count, a captive as a reward, side effect `create_unit` | [Quests](#quests-several-objectives-groups-of-cells-captives-as-rewards) | a list `completion` never completes; the rest is ignored or never matches |
| Fixes: `h_type` written as text, quest conditions without `value`, bosses on `no_capture` levels and `until_captured`, stage coordinates, `raids.json` stage `unlock`, cell names read before the cells existed, and more | [Fixes in GNX 1.5.2](#fixes-in-gnx-152) | the old behaviour (`"h_type": "500"`, `day_gte` without `value` and a stage `pos` with fewer than two numbers stop the game) |

### Quests: several objectives, groups of cells, captives as rewards

New in GNX 1.5.2. `QUESTS_SCHEMA.md` lists the same keys.

```json
{
  "events": {
    "expand_quest": {
      "type": "quest",
      "quest_text": "Expand the nest.",
      "completion": [
        { "type": "build_count", "h_type": 11, "value": 3, "label": "DRINK" },
        { "type": "build_count", "h_type": 10, "value": 2, "label": "DISPLAY" },
        { "type": "cell_occupied", "h_type": [10, 11], "value": 5, "label": "GIRLS" }
      ],
      "reward": { "type": "unit", "class": "Witch", "level": 3 },
      "next_event": "expand_done"
    }
  }
}
```

**What this example does:** the quest is done when the player has built 3 DRINK and 2 DISPLAY cells since it appeared, and 5 of the DISPLAY and DRINK cells in the nest hold a captive. The log shows `Expand the nest. (DRINK 1/3, DISPLAY 0/2, GIRLS 2/5)`. The reward is a level 3 Witch, drawn as her head; clicking it puts her into the prison.

- **`completion` as a list:** the quest is done when every objective holds. Each build_count objective counts from the moment the quest appeared, on its own, also across saving and loading. An empty list never completes and is reported, like a quest without `completion`.
- **Progress in the text:** every objective that counts something shows `done/value` after `quest_text`: `build_count`, `cell_count`, `cell_occupied`, `unit_count` and `has_item`, also as a single `completion`. The optional `"label"` stands before its numbers and is translated like the quest's text. The quest log is narrow: keep `quest_text` and the labels short. The text updates whenever the quest is checked, so with `completion_hook` `"cell_built"` a captive put into a cell shows only at the next build; leave the hook out (`"frame"`) for `cell_occupied`.
- **Groups of cells** in `build_count`, `cell_built`, `cell_count` and `cell_occupied`:
  - `"h_type"` can be a list: `[31, 32, 29]` or `["my_mod.ALTAR", 3]`; the cells of all of them add up.
  - `"category"` names a build tab, as `category` in cells.json ([8.4](#84-category-build-menu-tab-and-cell-size)): `"t_breed"` is every tentacle breeding cell, vanilla and modded; a list of tabs works too. `h_type` and `category` together add up. A name that is no tab is a mod error and names no cell.
  - "3 of T.WALL 1, 3 of T.WALL 2 and 4 of T.WALL 3" is three objectives in a list; "10 tentacle cells of any kind" is one objective with `"category": "t_breed"`.
- **`cell_occupied` with `"value"`:** how many of the cells it names must hold a captive; 1 when left out, as before.
- **Reward `"unit"`:** `"class"` is a class name of the mod, `"<folder>.<name>"` or a class ID; `"level"` is the captive's level (special classes 5, 6 or 7, others 0–4 or 6, as the TOOLS button `create_unit`). The captive is made when the quest appears and kept in the save until the reward is claimed. With the prison full, the reward stays in the log: `Prison is full!`. An unknown class is a mod error and gives no reward.
- **Side effect `create_unit`** (`{"type": "create_unit", "class": "Witch", "level": 3}`): puts a new captive into the prison when the event fires; with the prison full she is lost and the player sees `Prison is full!`.
- GNX 1.5.1 does not know these: a list `completion` never completes, `category` and `h_type` lists never match, `"value"` of `cell_occupied` is ignored, a `unit` reward gives nothing, `create_unit` is skipped.

### Fixes in GNX 1.5.2

These fixes come on top of GNX 1.5.1.

- **`h_type` written as text** ([8.3](#83-h_type-the-cells-id)): `"h_type": "500"` is read as 500. Before, the text went into the cell registry and the game stopped at the first such cell built or loaded (`scr_set_slot_h_data`: `spr_slot` not set). Text that is no number is a mod error, and the cell gets its hash ID as if `h_type` were left out: `[GNX] ERROR: Mod 'my_mod': cell 'ALTAR' has h_type ALTAR, not a number; it gets its own id, as without h_type`. A negative number or a fraction is a mod error with the same result (`-1` means "no cell" to the game).
- **Quest conditions without their value:** `day_gte` and `day_every` without `value`, and `class_unlocked` without `class`, stopped the game whenever they were checked. `value` is now 1 when left out (`day_every` then holds every day); `class_unlocked` without `class` never matches.
- **Blueprint pieces of underground and XL cells** ([§24](#24-underground-cells)) are kept when the player presses the inventory's sort button. The sort kept only blueprints of cells on the vanilla build tabs, so pieces of `ug_breed` and `xl_breed` cells, of cells of a mod not loaded on this map, and of removed mods were deleted.
- **Cell names in `classes.json` conditions** (`raid_spawns`, `cage_escape`, `tower_boss_condition`) no longer give a "cell not found" error at every start: they are read before any cell is loaded, and read again once every cell is. A name still missing then is reported once.
- **Cell names in `map_info.unlock`** ([21.2](#212-map_info)), such as `{"type": "cell_built", "h_type": "my_mod.GATE"}`, now work. They were read before any cell was loaded and never again, so the map never opened.
- **Cell names of a map mod in quests:** after a save was loaded from the menu, or after RELOAD MODS, a quest condition or side effect naming a cell of a map mod never matched. The names are now read again once the map mod has loaded. A quest naming a cell of a map mod that is not loaded on this map is a log line, not a mod error.
- **A save made mid-scene, loaded after the cell's `scr_h` got shorter:** the cell goes back to idle and the scene's monsters leave. Before, they stayed in the cell, which then called nobody and stood still until the captive was taken out.
- **Bosses of `raids.json` levels** ([27.2](#272-levels)): on a `no_capture` level the level's own `boss` can be captured now; `until_captured` goes by that boss only, for a boss of any class, and counts her only once she is in the cage after the raid.
- **Coordinates** (`map_info.vanilla_stages.<STAGE>.pos`, a `raids.json` stage `pos`, `path` points, `map_info.nest`) that are not two numbers are mod errors; before, a short list stopped the game and text was read as 0 ([27.4](#274-cart-routes)).
- **A `raids.json` stage `unlock` that is no condition** is a mod error and the stage stays hidden; before, the stage was there from the start ([27.1](#271-stages)).
- **A cell turned off** left the off switch in its slot, so the next cell built there started off. A new cell now starts on.
- **`build_count` quests in another language:** the quest log translates the quest's text and adds the progress after it, `(2/4)`.
- **Translated texts that GNX draws itself** (mod names and details in the MODS menu, mod stage names on the raid map, the tool window's title) use their language's font, as the game's own texts do. A prop menu group with a translated name shows its "new" dot again.
- **Log noise:** an unknown item name (`has_item`, `give_item`, `take_item`, item rewards) is reported once, not in every frame. A `raids.json` that `manifest.json` does not declare is logged, like the other data files.

## New stuff (GNX 1.5.1)

**In short:** what GNX 1.5.1 adds or changes for mods, in one place. Each part links to the section it extends and says what GNX 1.5.0 does with the same JSON, so one mod can work on both. The main menu shows `GNX 1.5.1`.

| What | Details | GNX 1.5.0 with the same JSON |
|---|---|---|
| `physical.ej_return`: the frame the ejaculation goes back to for its next hold | [ej_return](#ej_return-and-the-ejaculation-key-frames) | ignored: back to `ej_start` |
| Intermissions with independent places, the new `ej_end`, `physical.join_skip` | [Independent places](#independent-places-intermissions-ej_end-join_skip-and-speed) | intermissions there are a mod error and ignored; `join_skip` ignored |
| `physical.speed` with independent places | [Independent places](#independent-places-intermissions-ej_end-join_skip-and-speed) | ignored |
| With independent places, the captive plays the ejaculation of a monster that is alone in the cell | [Independent places](#independent-places-intermissions-ej_end-join_skip-and-speed) | she stays in her loop |
| `milk_spr` and `infant_spr` per class in an underground `class_map` cell | [Underground cells](#underground-cells-milk-and-newborn-per-class) | ignored: the cell's own for every class |
| Milk and newborn strips of underground cells checked before the mod loads | [Underground cells](#underground-cells-milk-and-newborn-per-class) | not checked: a broken strip draws nothing |
| A `class_map` underground cell with `default` lets every class in | [Underground cells](#underground-cells-milk-and-newborn-per-class) | only the listed classes |
| Class key `milk_lvl` | [Classes](#classes-milk_lvl-and-selling) | ignored: the vanilla rule |
| Special classes sell to the raid trader from level 6 only | [Classes](#classes-milk_lvl-and-selling) | every class sells at any level |
| Quest condition `build_count`: cells the player builds, with the progress in the quest text | [Quests](#quests-build_count) | never true: the quest never completes |
| Manifest key `min_gnx_version`: an older GNX does not load the mod and asks the player to update | [4.2](#42-the-version-check) | ignored: the mod loads |
| Translations in `lang/<code>.json` | [4.6](#46-translations-lang) | ignored: the English texts |
| Launch option `-gnx-load <slot>` | [3.6](#36-starting-straight-into-a-save) | ignored: the game starts normally |
| Fixes: monsters on their way into a multi-monster cell, DRINK → BIRTH, FLOOR style and COPY DOWN, broken saves, quest conditions on cells, quests without completion | [Other fixes](#other-fixes) | the old behaviour (the quest conditions on cells and quests without completion stop the game) |

### ej_return and the ejaculation key frames

```json
{
  "physical": {
    "frames": { "loop": 8 },
    "ej_start": 2,
    "ej_hold": 6,
    "ej_return": 4
  }
}
```

**What this example does:** the ejaculation starts on frame 2 of the 8 loop frames and holds on frame 6; for each next hold it goes back to frame 4 instead of frame 2, so it plays 4, 5, 6 between two holds.

| Key | What it means | Type | Default |
|---|---|---|---|
| `ej_return` | The frame the ejaculation goes back to for its next hold, counted from 0. With `scr_slot_h_base_ej`, in underground cells and in independent places it goes there when the strip ends; with `scr_slot_h_base_ej_2` right after the hold. It cannot come after `ej_hold`, because from there the ejaculation must reach the held frame again. | number | `ej_start` |

- It works where `ej_start` and `ej_hold` work ([22.3](#223-the-ejaculation-ej_holds-ej_start-ej_hold)): in cells with `frames`, in underground cells and in independent places.
- A key frame that does not fit the strip (`ej_start`, `ej_hold` or `ej_return`) is moved into it, and the log says so once per cell, with the frames counted from 0 and as Aseprite counts them (from 1): `[GNX-WARN] cell 'BIG ALTAR': its ej has 8 frames, numbered 0-7 (Aseprite 1-8), so these key frames were moved: ej_hold 9 -> 7;`
- **Fixed:** a hold on the last frame of the strip works, and a high game speed no longer steps over the held frame.

### Independent places: intermissions, ej_end, join_skip and speed

```json
{
  "physical": {
    "intermissions": {
      "start_loop": { "speed": 6 },
      "loop_ej": { "speed": 8, "loops": 2 },
      "ej_end": { "speed": 6 }
    },
    "join_skip": true,
    "speed": { "start": 3, "loop": 10, "loop_fast": 12 }
  },
  "mon_spr": {
    "ej_end": {
      "body": {
        "leg_any": { "alpha": "gnx:gob_bar_ee", "line": "gnx:gob_bar_ee_line" }
      }
    }
  }
}
```

These keys are added to a cell with independent places ([11.5](#115-independent-places)), next to its own `physical` keys, `mon_spr` and `sprites`.

**What this example does**

- Each monster plays its intermissions on its own clock: `start_loop` between its start and its loop, `loop_ej` twice between its loop and its ejaculation, and the new `ej_end` after its ejaculation, before it leaves. Without `frames` each has the frame count of the phase it leads into (`ej_end`: the loop's), so the monsters without strips of their own can borrow the next phase's strips.
- The goblins drawn with `mon_spr` play `ej_end` with their own strips `mon_spr.ej_end`, which need the loop's frame count.
- `join_skip`: a monster that comes in while the scene runs begins where the captive is.
- `speed`: the start plays at 3 frames per second, the slow loop at 10 and the fast loop at 12.

How the intermissions play in these cells:

- `idle_start`, `start_loop` and `loop_ej` work as in [§23](#23-intermissions), but per monster. `ej_end` is new and exists only here. `ej_birth` is a mod error here (these cells have no birth), and so are `ej_end` and `join_skip` in any other cell.
- **Pictures:** `mon_spr.<name>`, and the same in `mon_spr_hob`, `mon_spr_ogr` and the placement keys ([11.2](#112-per-placement-sprite-keys)). Without `mon_spr.ej_end` a monster plays `ej_end` with its `ej` strips, or its `loop` strips when its set has no `ej` block.
- **The first monster** of a scene plays every intermission the cell declares. **A monster that comes later** plays its start and goes straight to its loop, without `start_loop`; with `"join_skip": true` it begins where the captive is instead: in the loop (also while she plays another monster's ejaculation), in `start_loop` or in the start. `loop_ej` and `ej_end` every monster plays.
- **The captive** follows the monster that is furthest on through `idle_start`, the start and `start_loop` (with the `phase_idle_start` and `phase_start_loop` tables when the cell has them), until one monster reaches its loop. From then on she stays in her loop until the cell is empty: `loop_ej`, the ejaculation and `ej_end` belong to the monsters.
- **Alone with one monster:** while a monster is the only one in the cell and plays its ejaculation, the captive plays it with that monster, frame by frame and through every hold, with her `phase_3` table, else her loop pictures. She finishes that ejaculation with it even when another monster comes in meanwhile, keeps the frame it ended on while the monster plays `ej_end`, and goes back to her loop, or to idle when the cell is empty, once it has left. Her slap sounds and drips pause meanwhile; the ejaculation brings its own sound and squirt. When the other monsters leave during a monster's ejaculation, she joins it at the frame it has reached.

| Key | What it means | Type | Default |
|---|---|---|---|
| `physical.join_skip` | A monster that comes into a running scene begins where the captive is (loop, `start_loop` or start), instead of playing its start. | true/false | false |
| `physical.speed.idle`, `.start`, `.loop`, `.loop_fast`, `.ej` | Frames per second of each part, 0.1–60. | number | 1, 2, 9, 11, 9 (the timing these cells always had) |

- The start and the loops still vary by up to 10 % per cycle, and the idle still runs twice as fast while the captive is tired.
- `speed.birth`, `speed.milk` and unknown speed keys are mod errors here. `physical.speed` in a cell that is neither underground nor independent places is a mod error too (GNX 1.5.0 ignored it without a word).
- **The frame rule for `ej_end`** ([22.5](#225-the-frame-rule-for-every-mod-cell)) is checked for every place and every species it takes, with the set the game draws them with: the species' set for that place (`mon_spr_ogr_p2`), else the species' set (`mon_spr_ogr`), else the goblin set `mon_spr`, else the vanilla ejaculation sheets (5 frames). For example: `[GNX] ERROR: Cell 'MILK BAR': intermission ej_end has 8 frames, but the ogres of place 2 have no ej_end, ej or loop strips (no mon_spr set), so they use the vanilla ej sheets (5 frames)`.

### Underground cells: milk and newborn per class

In an underground cell in `class_map` mode ([10.5](#105-class_map)), each `classes` entry, and the `default` entry, can bring its own `milk_spr` and `infant_spr`, written exactly as the cell's own ([24.5](#245-milking-milk_spr), [24.6](#246-birth-and-the-newborn-infant_spr)). Each captive is then milked and gives birth with her own strips.

```json
{
  "human_spr": {
    "mode": "class_map",
    "classes": {
      "my_mod.Witch": {
        "milk_spr": { "loop": "gnx:pit_witch_milk" },
        "infant_spr": "gnx:pit_witch_egg"
      },
      "8": {
        "milk_spr": { "loop": "gnx:pit_lilith_milk" },
        "infant_spr": "gnx:pit_lilith_egg"
      }
    }
  },
  "milk_spr": { "loop": "gnx:pit_witch_milk" },
  "infant_spr": "gnx:pit_witch_egg"
}
```

Each `classes` entry also holds its phase tables (`phase_1`, `phase_2`, `phase_4` …) as in [§24](#24-underground-cells); they are left out here.

**What this example does:** the Witch and Lilith (class 8) can enter the cell; each is milked with her own milk strip and lays her own egg. The cell's own `milk_spr` and `infant_spr` are there for GNX 1.5.0, which reads only those and gives them to every class.

- **Which strips a captive gets:** her class's entry, else the `default` entry, else none: no milk is drawn, and the birth works as without `infant_spr` ([24.6](#246-birth-and-the-newborn-infant_spr)). In a `class_map` cell the cell's own `milk_spr` and `infant_spr` are never lent to a class.
- **Both are optional; what is declared is checked before the mod loads.** GNX looks at every underground cell: its own `milk_spr` and `infant_spr`, and in `class_map` mode those of every `classes` entry and of `default`.
  - A `gnx:` key must be in the cell's `sprites`, and its image must be found: the file of `strip` or `path`, every file of `frames`, at least one PNG in `folder`, or a plain file name ([5.2](#52-where-gnx-takes-the-image-from)); a game sprite for `from_game`; or an entry of the mod's atlas ([§20](#20-atlas-packing)) whose page exists and is a PNG, with every frame inside the page.
  - A game sprite name must exist (`"spr_empty"` hides the milk in a phase on purpose); `-1` means none.
  - `milk_spr` must be an object with at least one phase key.

  Each problem is a mod error, and **the whole mod is not loaded**, as after a failed version check ([4.2](#42-the-version-check)); the lines also show in the error box at the end of loading:

  ```
  [GNX] ERROR: Mod 'my_mod': underground cell 'WITCH PIT', class '8': infant_spr 'gnx:pit_lilith_egg' is not in the cell's sprites block
  [GNX] ERROR: Mod 'my_mod': not loaded - an underground cell declares milk or newborn strips that cannot load (see the errors above)
  ```

  For `strip`, `path`, `frames`, `folder` and plain file names the check only looks for the files. For an atlas page it also reads the PNG header, to check the frames against the page size. It never reads the picture data: a PNG with a good header but broken picture data passes the check and the mod loads; that sprite fails only when GNX loads it, with the usual log line ([B.2](#b2-log-messages)), for example `[GNX] <key>: strip frames=<N> idx=-1`.

- **Who can enter** works as [24.1](#241-what-gnx-fills-in) says: a `class_map` underground cell lets in the classes listed in `classes`, and every class when it has a `default` entry. GNX 1.5.0 let only the listed classes in, even with a `default`.
- **A tentacle per class** (new in GNX 1.5.2): a `classes` entry, or `default`, can also bring its own `tent_spr`, written as the cell's own ([24.4](#244-the-tentacle-tent_spr)), so a bigger captive gets a bigger tentacle. A phase the entry leaves out keeps the cell's tentacle; a class without `tent_spr` gets the cell's. Its strips follow the frame rule like the cell's, and an entry's `tent_spr` that is no object is a mod error. GNX 1.5.1 ignores the key and draws the cell's tentacle for everyone.

  ```json
  {
    "human_spr": {
      "mode": "class_map",
      "classes": {
        "9": {
          "tent_spr": {"start": "gnx:pit_tent_big_start", "loop": "gnx:pit_tent_big_loop", "ej": "gnx:pit_tent_big_ej"}
        }
      }
    },
    "tent_spr": {"start": "gnx:pit_tent_start", "idle": "spr_empty", "loop": "gnx:pit_tent_loop", "ej": "gnx:pit_tent_ej", "birth": "spr_empty"}
  }
  ```

  Hathor (class 9) gets the big tentacle in start, loop and ej; in idle and birth, and for every other class, the cell's is drawn.
- **Per leg variant** (new in GNX 1.5.2): the leg entries of an entry ([10.5](#105-class_map)) can bring their own `milk_spr`, `infant_spr` and `tent_spr` too, so each body of a class gets its own milk and tentacle. What a leg entry leaves out is its entry's; a `tent_spr` phase neither has is the cell's. They are checked before the mod loads like the entry's.

  ```json
  {
    "human_spr": {
      "mode": "class_map",
      "classes": {
        "0": {
          "infant_spr": "gnx:pit_egg",
          "leg_1": { "milk_spr": {"loop": "gnx:pit_body1_milk"} },
          "leg_2": {
            "milk_spr": {"loop": "gnx:pit_body2_milk"},
            "tent_spr": {"start": "gnx:pit_tent2_start", "loop": "gnx:pit_tent2_loop", "ej": "gnx:pit_tent2_ej"}
          }
        }
      }
    }
  }
  ```

  Every Peasant lays `pit_egg`; each body has its own milk; variant 2 gets its own tentacle, variant 1 the cell's. The phase tables of the leg entries are left out here.

### Classes: milk_lvl and selling

```json
{
  "name": "Witch",
  "milk_lvl": 3,
  "sell_lvl": 2
}
```

| Key | What it means | Type | Default |
|---|---|---|---|
| `milk_lvl` | The level (0–4) of the milk this class gives, or `"lvl"` for the captive's own level. Used wherever milk is made: MILK 1, MILK 2, DAIRY, underground milking and the raid cages. | number or text | the vanilla rule: her level for classes 0–7, Lilith 4, every other class 1, so every mod class gives level 1 (DAIRY always 1) |
| `sell_lvl` | New in GNX 1.5.2. The lowest level at which the raid trader buys a captive of this class, 0–7; `-1` = never. Counts for dragging her onto the trader and for the trader's "sell all" buttons (prison, pregnant captives and cage). | number | special classes from level 6, the others at any level (below) |

- An `override` with `milk_lvl` replaces the earlier value ([6.2](#62-override-changing-an-existing-class)); without it the earlier value stays.
- A value that is not `"lvl"`, not a number or outside 0–4 is a mod error, for example `[GNX] ERROR: Class 'my_mod.Witch': milk_lvl must be 0-4 (7); 4 is used`.
- **Selling captives to the raid trader** ([13.5](#135-trade_stage)): special classes (the vanilla bosses 8–13 and mod classes with `"is_special": true`, [16.1](#161-what-is_special-changes)) sell only from level 6, as the vanilla bosses always did; other classes sell at any level. GNX 1.5.0 let every class through. The price stays (level + 1) × 10 gold, at most 60.
- **`sell_lvl` changes that rule for one class** (new in GNX 1.5.2): `"sell_lvl": 0` lets a special class be sold at any level, `"sell_lvl": -1` keeps a class from ever being sold, `"sell_lvl": 3` sells from level 3. Write a number: JSON `true` and `false` arrive in GNX as 1 and 0 and would be read as levels. A value outside -1–7, or text that is no number, is a mod error. An `override` with `sell_lvl` replaces the earlier value; vanilla classes can get one through an `override` too.
- **"Sell all" at the trader** (prison, pregnant captives, cage) keeps the game's own rules for classes without `sell_lvl` (in the prison it skips level-5 captives); a class with `sell_lvl` is sold there only from that level (`"sell_lvl": 0` sells her at level 5 too), and a captive kept this way stays in her prison place or cage.

### Quests: build_count

```json
{
  "events": {
    "titfuck_quest": {
      "type": "quest",
      "quest_text": "Build more Titfuck cells.",
      "reward": { "type": "gold", "amount": 1000 },
      "completion": { "type": "build_count", "h_type": 3, "value": 4 },
      "completion_hook": "cell_built",
      "next_event": "titfuck_done"
    }
  }
}
```

This is one event of a mod's `quests.json` (`QUESTS_SCHEMA.md` describes the file); its other events and the triggers are left out.

**What this example does:** from the moment the quest appears, GNX counts the TITFUCK cells (h_type 3) the player builds. The quest log shows `Build more Titfuck cells. (0/4)`, then `(1/4)` and so on; after the fourth cell the quest is done, its 1000 gold wait in the log, and `titfuck_done` follows.

| Key | What it means | Type | Default |
|---|---|---|---|
| `type` | `"build_count"`. | text | — |
| `h_type` | The cell type to count: a number ([A.4](#a4-vanilla-cells)) or `"<folder>.<cell name>"` for a mod cell. Left out: every cell type counts. | number or text | every type |
| `value` | How many builds are needed. | number | 1 |

- **What counts:** every cell the player builds from the build menu (CUSTOM included), and every cell COPY DOWN builds. Removing a cell takes nothing off. Cells a map starts with, or a tool or quest unlocks, are not built, so they do not count.
- **From when:** in a quest's `completion`, from the moment the quest appeared, also across saving and loading (the save keeps where each quest started). Elsewhere (trigger conditions, raid conditions, tool guards) it counts every build of the save. GNX 1.5.1 starts counting with this version: an older save starts at 0, and a quest already in its log counts from the first load in 1.5.1.
- **Progress:** GNX writes `(done/value)` after the quest's `quest_text` and updates it with every build; it stops at the target, so a finished quest shows `(4/4)`. The quest log wraps its text in a narrow column: keep `quest_text` short.
- **`completion_hook`:** `"cell_built"` checks the quest at every build, which is all `build_count` needs; `"frame"` works too.
- **`cell_count` is different:** it counts the cells that stand now, built before the quest or not; `build_count` counts builds.

### Other fixes

- **Multi-monster cells on the vanilla scene scripts:** a monster still on its way into the cell no longer gets the scene's pictures before it arrives. Such monsters stood in the cell unseen, never arrived and walked out at the end of the scene, so more monsters left the cell than had been seen in it ([11.4](#114-how-a-scene-runs-with-several-monsters)).
- **DRINK:** a goblin leaving a DRINK cell is no longer sent into BIRTH 1 or BIRTH 2, where it walked on the spot and started a birth without a pregnancy.
- **FLOOR → style for the whole floor:** all passages change or none. The narrower ones change first, so the floor never gets too wide on the way; before, one passage could be left unchanged while the menu said it was done.
- **FLOOR → COPY DOWN:** costs only what was really built. A partial copy says what is missing (slots, cells, passage styles, decorations). A decoration already on the floor below stays where the source has none, and stays when the new one cannot be made.
- **Quest conditions on cells** (`cell_built`, `cell_occupied`, `cell_count`, see `QUESTS_SCHEMA.md`) no longer stop the game. They looked at every slot of the nest, and passages, stairs and floor entrances have no `h_type`: `cell_count` stopped the game every time it was checked, the other two whenever such a slot came before a matching cell. A condition of these types without `h_type` never matches, and the quest loader reports it: `[GNX] ERROR: Mod 'my_mod': quest condition cell_count has no h_type or category, so it never matches`. GNX 1.5.0 can use none of these conditions safely.
- **A quest without `completion`**, or with a `completion` that is not an object, no longer stops the game in every frame from the moment it appears: it never completes, and the quest loader reports it: `[GNX] ERROR: Mod 'my_mod': quest event 'my_mod.my_quest' has no completion condition, so it never completes`.
- **A condition that is not an object** (a text, number or list), or an object without `"type"`, never matches instead of stopping the game. This holds for every condition GNX reads: quests, triggers, raid spawns, cage escape, tower boss and map unlock. The loader reports it, for example `[GNX] ERROR: Mod 'my_mod': a condition is build_count, not an object like {"type": "state_equals", ...}; it never matches`.
- **`map_info.unlock` that is no condition** ([21.2](#212-map_info)), such as `"unlock": "build_count"` or `"unlock": 17`, was taken as "no condition", so the map was open from the start. It is now a mod error and the map stays hidden: `[GNX] ERROR: Mod 'my_mod': map_info.unlock is build_count, not a condition object or a list of them; the map stays hidden`. A list entry that is no object is reported too.
- **`completion_hook` written as an object** (`{"type": "cell_built"}`) is a mod error, and the quest is checked every frame (`"frame"`) instead.
- **Saves:** a broken save no longer stops the game on the load page or in the in-game save window. It shows as an empty slot, the file is kept, and the log says why: `[GNX-SAVES] save_file_2.json cannot be shown on the load page: global_list.val is missing; the slot shows as empty, the file is kept`. A missing `play_time`, or one that is not a number, shows as 0.

---

## 1. How to read this guide

**In short:** how to build a Goblin Nest mod with GNX (Goblin Nest Extender), the layer that loads JSON files into the game. Written for beginners: every key and term is explained where it first appears, and every feature has a small example to copy.

### 1.1 Who this guide is for

- You want to add captive classes, cells, quests, tool buttons, sounds or props to Goblin Nest.
- You can edit text files and draw PNG images. No programming or GameMaker knowledge is needed.
- For a first mod, read sections 1–5, then follow [TUTORIAL.md](TUTORIAL.md), then the section for the feature you need.

### 1.2 Versions covered

- **GNX 1.6** on **Goblin Nest 1.40**. Mods marked for game versions 1.38 and 1.39 are accepted too ([4.2](#42-the-version-check)).
- Features new in 1.5 or later say which GNX added them. Set `min_gnx_version` to the newest you use ([4.2](#42-the-version-check)); `CHANGELOG.md` lists every change.
- **GNX 1.5.1** adds what [New stuff (GNX 1.5.1)](#new-stuff-gnx-151) lists. Each item there says what GNX 1.5.0 does with the same JSON.
- **GNX 1.5.2** adds what [New stuff (GNX 1.5.2)](#new-stuff-gnx-152) lists. Each item there says what GNX 1.5.1 does with the same JSON.
- **GNX 1.5.3** adds what [New stuff (GNX 1.5.3)](#new-stuff-gnx-153) lists.
- **GNX 1.5.4** adds what [New stuff (GNX 1.5.4)](#new-stuff-gnx-154) lists. 1.5.5 only fixes bugs; 1.5.6 adds the items marked "new in 1.5.6".
- **GNX 1.6** adds what [New stuff (GNX 1.6)](#new-stuff-gnx-16) lists.
- The statements in this guide were checked against the GNX source code.

### 1.3 JSON in two minutes

All GNX data files are JSON, a plain-text format for structured data (images are PNG, sounds OGG). A small piece of a class entry:

```json
{
  "name": "Witch",
  "is_special": false,
  "fap_mul": 1.5,
  "icon_hair": -1,
  "raid_spawns": [
    { "stage": 0, "level": 1, "weight": 10 }
  ]
}
```

- `{ ... }` is an **object**: a group of named values. Each entry is a **key** (text in double quotes), a colon `:` and a **value**. Entries are separated by commas.
- `[ ... ]` is a **list** (JSON calls it an *array*): values in a fixed order, separated by commas. `raid_spawns` is a list holding one object.
- A value is **text** (JSON: *string*) in double quotes, like `"Witch"`; a **number**, like `10`, `1.5` or `-1`; **true/false**; or another object or list. Only text takes quotes, and only double quotes.
- **Text and numbers are different.** `"required_class": 11` means class number 11; `"required_class": "11"` looks for a class *named* "11" and fails with a warning. Write ID numbers without quotes.
- **Keys must be spelled exactly**, including upper and lower case. A misspelled key such as `"Is_special"` is treated as missing.
- **No comments, no trailing commas**: no `//`, no `/* */`, no comma after the last item. An invalid file is rejected with an `invalid` error ([Appendix B](#appendix-b-troubleshooting)).
- **Use `/` in file paths**, for example `"strips/spr_h_witch_idle_head.png"`; a single `\` breaks the text.

> **Tip:** an online JSON validator finds missing commas and quotes in seconds.

### 1.4 What `-1` means

In GNX files `-1` almost always means **"none" or "not used"**: `"icon_hair": -1` means no hair layer on the icon, a sprite value of `-1` draws nothing, and `"slot_dirt_init": -1` means the cell never gets dirty. A few keys give `-1` a special meaning; their sections say so. Write it as a number, without quotes.

`0` is not "none": in a sprite field it is game sprite number 0 ([5.4](#54-gnx-references-and-vanilla-sprite-names)).

### 1.5 How this guide is laid out

- A main section starts with **In short**, then a minimal example and its explanation, field tables, more examples, and **When** boxes: a situation (mostly a common mistake) and what GNX does in it.
- **Field tables** have four columns: `Key | What it means | Type | Default`.
  - Type words: `number`, `text`, `true/false`, `list`, `object`, `sprite`, `sprite or -1`. A `sprite` is a `gnx:` reference to your own sprite or the name of a game sprite ([5.4](#54-gnx-references-and-vanilla-sprite-names)).
  - Default: `required` = GNX needs the key; a value = used when the key is left out; `—` = the feature is off without the key.
- **Examples** are valid JSON and belong to one example mod: folder `my_mod`, normal class `Witch` (files `strips/spr_h_witch_...png`), special class `Queen`, standard cell `ALTAR`, big cell `BIG ALTAR`, state key `witch_state`.
- **Log lines** from `gnx_debug.txt` are exact; parts in `<angle brackets>` vary.

### 1.6 Where to look

| I want to… | Read |
|---|---|
| Build my first mod step by step | [TUTORIAL.md](TUTORIAL.md) |
| Look up a word | [2. Glossary](#2-glossary) |
| Set up the folder, understand load order, find the log | [3. Mod folder and loading](#3-mod-folder-and-loading) |
| Write `manifest.json` or save my own variables | [4. manifest.json](#4-manifestjson) |
| Add images | [5. Sprites](#5-sprites) |
| Add a new captive class | [6. Classes](#6-classes-classesjson), [7. Clothing maps](#7-clothing-maps-how-a-class-looks-in-each-cell) |
| Change how monsters look (in a cell, for a class, for all) | [10.8](#108-monster_art-monster-sprites-in-a-cell), [16.7](#167-monster_art-by-class-and-for-all-monsters), [16.8](#168-world-art-how-monsters-stand-walk-and-carry) |
| Add a new cell | [8. Cells](#8-cells-cellsjson), [9. The physical block](#9-the-physical-block-how-a-cell-behaves), [10. Cell sprites](#10-cell-sprites-human_spr-and-monster_art), [11. Multi-monster cells](#11-multi-monster-cells) |
| Change a vanilla cell or class | [12. Patching](#12-patching-vanilla-cells-and-classes) |
| Make my class appear in raids or the shop | [13. Raid spawns and the trade shop](#13-raid-spawns-and-the-trade-shop) |
| Control pregnancy and offspring | [14. Pregnancy and birth](#14-pregnancy-and-birth) |
| Make a boss | [15. Bosses](#15-bosses-cage-escape-and-tower), [16. Special classes](#16-special-classes-and-monster-sprite-overrides) |
| Add buttons, keybinds, sounds or props | [17. Tools](#17-tools-toolsjson), [18. Sounds](#18-sounds-soundsjson), [19. Props](#19-props-propsjson) |
| Make props animate, glow, react to a cell or count | [19.7](#197-animation) to [19.11](#1911-counter) |
| Give a cell its own frame counts and timing, or add intermissions | [22. Scene timing](#22-scene-timing-frame-counts-start-ej-and-loop-strips), [23. Intermissions](#23-intermissions) |
| Make a cell below the floor line | [24. Underground cells](#24-underground-cells) |
| Add items, raid loot or blueprints of my cells to raids | [25. Items and raid loot](#25-items-and-raid-loot-itemsjson) |
| Add a monster type of my own (a wolf) | [28. Custom monster types](#28-custom-monster-types-monstersjson) |
| Let several monsters use a cell each on their own | [11.5 Independent places](#115-independent-places) |
| Make many sprites load faster | [20. Atlas packing](#20-atlas-packing) |
| Write quests and events | [QUESTS_SCHEMA.md](QUESTS_SCHEMA.md) |
| Look up a vanilla ID number | [Appendix A](#appendix-a-vanilla-ids-and-cell-list) |
| Fix an error | [Appendix B](#appendix-b-troubleshooting) |

---

## 2. Glossary

**In short:** plain definitions of the words used in this guide. Each row links to the section with the details.

| Term | Meaning |
|---|---|
| alpha / line | A monster sprite pair: `alpha` is the filled body (tinted or see-through per the game's monster display settings), `line` the outline on top. In `monster_art` the pair is written `fill` and `line`. [Appendix C](#appendix-c-old-monster-keys), [10.9](#109-monster_art-reference) |
| atlas | One large PNG with many sprites plus `uv.json` with their positions; optional, loads faster. [§20](#20-atlas-packing) |
| base_body | `human_spr` key naming the set of vanilla body poses used for the captive: `standard`, `big` or `tent`. [§10](#10-cell-sprites-human_spr-and-monster_art) |
| by_class | In a fixed-mode `human_spr`: sprites per class, so classes can look different in the same cell. [§10](#10-cell-sprites-human_spr-and-monster_art) |
| captive | See *unit*. |
| category | cells.json key: the cell's build-menu tab and, with it, the cell size. [§8](#8-cells-cellsjson) |
| cell | A nest room where a captive is placed and monsters visit her. Its type ID is `h_type`. [§8](#8-cells-cellsjson) |
| class | A type of captive, such as Peasant, Cleric or your Witch. [§6](#6-classes-classesjson) |
| class_id | A class's ID number: vanilla classes are 0–13, mod classes get a hash ID. [§6](#6-classes-classesjson), [Appendix A](#appendix-a-vanilla-ids-and-cell-list) |
| clothed variant (`_c`) | An overlay (usually clothes) over a body part, with the same frame layout: keys ending in `_c`, `spr_c_array` lists. [§7](#7-clothing-maps-how-a-class-looks-in-each-cell) |
| condition | A test such as "state key `witch_state` equals 2", checked by quests, conditional raid spawns, cage escape, tower bosses, tool guards, map unlocks and raid stage unlocks. [QUESTS_SCHEMA.md](QUESTS_SCHEMA.md), [§13](#13-raid-spawns-and-the-trade-shop), [21.2](#212-map_info), [27.1](#271-stages) |
| encounter pool | The weighted list of classes a raid encounter picks from, one per stage and encounter level. [§13](#13-raid-spawns-and-the-trade-shop) |
| event | (1) Cell event: something a cell tells the props next to it: a monster leaves, a scene starts, a phase changes, a birth, a milk item. [19.10](#1910-reactions-to-a-cell-react) (2) Quest event: an entry of `events` in quests.json, a notification or a quest. [QUESTS_SCHEMA.md](QUESTS_SCHEMA.md) |
| fixed mode | `"mode": "fixed"` in `human_spr`: the cell draws its own human sprites instead of the captive's clothing. [§10](#10-cell-sprites-human_spr-and-monster_art) |
| frame | One picture of an animation. [§5](#5-sprites) |
| gnx: reference | Text such as `"gnx:idle_head"`: the entry `idle_head` from the `sprites` dict of the same class or cell. [5.4](#54-gnx-references-and-vanilla-sprite-names) |
| h_type | A cell type's ID: vanilla 1–42 (0, 16, 26, 35 are not cells), mod cells a hash ID 100–9999. [§8](#8-cells-cellsjson), [Appendix A](#appendix-a-vanilla-ids-and-cell-list) |
| hash ID | An ID GNX calculates from `"<folder>.<name>"`: same text, same number; a rename changes it. [3.4](#34-duplicate-ids) |
| human_spr | Cell key that decides which captive sprites the cell draws. [§10](#10-cell-sprites-human_spr-and-monster_art) |
| intermission | A short extra phase between two main phases of a scene: `idle_start`, `start_loop`, `loop_ej` or `ej_birth`. [§23](#23-intermissions) |
| is_special | Class flag for boss-type classes: one skin tone, a different clothing format and some extra rules. [§16](#16-special-classes-and-monster-sprite-overrides) |
| layer | One entry of `physical.layers`: a sprite and a layer type, drawn in list order. [§9](#9-the-physical-block-how-a-cell-behaves) |
| leg variant | The captive's leg pose: `leg_1` or `leg_2` (random for most classes) or `leg_0` (the kneeling body of Shaman and Warrior). `leg_any` in a clothing map is the fallback for a missing leg key. [§7](#7-clothing-maps-how-a-class-looks-in-each-cell) |
| manifest | `manifest.json`, the file that turns a folder into a mod. [§4](#4-manifestjson) |
| mod error | A `[GNX] ERROR:` line in the log, also listed in the `Mod loading problem(s)` box. One that names a cell, prop, class or sprite says which value GNX replaced; the rest still loads. [Appendix B](#appendix-b-troubleshooting) |
| mod folder | A folder directly inside `GNX_mods/`. Its name is the mod's identity. [§3](#3-mod-folder-and-loading) |
| monster_art | Key (1.5.2) that gives monsters their sprites: in a cell, in a class or in the manifest. [10.8](#108-monster_art-monster-sprites-in-a-cell), [16.7](#167-monster_art-by-class-and-for-all-monsters) |
| mon_spr | Old cell key holding the monster sprites for that cell. [Appendix C](#appendix-c-old-monster-keys) |
| mon_type | Monster species number: 0 goblin, 1 hobgoblin, 2 tentacle, 3 ogre. [Appendix A](#appendix-a-vanilla-ids-and-cell-list) |
| origin (xorig / yorig) | A sprite's pivot point in pixels from its top-left corner, placed on the drawing position. [5.3](#53-the-origin) |
| override | `"override": true` on a class entry: merges your fields into an existing class, or registers a class at a fixed `class_id`. [§6](#6-classes-classesjson), [§12](#12-patching-vanilla-cells-and-classes) |
| passage | The narrow slot between two cells, where props stand: at most one prop in each of its top, middle and bottom groups. [§19](#19-props-propsjson) |
| patch (vanilla patch) | A cells.json entry with an existing `h_type`: it changes that cell instead of creating one. [§12](#12-patching-vanilla-cells-and-classes) |
| phase | A cell animation stage: 0 start, 1 idle, 2 loop, 3 ejaculation, 4 birth (tentacle and underground cells), 6–9 the intermissions ([§23](#23-intermissions)). Outside underground cells phase 3 reuses the loop sprites. [§10](#10-cell-sprites-human_spr-and-monster_art) |
| placement | A numbered monster position in a cell that holds more than one monster; with independent places each runs its own scene ([11.5](#115-independent-places)). [§11](#11-multi-monster-cells) |
| required_class | Cell key listing the classes allowed into the cell. [§9](#9-the-physical-block-how-a-cell-behaves) |
| save state | Your mod's saved variables (`save_state.fields` in the manifest); each name, such as `witch_state`, is a **state key**. [4.3](#43-save_state) |
| skin | Skin tone 0–2 of a normal-class captive; body strips hold 3 skin versions of each pose. Special classes have one. [5.5](#55-how-frames-are-arranged-in-a-strip) |
| slot | (1) The game's internal word for a cell. (2) A numbered position in the `spr_array` / `spr_c_array` lists. [§7](#7-clothing-maps-how-a-class-looks-in-each-cell), [§8](#8-cells-cellsjson) |
| slot type | Cell size: small, big, tentacle or XL; an underground cell uses a big slot. It comes from `category`; the `slot_type` number in cells.json only affects the default `base_body` ([10.1](#101-human_spr-the-three-modes)). [§8](#8-cells-cellsjson) |
| sprite | An image or animation, made of one or more frames. [§5](#5-sprites) |
| sprite key | The name of an entry in a `sprites` dict, for example `idle_head`, used as `"gnx:idle_head"`. [5.1](#51-the-sprites-dict) |
| stage | A raid area: 0 Village, 1 Mountain, 2 Forest, 3 Castle, 4 Tower. [Appendix A](#appendix-a-vanilla-ids-and-cell-list), [§13](#13-raid-spawns-and-the-trade-shop) |
| state key | See *save state*. |
| strip | One PNG holding all frames of a sprite side by side, left to right. [§5](#5-sprites) |
| troop type | The class of a monster inside its species: 0 Warrior, 1 Ranger, 2 Mage, 3 Shaman. Each has its own count and level on the raid screen. Also called monster class, `class` in tool actions and `kind` in `map_start` troops. Not a captive class. [14.2](#142-birth_class-which-troop-the-child-joins), [§17](#17-tools-toolsjson) |
| string reference | Text `"<folder>.<name>"` pointing at a class or cell, for example `"my_mod.Witch"`. It is case-sensitive. [§6](#6-classes-classesjson), [3.3](#33-load-order) |
| underground cell | A big cell (category `ug_breed`) whose pit reaches below the floor line; GNX brings its scene, walls, floor and tentacle. [§24](#24-underground-cells) |
| unit / captive | A captured human. The game code calls captives "units". [§6](#6-classes-classesjson) |
| vanilla | The original game without mods. |

---

## 3. Mod folder and loading

**In short:** a mod is one folder inside `GNX_mods/` that contains a `manifest.json`. GNX finds these folders when the game starts, loads them in alphabetical order, and writes everything it does into the log file `gnx_debug.txt`.

### 3.1 Folder layout

```
<game folder>/                  the folder that holds the game's .exe
  GNX_mods/
    my_mod/                     your mod folder; its name is the mod's identity
      manifest.json             required: makes this folder a mod (section 4)
      classes.json              optional: new captive classes (section 6)
      cells.json                optional: new cells (section 8)
      quests.json               optional: events and quests (QUESTS_SCHEMA.md)
      tools.json                optional: tool buttons and keybinds (section 17)
      sounds.json               optional: voices and sound effects (section 18)
      props.json                optional: decoration props (section 19)
      items.json                optional: items and raid loot (section 25)
      raids.json                optional: raid stages (section 27)
      strips/                   your sprite strips (name is a convention)
        spr_h_witch_idle_head.png
      sprites/                  per-frame PNG folders for "folder" sprites (name is a convention)
        witch_icon/
      sounds/                   .ogg files for sounds.json (fixed name)
      portraits/                quest portraits (fixed name)
      lang/                     translations, lang/<code>.json (section 4.6, fixed name)
      atlas/                    optional packed atlas with uv.json (section 20)
```

- `GNX_mods/` sits next to the game's executable; the log line `[GNX] mods_root=<path>` shows the exact path.
- Data files load **only when `manifest.json` names them** ([4.4](#44-data-file-keys)), so their names are free. So are `strips/` and `sprites/`: sprite paths are relative to the mod folder ([5.2](#52-where-gnx-takes-the-image-from)).
- `sounds/`, `portraits/` and `lang/` are **fixed names**.
- `atlas/` is used only when it contains a `uv.json` file ([§20](#20-atlas-packing)).

### 3.2 How GNX finds mods

- At game start GNX checks every folder **directly** inside `GNX_mods/`. A folder with a `manifest.json` is a mod; there is no index file to edit.
- A folder without a `manifest.json` is skipped with `[GNX-WARN] folder '<name>' has no manifest.json, skipped`
- If `GNX_mods/` itself is missing, GNX writes `[GNX] mods/ folder not found, no mods loaded`.
- To switch a mod off, use the MODS menu ([4.5](#45-requires-and-the-mods-menu)) or move its folder out of `GNX_mods/`.

> **When** the manifest sits one folder too deep (`GNX_mods/my_mod/my_mod/manifest.json`), the mod is not found; only `GNX_mods/my_mod/manifest.json` counts. This often happens after unzipping a download into a folder of the same name.

### 3.3 Load order

GNX loads mods **in alphabetical order of their folder names**, comparing character codes: digits before capital letters, capital letters before small ones. Example order: `01_base`, `Zeta`, `alpha`, `my_mod`.

Loading runs in **three phases**, alphabetical inside each:

1. the translations in `lang/` ([4.6](#46-translations-lang)), save state from the manifest ([4.3](#43-save_state)), the atlas and the `classes` file of **every** mod;
2. the `cells` and `items` files of every mod;
3. the `quests`, `raids`, `tools`, `sounds`, `guide` and `props` files of every mod, then the manifest's `sprite_replace` and `monster_art`.

Mods switched off in the MODS menu, or whose `requires` are missing, are not loaded at all ([4.5](#45-requires-and-the-mods-menu)). Mods with their own map load their content only on that map ([§21](#21-multi-map-travel)).

**String references** (`"<folder>.<name>"`) work across mods whatever the folder names:

- `required_class` and fixed-mode `by_class`: looked up after all classes have loaded;
- `class_map` `classes` and text entries in `birth_classes`: after all mods have loaded;
- cell names in class conditions (such as `cell_built` in `raid_spawns`): after phase 2.

Only changing another mod's class (`override`) or cell (a patch) needs your mod to load **after** that mod.

Example: `my_mod/cells.json` has `"required_class": ["my_mod.Witch", "zz_extra.Nun"]`. Both refs are found, although `zz_extra` sorts after `my_mod`. If a ref is misspelled, or its mod is missing or switched off, GNX writes:

```
[GNX-WARN] cell h=8040 required_class ref 'zz_extra.Nun' not found. Check: folder name + class name must match exactly (case-sensitive).
```

(8040 is the hash ID of `my_mod.ALTAR`.) Use `requires` ([4.5](#45-requires-and-the-mods-menu)) so your mod does not load without the mod it needs.

### 3.4 Duplicate IDs

**Classes.** A new class gets a hash ID (14–9999) from `"<folder>.<name>"`. If that number is taken, GNX uses the next free one, so two mods never overwrite each other's classes by accident.

- An existing class is changed **only** by an entry with `"override": true` and an existing `class_id`. Your fields are then merged into it, and the log says `[GNX] class_id <N> override (merge)`.
- A `class_id` without `"override": true` is ignored ([§6](#6-classes-classesjson), [§12](#12-patching-vanilla-cells-and-classes)).

**Cells.** A new cell without `h_type` gets a hash ID (100–9999), also moving to the next free number if needed.

- An explicit `h_type` that **already exists** does not create a new cell. The entry becomes a **patch** that changes some fields of that cell ([§12](#12-patching-vanilla-cells-and-classes)). The log says `[GNX] patched h=<N> by mod=<folder>`, plus a warning for vanilla IDs 1–42.

**Keeping IDs stable.** A hash ID stays the same at every game start unless the folder or `name` is renamed or an earlier-loading mod takes the number first.

> **When** the mod folder, a class `name` or a cell `name` is renamed after release, the IDs change and saved games lose that content. On loading, a captive of an unknown class becomes a new peasant, and a cell of an unknown type is rebuilt as an empty WALL 1, G.BANG 1 or T.WALL 1, depending on its size; the log shows `[GNX-SANITIZE]` lines. The mod's saved state is stored under the folder name too ([4.3](#43-save_state)).

### 3.5 The log file: gnx_debug.txt

GNX writes every loading step, warning and error into `gnx_debug.txt`.

- **Where:** in the game's save folder, not the game folder. On Windows usually `%LOCALAPPDATA%\goblin_nest\gnx_debug.txt`; otherwise search your computer for the file name.
- **When:** the file is rewritten every time GNX loads mods: at game start and when you quit to the main menu. Copy it before restarting if you want to keep it.
- **Errors also pop up.** If any mod has an `ERROR` line, a message box appears at the end of loading. It starts with `Mod loading problem(s):` and ends with `Details in gnx_debug.txt.` and the GNX and game versions, such as `GNX 1.6, game 1.40` (since 1.6.1), so a screenshot of it shows which builds it came from.

A healthy start for the example mod (shortened with `...`):

```
[GNX] loader start
[GNX] mods_root=<game folder>\GNX_mods/
[GNX] loading: My Mod v1.0.0
[GNX] mod_state init: my_mod v1 keys=2
...
[GNX] class 4305 registered: Witch
...
[GNX] cell OK: h=8040 name=ALTAR cat=breed
[GNX] registered 1 cell(s)
...
[GNX] loader done
...
[GNX-TEST] N/N passed
```

What to look for, in this order:

1. `[GNX] loading: <name> v<version>`: manifest found, version check passed. If missing, look for `[GNX-WARN] folder ...` or `[GNX] ERROR: Mod '<folder>': ...`.
2. `[GNX] mod_state init: <folder> v<N> keys=<N>`: your save state was set up. `keys` counts your fields plus the built-in `_version`.
3. `[GNX] class <N> registered: <name>` and `[GNX] cell OK: h=<N> name=<name> cat=<category>`: the ID each entry got, needed for numeric IDs elsewhere.
4. Any line with `ERROR`, `WARN` or `FAIL`; [Appendix B](#appendix-b-troubleshooting) explains them.

### 3.6 Starting straight into a save

New in 1.5.1. While testing a mod you restart the game often. Launch it with `-gnx-load <slot>` to skip the logo, the credits and the main menu and load that save slot at once: `1` to `6`, or `a` for the autosave. In Steam: right-click Goblin Nest > Properties > Launch options, type `-gnx-load 1`, and clear it again when you are done; or from a shortcut or a terminal: `GoblinNest.exe -gnx-load 1`.

To apply changes to your mod's files without restarting at all, use GNX DEBUG > RELOAD MODS ([17.3](#173-built-in-menus-spawn-and-gnx-debug)).

The log says `[GNX] -gnx-load 1: loading save_file_1.json`. An empty or unknown slot starts the game normally (`no save in that slot`). Mods load as usual. A save that needs mods which are not loaded (off in the MODS menu, or missing) is not loaded this way: the game starts normally, the log names the missing mods, and the main menu warns when you open that save.

---

## 4. manifest.json

**In short:** `manifest.json` makes a folder a mod. It names the mod, lists the game versions it supports and the data files to load, and declares the mod's own saved variables. Every mod needs one.

```json
{
  "name": "My Mod",
  "version": "1.0.0",
  "compatible_game_versions": ["1.40"],
  "classes": "classes.json",
  "cells": "cells.json",
  "save_state": {
    "version": 1,
    "fields": { "witch_state": 0 }
  }
}
```

What this example does:

- `name` and `version` appear in the MODS menu ([4.5](#45-requires-and-the-mods-menu)) and in the log line `[GNX] loading: My Mod v1.0.0`.
- `compatible_game_versions`: the game versions the mod is made for (`"1.40"` is current).
- `classes` and `cells` make GNX load those two files; unlisted files are not loaded.
- `save_state` declares a saved variable `witch_state`, starting at `0` in every new game.
- The mod's identity is the **folder name** (`my_mod`): references such as `"my_mod.Witch"`, the saved state and the hash IDs use it, not anything in this file.

### 4.1 Fields

| Key | What it means | Type | Default |
|---|---|---|---|
| `name` | Display name in the MODS menu and the log. | text | required |
| `version` | Your mod version, for example `"1.0.0"`, shown in the MODS menu and the log. | text | required |
| `author` | Your name. The MODS menu shows `<name> by <author>` when the player points at the mod. | text | — |
| `description` | One short line about the mod, shown under it in the MODS menu when the player points at the mod. A mod that is off or could not load shows the reason there instead. | text | — |
| `compatible_game_versions` | Must contain `"1.38"`, `"1.39"` or `"1.40"` ([4.2](#42-the-version-check)). | list | required |
| `classes`, `cells`, `quests`, `tools`, `sounds`, `props`, `items`, `raids`, `guide` | Paths of the data files, relative to the mod folder ([4.4](#44-data-file-keys)); see [§6](#6-classes-classesjson), [§8](#8-cells-cellsjson), [QUESTS_SCHEMA.md](QUESTS_SCHEMA.md), [§17](#17-tools-toolsjson), [§18](#18-sounds-soundsjson), [§19](#19-props-propsjson), [§25](#25-items-and-raid-loot-itemsjson), [§27](#27-raid-stages-raidsjson), [§30](#30-guide-pages-guidejson). | text | — |
| `save_state` | Saved variables ([4.3](#43-save_state)). | object | — |
| `mod_id` | A second name other mods can use in `requires`. Since 1.5.2 references accept it in place of the folder name. `build_mod.py` deploys to `GNX_mods/<mod_id>/`, or to the source folder's name when `mod_id` is missing. That folder name makes your class and cell IDs, so never change it once players have saves. | text | the folder name |
| `requires` | Mods this one needs, by folder name or `mod_id` ([4.5](#45-requires-and-the-mods-menu)). | list | — |
| `sprite_replace` | Your art in place of game sprites, by name: a file name or the object itself ([5.9](#59-replacing-game-sprites-sprite_replace)). | text or object | — |
| `monster_art` | Your monster sprites for every class, and how monsters stand and walk: a file name or the object itself ([16.7](#167-monster_art-by-class-and-for-all-monsters)). New in 1.5.2. | text or object | — |
| `min_gnx_version` | The oldest GNX your mod works with, for example `"1.5.2"` when it uses keys new in 1.5.2. Works from GNX 1.5.1 on ([4.2](#42-the-version-check)). | text | — |
| `map`, `map_info`, `map_start` | Which map(s) the mod belongs to, and your own map for multi-map travel ([§21](#21-multi-map-travel)). `map_info` was called `map_button` before 1.4.9; the old name is still read. | — | — |
| `disabled_cells` | Cells left out of the build menu on the maps the mod loads on, or on one map with `{ "<map>": [cells] }` ([21.5](#215-disabled_cells-cells-left-out-of-the-build-menu-on-a-map)). New in 1.6.1. | list | — |

### 4.2 The version check

GNX does not compare your list with the running game version. It checks that `compatible_game_versions` contains **at least one version GNX accepts: `"1.38"`, `"1.39"` or `"1.40"`**, so a mod marked `["1.39"]` still loads on game 1.40.

With no match, or without the key, the mod is **not loaded at all**. GNX writes this line and also shows it in the error box at the end of loading:

```
[GNX] ERROR: Mod 'my_mod': incompatible with game version 1.40 (compatible: <your list>)
```

> **When** the versions are written as numbers instead of quoted text, they never match: write `["1.40"]`. `"1.33"` from old tutorials is rejected too.

**The GNX version.** A key added in a newer GNX does nothing in an older one: an older GNX skips keys it does not know, so a mod using them loads but part of it is silently missing. Set `min_gnx_version` to the GNX version that added the newest key you use (the guide says "new in 1.5" next to such keys):

```json
{ "name": "My Mod", "version": "1.0.0", "compatible_game_versions": ["1.40"], "min_gnx_version": "1.5.2" }
```

On an older GNX the mod is then **not loaded**; the MODS menu shows it as `not loaded: needs GNX 1.5.2 (this is 1.5.1)`, the error box at the end of loading asks the player to update GNX, and mods that `require` it are skipped too. Versions compare part by part as numbers (`1.10` is newer than `1.9`, `1.5` and `1.5.0` are the same); a leading `v` and anything after the numbers (`-beta`) are ignored.

> **When** the player's GNX is 1.5.0 or older, it does not know `min_gnx_version` yet (the key works from GNX 1.5.1 on) and loads the mod anyway. For `monster_art` (new in 1.5.2) that means the art is missing: a mod cell that has only `monster_art` shows vanilla monsters there. Write `"min_gnx_version": "1.5.2"` for any mod that uses it.

### 4.3 save_state

**In short:** `save_state` lets your mod remember things, such as "has the witch quest started?", in the player's save file.

```json
{
  "save_state": {
    "version": 2,
    "fields": { "witch_state": 0, "altar_uses": 0 }
  }
}
```

- `fields` declares two **state keys** (saved variables) with their **defaults** for a new game.
- `version` is a number you raise when the field list changes, saved as `_version`; it is unrelated to the mod's top-level `version`.

| Key | What it means | Type | Default |
|---|---|---|---|
| `version` | Version of your field list, stored as `_version`. GNX never converts your fields when it changes. | number | 1 (0 without `save_state`) |
| `fields` | State keys and their start values. Use numbers: `state_gte` and `state_lte` compare sizes. | object | — |

How GNX handles the saved state:

- **New game, or a save that has never seen your mod:** every field gets its default.
- **A save that already has your state:** saved values stay, new fields get their defaults, and removed fields stay in the save. Field values are never migrated. `_version` is raised to your `version` when GNX sets up an existing state at mod load, but a state restored from a save keeps its saved number, so do not rely on `_version` to detect a migration.
- The state is stored under the **folder name**; after a rename, old saves get a fresh state.
- The log line `[GNX] mod_state init: my_mod v2 keys=3` confirms the setup; `keys` counts your fields plus `_version`.

State keys are read and written by quests (the `set_state` side effect and the `state_equals` / `state_gte` / `state_lte` conditions, [QUESTS_SCHEMA.md](QUESTS_SCHEMA.md)), tools (the `set_state` action and toggle buttons, [§17](#17-tools-toolsjson)), conditional raid spawns ([§13](#13-raid-spawns-and-the-trade-shop)), and cage escape counters and tower boss conditions ([§15](#15-bosses-cage-escape-and-tower)).

> **When** a field is named `_version`, it clashes with the name GNX reserves for itself. Pick another name.

### 4.4 Data file keys

Each data file key (`classes`, `cells`, `quests`, `tools`, `sounds`, `props`, `items`, `raids`, `monsters`, `guide`) holds a path relative to your mod folder. The file is loaded only when its key is present.

```json
{
  "name": "My Mod",
  "version": "1.2.0",
  "compatible_game_versions": ["1.40"],
  "classes": "classes.json",
  "cells": "cells.json",
  "quests": "quests.json",
  "tools": "tools.json",
  "sounds": "sounds.json",
  "props": "props.json",
  "items": "items.json",
  "raids": "raids.json",
  "monsters": "monsters.json"
}
```

This loads all nine files, in the phases of [3.3](#33-load-order). `monsters` (new in 1.5.3, [28](#28-custom-monster-types-monstersjson)) loads first, before the classes, so that classes and cells can name the types. Paths can point into subfolders, for example `"cells": "data/cells.json"`.

`cells` can also be a list of files, loaded in that order (new in 1.5.4), so a big cell mod can keep each cell or group of cells in its own file: `"cells": ["cells/breeding.json", "cells/utility.json"]`. Each file holds a list of cells as usual. An `extend` entry in one file can name a cell from another file. `build_mod.py` checks and deploys every file of the list.

`sprite_replace` ([5.9](#59-replacing-game-sprites-sprite_replace)) and `monster_art` ([16.7](#167-monster_art-by-class-and-for-all-monsters)) are manifest keys that hold either a path like these or the object itself:

```json
{ "sprite_replace": "sprite_replace.json", "monster_art": "monster_art.json" }
```

A listed file that is missing or broken is skipped with an error, shown in the message box too:

```
[GNX] ERROR: Mod 'my_mod': cells file 'cells.json' not found
[GNX] ERROR: Mod 'my_mod': cells.json invalid (<message from the JSON reader>)
```

> **When** a data file such as `cells.json` is in the mod folder but not listed in the manifest, GNX **does not load it** and only writes: `[GNX-WARN] mod 'my_mod': cells.json exists but is not declared in manifest.json`

### 4.5 requires and the MODS menu

**In short:** players can switch mods on and off in the game, and your mod can say which other mods it needs.

```json
{
  "name": "Aura Mira",
  "version": "1.0.0",
  "compatible_game_versions": ["1.40"],
  "mod_id": "Aura_Mira",
  "requires": ["Aura"],
  "classes": "classes.json",
  "cells": "cells.json"
}
```

- `requires` lists needed mods by folder name or `mod_id`, here the folder `Aura`.
- If `Aura` is switched off, `Aura Mira` is skipped too; if `Aura` is not installed, it is skipped and reported in the `Mod loading problem(s)` box.
- `requires` does not change the load order ([3.3](#33-load-order)): a mod that patches another mod's cell still needs a folder name that sorts later.

**The MODS menu.** A button in the main menu where the player switches mods on and off.

- The choice is stored in `gnx_mods_off.json` in the save folder and applies to every save. The mod files stay in `GNX_mods/`.
- Every save remembers its mods and what it uses from each (cells, characters, a map). The menu warns before switching off a used mod, and the load page before loading a save whose mods are off or missing.
- **MATCH** (next release): the load page also asks before loading a save made with fewer mods than are on now (a vanilla save while mods are on). Its MATCH button turns on exactly the mods the save was made with, turns the others off, reloads the mods and loads the save. Saves made before GNX recorded mods have no MATCH. **ALL ON** / **ALL OFF** on the mod page switch every installed mod at once (APPLY still confirms).
- Loading such a save turns the missing mod's cells into basic vanilla cells and its characters into peasants. Saving then removes that content from the save for good. Back up the save before loading it with mods missing; if you loaded it anyway, do not save over it, but switch the mods back on and load the original save again.

> **When** a mod seems to have vanished, check the MODS menu first: it may simply be switched off.

### 4.6 Translations: lang/

Write your mod in English, then add a `lang` folder with one file per language you translate to. Each file maps your English texts, exactly as written in your other files, to their translation:

```
my_mod/
  lang/
    fr.json
    ja.json
```

```json
{
  "ALTAR": "AUTEL",
  "The altar hums.": "L'autel bourdonne.",
  "My Mod": "Mon mod"
}
```

| File | Language | File | Language |
|---|---|---|---|
| `en.json` | English | `es.json` | Spanish |
| `ja.json` | Japanese | `pt.json` | Portuguese |
| `zh.json` | Simplified Chinese | `fr.json` | French |
| `zh-Hant.json` | Traditional Chinese | `ru.json` | Russian |
| `ko.json` | Korean | `de.json` | German |

When the player plays in a language you translate, these texts show translated, and switching the language in the settings switches them at once:

- cell names on build buttons and in slot windows, prop names, prop menu group names;
- class names over a captive's head and in the trade window;
- quest log texts, dialog lines and speaker names, popups (quests, tools, raids);
- tool menu titles and button labels;
- map names (travel selector, travel screen);
- your mod's name and description in the MODS menu.

- A text with no translation in the player's language shows as written, so a partial file is fine.
- Names stay names: `"folder.NAME"` references, `requires`, guards and quest conditions keep using the English name. Only what is shown changes.
- The key must match the shown text exactly, capitals and punctuation included. A text built from parts (`"ALTAR unlocked!"`) is matched as a whole.
- Two mods translating the same English text: the one loaded later wins.
- `en.json` is read too, for example to show `"ALTAR"` as `"Stone Altar"` without renaming the cell.
- Chinese, Japanese and Korean use the game's own font for those languages.

> **When** a file is not valid JSON, or a translation is not text, that file or entry is skipped and the log says `[GNX] ERROR: Mod 'my_mod': lang/de.json: the translation of "ALTAR" must be text`; the other entries still work. The log also counts the translations each file added: `[GNX] my_mod: 3 fr translation(s)`.

---

## 5. Sprites

**In short:** a sprite is an image or animation. Each class or cell entry declares its sprites in a `sprites` dict (where the PNG is, how to cut it into frames); other keys use them through `gnx:` references.

```json
{
  "name": "Witch",
  "sprites": {
    "idle_head": { "strip": "strips/spr_h_witch_idle_head.png", "frames": 90, "xorig": 0, "yorig": 90 },
    "icon_head": { "strip": "strips/spr_h_witch_icon_head.png", "frames": 3, "xorig": 10, "yorig": 13 }
  },
  "icon": "gnx:icon_head"
}
```

This is part of the Witch entry in `classes.json`:

- `idle_head` and `icon_head` are **sprite keys** of your choice.
- `idle_head` cuts the **strip** (one PNG with all frames side by side) into 90 equal frames; `xorig` / `yorig` set its **origin**, the pivot point ([5.3](#53-the-origin)).
- `icon_head` has 3 frames, one per skin tone. `"icon": "gnx:icon_head"` makes it the class icon; `gnx:` means "from this entry's own `sprites` dict".
- The head strip would be used from the clothing map ([§7](#7-clothing-maps-how-a-class-looks-in-each-cell)), for example `"head": "gnx:idle_head"`.

### 5.1 The sprites dict

- Every class entry and every cell entry can have its own `sprites` dict.
- A `gnx:` reference sees only the dict of **the same entry**: a cell cannot reach a class's sprites, and the other way round.
- Key names are your choice (`idle_head`, `loop_breast` are only conventions). Exceptions: GNX picks up `carry_head` and `carry_hair` in a class ([§6](#6-classes-classesjson)) and `wall` in a cell ([§8](#8-cells-cellsjson)) by themselves.
- An entry nothing refers to is never used. One key can be used in many places; GNX loads each file only once.

### 5.2 Where GNX takes the image from

There is **no `mode` key**. GNX uses the first of these keys that the entry has:

| Order | Key you write | What GNX loads |
|---|---|---|
| 1 | `strip` | One PNG, cut into `frames` pieces of equal width, from left to right. |
| 2 | `frames` as a list of paths | Each listed PNG is one frame, in list order. |
| 3 | `path` | One PNG = one frame. |
| 4 | `folder` | All PNGs in a folder, sorted by the number at the end of the file name. |
| 5 | `from_game` | One frame copied from a vanilla game sprite. |
| 6 | plain text instead of an object | One PNG = one frame, origin 0, 0. |

If the mod has an atlas, GNX checks it before all of these ([§20](#20-atlas-packing)).

| Key | What it means | Type | Default |
|---|---|---|---|
| `strip` | Path of a PNG strip, relative to the mod folder. | text | — |
| `frames` | With `strip`: the number of frames. Without `strip`: a list of PNG paths, one per frame. | number or list | 1 |
| `path` | Path of a single-frame PNG. | text | — |
| `folder` | Folder of per-frame PNGs. If it does not exist, GNX tries `strips/<folder>`. | text | — |
| `from_game` | Name of a vanilla sprite; GNX copies **one** frame of it. | text | — |
| `index` | Which frame `from_game` copies (0 = first). | number | 0 |
| `xorig`, `yorig` | Origin: pixels from the left and top edge of a frame, or a name: `"left"`, `"center"`, `"right"` / `"top"`, `"middle"`, `"bottom"` ([5.3](#53-the-origin), new in 1.5). | number or text | 0 |
| `origin_from` | Vanilla sprite whose origin is copied, instead of `xorig` / `yorig`. | text | — |
| `loop` | Captive strips in cells: the strip loops its own frames inside a longer phase ([22.6](#226-looping-captive-strips), new in 1.5). | true/false or number | — |
| `skins` | `3`: the strip holds a block per skin tone. Read only for the milk and newborn strips of underground cells ([24.5](#245-milking-milk_spr), [24.6](#246-birth-and-the-newborn-infant_spr), new in GNX 1.5.2). | number (3 or 1) | 1 |
| `canvas_w`, `canvas_h` | **Ignored.** A strip's frame width is always the PNG width divided by `frames`. | number | — |

**Strip** (the normal case, as in the example above). The PNG must be exactly `frames` × one frame wide.

**Folder.** Handy while drawing: each frame is its own file and nothing needs packing.

```json
{
  "icon_head": { "folder": "sprites/witch_icon", "xorig": 10, "yorig": 13 }
}
```

- GNX loads every `.png` in `<mod>/sprites/witch_icon/`, or in `<mod>/strips/sprites/witch_icon/` if the first folder does not exist.
- Files are sorted by their end number (`icon_10.png` after `icon_9.png`); if any file has one, files without are skipped.
- Give every file the size of the first. GNX copies each later file onto a frame of the first file's size, without a warning: a bigger file is cut at the right and bottom, a smaller one gets empty pixels there. A file that fails to load is skipped, and the frames after it move up one. The same holds for a `frames` list. `frames` is not needed.

**List of files.** Like a folder, but you choose the files and their order:

```json
{
  "icon_head": {
    "frames": ["sprites/witch_icon_0.png", "sprites/witch_icon_1.png", "sprites/witch_icon_2.png"],
    "xorig": 10,
    "yorig": 13
  }
}
```

**Single image.** `path` gives one frame with your origin; plain text gives one frame with origin 0, 0:

```json
{
  "altar_sign": { "path": "strips/spr_altar_sign.png", "xorig": 0, "yorig": 0 },
  "altar_back": "strips/spr_altar_back.png"
}
```

**One frame of a vanilla sprite.** `from_game` keeps the vanilla sprite's origin (`xorig` / `yorig` are ignored):

```json
{
  "peasant_head_still": { "from_game": "spr_h_peasant_idle_head", "index": 0 }
}
```

A **whole** vanilla sprite with all its frames needs no `sprites` entry: write its name where it is used, for example `"head": "spr_h_peasant_idle_head"` ([5.4](#54-gnx-references-and-vanilla-sprite-names)).

> **When** a sprite entry uses `"mode"`, GNX ignores the key. An entry with `"mode": "folder"` and `strip` is loaded as a strip, fails and draws nothing. Write `{ "folder": "..." }` or `{ "from_game": "...", "index": 0 }` instead.

> **When** an entry has both `strip` and `folder`, only `strip` is used.

> **When** two entries use the same PNG with the same `frames` and origin, GNX loads the file once and both share it. With a different `frames` or a different origin, each entry gets its own sprite. The origin counts as the numbers GNX ends up with, so an `origin_from` and an `xorig`/`yorig` that give the same point share one sprite.

### 5.3 The origin

The **origin** is the point GNX places on the drawing position, in pixels from a frame's top-left corner. All captive body parts are drawn at the cell's position, so each needs the origin of the vanilla sprite it replaces, or the parts shift.

- Existing class mods use `"xorig": 0, "yorig": 90` for standard-cell body strips.
- The safest way is `origin_from`, which copies the origin of a vanilla sprite:

```json
{
  "idle_head": { "strip": "strips/spr_h_witch_idle_head.png", "frames": 90, "origin_from": "spr_h_peasant_idle_head" }
}
```

- If the name in `origin_from` is not a game sprite (here a typo), GNX uses `xorig` / `yorig` and writes:
  `[GNX-WARN] idle_head: origin_from 'spr_h_peasant_idle_haed' is not a game sprite - using xorig/yorig`
- The class icon uses origin 10, 13 ([5.7](#57-hand-icon-and-carry-sprites)).

**Origin by name** (new in 1.5). `xorig` and `yorig` can name a point instead of a number, so the image size need not be typed:

```json
{
  "witch_banner": { "strip": "strips/prop_witch_banner.png", "frames": 1, "xorig": "center", "yorig": "bottom" }
}
```

- `"left"` and `"top"` are 0; `"center"` and `"middle"` are half the frame's width or height, rounded down; `"right"` and `"bottom"` are its full width or height. With `"yorig": "bottom"` the sprite stands on its drawing position.
- Names work in every `sprites` dict (classes, cells, props). GNX loads the image once with origin 0 to measure it.
- An unknown name is a mod error, and 0 is used: `[GNX] ERROR: Sprite 'witch_banner': yorig must be a number or "top", "middle", "bottom", not botom; 0 is used`

### 5.4 gnx: references and vanilla sprite names

Wherever GNX expects a sprite (clothing maps, icons, cell layers, `human_spr`, `mon_spr` and so on), you can write:

| You write | GNX uses |
|---|---|
| `"gnx:idle_head"` | The entry `idle_head` from the `sprites` dict of the same class or cell. |
| `"spr_h_peasant_idle_head"` | The vanilla game sprite with that name, with all its frames. |
| `-1` | Nothing. |

> **When** a `gnx:` key does not exist or a vanilla name has a typo, the result is `-1`: nothing is drawn and **no warning is written**, so check spelling and case first when a part is invisible. Exception: in a class's clothing and naked maps GNX draws the vanilla sprite instead and writes a warning ([6.2](#62-override-changing-an-existing-class)).

> **When** a sprite field holds a number other than `-1`, GNX uses it as a game sprite number. `0` does not mean "none".

### 5.5 How frames are arranged in a strip

Captive body sprites (head, breast, leg, leg part, cape and their `_c` overlays) are not simple animations. One strip holds the poses of **every cell** that shares the sprite, for **every skin tone**. GNX picks the frame like this:

```
frame number = (row × skins + skin) × frames_per_phase + frame
```

- `row`: the cell pose; each vanilla cell drawing class sprites has one ("Strip row" in [Appendix A](#appendix-a-vanilla-ids-and-cell-list)), and a custom cell picks one with `character_row` ([§9](#9-the-physical-block-how-a-cell-behaves)).
- `skins` / `skin`: 3 and 0–2 for normal classes, 1 and 0 for special classes.
- `frames_per_phase`: 2 for idle (also the start in standard cells) and tentacle birth, 5 for loop (also ejaculation).
- `frame`: the frame inside that short animation, from 0.

So the strip goes **row by row**, inside each row **skin by skin**, and inside each skin **frame by frame**. The idle strip of a normal class:

```
frames:  0-1    2-3    4-5   |  6-7    8-9    10-11  | ... |  84-85  86-87  88-89
         skin0  skin1  skin2 |  skin0  skin1  skin2  | ... |  skin0  skin1  skin2
         row 0 (WALL 1)      |  row 1 (WALL 2)       | ... |  row 14 (FOREPLAY)
```

Example: a Witch with skin 2 in WALL 2 (row 1), idle frame 1: `(1 × 3 + 2) × 2 + 1 = 11`, the 12th picture in the strip.

**Hair** works the same way with the **hair colour** (0, 1 or 2) instead of the skin tone. Hair always has 3 colours, also for special classes.

### 5.6 Frame counts

Standard cells have 15 rows (h_type 1–15), big cells 8 (h_type 17–24), tentacle cells 7 (h_type 27–33). The formula from [5.5](#55-how-frames-are-arranged-in-a-strip) gives:

| Sprite | Normal class (3 skins) | Special class (1 skin) |
|---|---|---|
| Standard idle body parts and `_c` overlays (phase 1 and start) | 90 = 15 × 3 × 2 | 30 = 15 × 1 × 2 |
| Standard loop body parts and `_c` overlays (phases 2 and 3) | 225 = 15 × 3 × 5 | 75 = 15 × 1 × 5 |
| Tentacle idle (phase 1) | 42 = 7 × 3 × 2 | 14 |
| Tentacle loop (phases 2 and 3) | 105 = 7 × 3 × 5 | 35 |
| Tentacle birth (phase 4) | 42 = 7 × 3 × 2 | 14 |
| Hair, standard idle / loop | 90 / 225 | 90 / 225 (3 colours) |
| Big start / idle / loop | 36 / 48 / 105 | 12 / 16 / 35 |
| Hand (`hand_color`, tentacle `hand`) | 6 | 2 |
| Icon / icon hair | 3 / 3 | 1 / 3 |
| Carry head / carry hair (ogre patrol) | 24 / 24 (3 × 8) | 8 / not used |

- Big strips count rows from 0 but do not all hold 8 rows: a start strip holds rows 0–5 (36 = 6 × 3 × 2), an idle strip rows 0–7 (48 = 8 × 3 × 2), a loop strip rows 0–6 (105 = 7 × 3 × 5).
- A special class can end its standard strips early with `max_row`; rows from `max_row` on fall back to vanilla drawing ([§16](#16-special-classes-and-monster-sprite-overrides)).
- A log line such as `[GNX] idle_head: strip frames=90 idx=<sprite>` shows the frame count GNX used for an entry.

### 5.7 Hand, icon and carry sprites

**Hand.** The class's `hand_color` sprite (and the per-leg `hand` in `clothing_tent`) is drawn once for each hand, at positions the cell sets. Its frame:

```
frame number = skin × (frames ÷ 3) + pose
```

- `pose` is 0 normally and 1 at the body frames listed in the cell's `hand_frames` ([§9](#9-the-physical-block-how-a-cell-behaves)).
- Normal class: **6 frames** (skin 0 pose 0, skin 0 pose 1, skin 1 pose 0, … skin 2 pose 1); with only 2, the skin tones get the wrong hands. Special class: **2 frames** (pose 0, pose 1).

**Icon.** The small head picture in unit lists.

- `icon`: 3 frames, one per skin tone, 21 × 26 pixels with origin 10, 13, like the vanilla icon (the log prints it as `vanilla icon (class 0 frame 0): xo=10 yo=13 w=21 h=26`). Special classes use 1 frame.
- `icon_hair`: 3 frames, one per hair colour. `-1` = no hair on the icon.
- With `"icon": -1` the game shows an unrelated picture from its own icon sheet. Always give a mod class an icon.

**Carry.** When an ogre on patrol carries a captive, GNX draws the class's `carry_head` and `carry_hair` by itself: 8 frames per skin tone or hair colour (24). For a special class `carry_head` is the whole body, 8 frames. Details: [§6](#6-classes-classesjson).

### 5.8 Packing tool and atlas

- GNX loads per-frame PNGs directly with `folder` or a `frames` list, so packing strips is optional.
- The Python script `gnx_pack_strips.py` turns per-frame folders into strips: `python gnx_pack_strips.py path/to/my_mod --force`, with files named `<strip name>/<strip name>_<i>.png`.
- For many sprites, an atlas loads faster than separate strips ([§20](#20-atlas-packing)).
- **The game can show about 32,700 sprite textures loaded from mods, across all mods together.** Past that, sprites still load without an error but draw nothing: cells and characters turn invisible. Since 1.5.6 a whole strip counts as one texture, however many frames it holds (before, every frame of a strip counted as one); a whole atlas page counts as one too. Every frame of a `folder` or a `frames` list still counts as one. GNX reports going over as a mod error naming the mods that use the most, and the MODS page shows how full it is, as `SPRITE TEXTURES 25% (8195)` (amber from 90 %). Game sprites that `sprite_replace` or `monster_art` replace count once per frame, three times (your art, the copy in the game's sprite, and the backup of the game's own art, so it can come back), and every frame of `world` art counts too. An atlas still loads faster and uses less memory than many strips; a 4096 x 4096 page took about 160 MB of RAM in a test.
- **Strips load in the background (new in 1.5.6).** The title screen opens the main menu once they are in ("LOADING MOD ART n LEFT" while they load; for most mod sets that is a moment). If a mod's art looks wrong because of it, a player can switch back to the old loading: start the game with `-gnx-sync-strips`, or put an empty file `sync_strips.txt` in `GNX_mods/`. A strip PNG that is cut or damaged is refused with a mod error instead of being loaded.

> **When** `frames` does not match the picture (a 90-frame strip declared with `"frames": 30`), every frame is three times too wide and the animation shows the wrong poses.

### 5.9 Replacing game sprites (sprite_replace)

**In short:** `sprite_replace` puts your art in place of game sprites, by their names. Every cell, phase and screen that draws that sprite then draws yours, with no cell or class setup. Use it for re-skins: an outfit for a vanilla girl, a new look for a cell.

```json
{
  "name": "Lilith Outfit",
  "version": "1.0.0",
  "compatible_game_versions": ["1.40"],
  "sprite_replace": "sprite_replace.json"
}
```

`sprite_replace.json` (or the same object written directly in the manifest):

```json
{
  "spr_h_lilith_hand_c": "lilith/spr_h_lilith_hand_c",
  "spr_h_lilith_big_idle_head": "lilith/big_idle_head.png"
}
```

| Value | What GNX loads |
|---|---|
| a folder | one PNG per frame, by the number at the end of the name; numbering from 0 or from 1 both work (as exported by UndertaleModTool or Aseprite). Each file replaces the frame its number names: a missing number, and every frame after the last file, keeps the game's own art, so `milk_1`, `milk_2`, `milk_4` replace frames 0, 1 and 3 of `spr_milk_item` only |
| a `.png` file | a strip with as many frames as the game sprite |
| an object | a sprite entry as in [5.2](#52-where-gnx-takes-the-image-from) (`strip` + `frames`, `folder`, `frames` list) |
| `{"atlas": "<entry>"}` | new in 1.5.4: the entry of your own atlas ([20](#20-atlas-packing)), drawn in place of the game sprite; see below |

- Your art takes the game sprite's origin; give `xorig` / `yorig` in an object only to change it.
- Each frame must have the game sprite's size. Otherwise it is a mod error and the game sprite stays as it is.
- Another frame count is allowed but logged: the game plays the frames it counts, so frames past the game's count are never shown.
- A key is a sprite name, never the file name of one frame: an exported `spr_icon_4.png` is frame 4 of `spr_icon`, and `"spr_icon_4"` is a mod error (`is not a game sprite`).
- Names: UndertaleModTool shows every game sprite's name; [Appendix A](#appendix-a-vanilla-ids-and-cell-list) lists the cells.
- New in 1.5.2. Set `"min_gnx_version": "1.5.2"` in the manifest ([4.2](#42-the-version-check)): an older GNX does not know `sprite_replace` and would load the mod with no visible change.
- Turning the mod off in the MODS menu or a travel to a map where the mod is not loaded puts the game's own art back, without a restart.

- A sprite sheet that is shared by many monsters or screens (`spr_mon_icon`, `spr_mon_icon_head`, `spr_infant_ui_head`), props and backgrounds are replaced with `sprite_replace`; `monster_art` ([§10](#10-cell-sprites-human_spr-and-monster_art), [16.7](#167-monster_art-by-class-and-for-all-monsters)) is for the monsters by class, by cell, and at other sizes.
- **Atlas mods:** the file name of a `sprite_replace` entry may be the name of an entry in your own atlas ([§20](#20-atlas-packing)). Before 1.5.2 that gave a wrong size error, or could assign wrong art when the sizes matched; GNX now bakes the atlas art into a real sprite first. The same loader serves the `world` art of `monster_art` ([16.8](#168-world-art-how-monsters-stand-walk-and-carry)).
- **Drawn from the atlas (new in 1.5.4):** `"spr_h_nun_idle_head": {"atlas": "nun_idle_head"}` draws that entry of your `atlas/uv.json` wherever GNX draws the game sprite, and leaves the game sprite alone. It costs no sprite frames ([5.8](#58-packing-tool-and-atlas)), so a re-skin of every girl fits: 28,000 frames took two atlas pages. The origin is the entry's `xo` / `yo`: give it the game sprite's. Sizes are not compared; another frame count is logged. Only captives' sprites can be drawn this way (`spr_h_...` but not `spr_h_goblin_...`, `spr_h_hobgoblin_...`, `spr_h_ogre_...`, `spr_h_tent_...`; `spr_giant_...`; `spr_ogre_carry_...`): another sprite is a mod error, give it a folder or a strip. Set `"min_gnx_version": "1.5.4"`: an older GNX reports every such entry as a mod error.
- **Several mods:** the game's own sprite is the one your art is compared with, also when an earlier mod already replaced it. Before 1.5.2 a `sprite_replace` after a mod that changed the size of that sprite failed its size check.
- **`active_dates`:** a manifest key `"active_dates": ["12-01", "01-06"]` (two `MM-DD` dates, a window that may cross the new year) puts the manifest's `sprite_replace` and `monster_art` in place only between those dates. Outside them the game's own art stays, and the player can turn the art on all year with the MODS menu's ALL YEAR switch. The cells and classes of the mod are not affected. Dates that are not two `MM-DD` texts are a mod error and the art applies all year.
- **`season_notice`** (new in 1.6): with `active_dates`, a manifest key `"season_notice": ["line 1", "line 2"]` announces the mod's first season. Until that season, a mod that holds nothing but seasonal art is left out of the MODS menu; a mod with cells, classes, quests or items, or one with a loading problem, stays listed. When the season comes, the main menu shows these lines once in a dialog with an OK button, and never again on that PC (`gnx_season_seen.json` in the save folder). `season_notice` without valid `active_dates` is a log warning and is ignored.
- **Deploying:** `build_mod.py` copies every file the manifest's `sprite_replace` and global `monster_art` name, from any folder of the mod.
- **The collision box stays the game's.** The game uses a sprite's collision box for patrol speed and for sending monsters into transfer cells, so after the swap GNX puts the game's own box back on the sprite, as a rectangle, when your art would give another one. This holds for `sprite_replace` at the same size too. Gameplay does not depend on the art you ship.
- **The frame limit** counts a replaced sprite three times: the frames of your art, the copy in the game's sprite and a backup of the game's own art ([5.8](#58-packing-tool-and-atlas)). An `{"atlas": ...}` entry counts none.

> **When** two mods replace the same game sprite, the one loaded last wins.

### 5.10 Art that changes during play (conditions and sprite_variants)

**In short:** give art conditions, and GNX changes it while the game runs: the shop icon from day 2, a swimsuit on the beach map, a new wall once a quest set a state key. Game sprites use a list of blocks in `sprite_replace`; classes and cells use `sprite_variants` next to their `sprites`. New in 1.6.1: set `"min_gnx_version": "1.6.1"` ([4.2](#42-the-version-check)).

**Game sprites: a list in `sprite_replace`**

```json
"sprite_replace": [
  {
    "name": "Shop icon",
    "sprites": { "spr_raid_shop_button": "art/shop_icon.png" }
  },
  {
    "name": "Shop icon from day 2",
    "conditions": [{ "type": "day_gte", "value": 2 }],
    "sprites": { "spr_raid_shop_button": "art/shop_icon_new.png" }
  }
]
```

| Block key | What it does |
|---|---|
| `name` | optional; messages use it |
| `conditions` | optional; one condition or a list of them, which must all hold. A block without conditions always holds |
| `sprites` | game sprite name -> art, in every form of [5.9](#59-replacing-game-sprites-sprite_replace); or the name of a JSON file with that object |

- **The last block that holds wins**, sprite by sprite. Write the base look first and the special cases after it.
- When no block holds, the sprite shows what it showed before: the game's art, or the art of a plain `sprite_replace` of an earlier mod.
- The old form, one object of sprite name -> art, works as before and is the same as one block without conditions.
- Between mods, the last loaded mod that has art for a sprite wins.
- An error in a block (a sprite that does not exist, art of the wrong size) leaves that block out; the others still work.

**Classes and cells: `sprite_variants`**

```json
{
  "name": "MILK BAR",
  "sprites": {
    "milk_bar_back": { "strip": "strips/spr_milk_bar_back.png", "frames": 1, "yorig": 108 }
  },
  "sprite_variants": [
    {
      "name": "Night bar",
      "conditions": [{ "type": "state_equals", "key": "night", "value": 1 }],
      "sprites": { "milk_bar_back": "strips/spr_milk_bar_back_night.png" }
    }
  ]
}
```

- `sprite_variants` is a **list** of blocks like the ones above, also for one variant.
- Its keys are **keys of the entry's own `sprites`** (`milk_bar_back`, `idle_head`), not game sprite names. A key that `sprites` does not have is a mod error.
- A key no variant names keeps its own art.

| Variant value | What GNX loads |
|---|---|
| a file name | the entry's own sprite with only its file changed: `frames`, origin and the rest stay |
| an object | its fields laid over the entry's own; if it names a file (`strip`, `folder`, `path`), that file replaces the entry's |
| `{"atlas": "<entry>"}` | that entry of your atlas ([§20](#20-atlas-packing)), with the origin of the key's own sprite. A path such as `"strips/spr_x.png"` names the entry `spr_x` |

- **Keys packed in your atlas:** when the key's own art is in your atlas, its variants must be in the atlas too, on the same page. A file outside the atlas is a mod error. Put the variant's PNG in `strips/`, name it in the variant as a `strip` with its `frames`, and pack again ([5.8](#58-packing-tool-and-atlas)): the packer packs every file of `strips/` and finds the frame count of a strip named anywhere in your JSON, `sprite_variants` too. Another frame count than the key's own is logged.
- **One file, one sprite:** GNX loads a file once per mod. Two keys that load the same file with the same `frames` and origin share one sprite, and a variant of one changes both. The same holds for two keys drawn from one atlas entry. Give each key its own file when they must change apart.
- A variant that holds when the game loads shows a moment later, once its strip has loaded.

**Conditions**

- Every quest condition works ([QUESTS_SCHEMA.md](QUESTS_SCHEMA.md)): `day_gte`, `on_map`, `state_equals`, `gold_gte`, `cell_built` and the rest. State conditions read your own mod's state; a quest's `set_state` or a tool's `set_state` action ([§17](#17-tools-toolsjson)) changes it.
- Every change shows on the next frame.
- A block whose conditions are all of these types is checked only when what they read changes, so it costs nothing in between: `state_equals`, `state_gte`, `state_lte` (your state), `day_gte`, `day_every` (the day), `on_map`, `map_visited`, `map_unlocked` (the maps).
- A block with any other condition, such as `gold_gte` or `cell_built`, is checked every frame.
- **Many blocks:** a block checked every frame costs about 0.01 ms per frame, so a hundred cost about 1 ms of each frame. For more, drive the art from a state key that a quest or tool sets.
- `raid_won` always holds; it means something only in a hook.
- `chance` and `event_equals` cannot be used, also not inside `and` / `or`: `chance` rolls again at every check, so the art would flicker, and `event_equals` reads the event of a cell trigger, which art never runs in. A block that uses one is a mod error and is left out; the mod's other blocks still work.

> **When** the log says `sprite_variants ... is not a key of the entry's "sprites"`, the variant names a sprite (`spr_..._idle_head`) where the key from `sprites` (`idle_head`) belongs.

> **When** a variant shows nothing new and the log says `sprite_variants must be a list of variants`, it was written as an object; put the block in `[ ... ]`.

> **When** the log says `the entry's own art is in the mod's atlas, so its variant must be in the atlas too`, pack the variant's PNG into the atlas, as above.

---

## 6. Classes (classes.json)

**In short:** a *class* is a type of human unit you can capture, such as Peasant, Knight or Lilith. Your classes file (named in `manifest.json`, usually `classes.json`) adds new classes or changes existing ones: the name, the look in each kind of cell, raid strength, where the class spawns and what its offspring become.

The file is a JSON **list** with one object per class. A minimal but complete class:

```json
[
  {
    "name": "Witch",
    "has_hair": false,
    "default_leg": 1,
    "hand_color": "gnx:hand",
    "icon": "gnx:icon_head",
    "fap_mul": 2,
    "bap_mul": 3,
    "birth_class": { "goblin": 2, "hobgoblin": 1, "tentacle": 0, "ogre": 3 },
    "raid_spawns": [
      { "stage": 2, "level": 1, "weight": 20, "min_lvl": 0, "max_lvl": 2 }
    ],
    "sprites": {
      "hand": { "strip": "strips/spr_h_witch_hand.png", "frames": 6, "origin_from": "spr_h_base_hand" },
      "icon_head": { "strip": "strips/spr_unit_icon_witch_head.png", "frames": 3, "origin_from": "spr_unit_icon_head" },
      "idle_head": { "strip": "strips/spr_h_witch_idle_head.png", "frames": 90, "origin_from": "spr_h_base_idle_head" },
      "idle_breast": { "strip": "strips/spr_h_witch_idle_breast.png", "frames": 90, "origin_from": "spr_h_base_idle_breast" },
      "idle_leg_1": { "strip": "strips/spr_h_witch_idle_leg_1.png", "frames": 90, "origin_from": "spr_h_base_idle_leg_1" },
      "idle_legp": { "strip": "strips/spr_h_witch_idle_leg_part.png", "frames": 90, "origin_from": "spr_h_base_idle_leg_part" },
      "loop_head": { "strip": "strips/spr_h_witch_loop_head.png", "frames": 225, "origin_from": "spr_h_base_loop_head" },
      "loop_breast": { "strip": "strips/spr_h_witch_loop_breast.png", "frames": 225, "origin_from": "spr_h_base_loop_breast" },
      "loop_leg_1": { "strip": "strips/spr_h_witch_loop_leg_1.png", "frames": 225, "origin_from": "spr_h_base_loop_leg_1" },
      "loop_legp": { "strip": "strips/spr_h_witch_loop_leg_part.png", "frames": 225, "origin_from": "spr_h_base_loop_leg_part" }
    },
    "clothing_standard": {
      "phase_1": {
        "leg_1": { "head": "gnx:idle_head", "breast": "gnx:idle_breast", "leg": "gnx:idle_leg_1", "leg_part": "gnx:idle_legp" }
      },
      "phase_2": {
        "leg_1": { "head": "gnx:loop_head", "breast": "gnx:loop_breast", "leg": "gnx:loop_leg_1", "leg_part": "gnx:loop_legp" }
      }
    }
  }
]
```

**What this example does:**

- `"name": "Witch"`: other files refer to the class as `"my_mod.Witch"`. Without `class_id`, GNX makes a stable ID from that text ([6.1](#61-class-ids)).
- `"has_hair": false`: no separate hair layer; her hair is painted into the head sprites.
- `"default_leg": 1`: every Witch has leg variant 1, so the clothing map needs only `leg_1`.
- `hand_color` is the hand overlay in standard and big cells; `icon` is the head picture in menus and on the raid screen (3 frames, one per skin tone).
- `fap_mul` / `bap_mul` set her raid strength ([6.4](#64-raid-strength-and-pregnancy)); `birth_class` says which troop type her children join ([§14](#14-pregnancy-and-birth)).
- `raid_spawns` lets her appear in Forest raids (stage 2) at encounter level 1, shown in game as Forest lvl 2 ([§13](#13-raid-spawns-and-the-trade-shop)).
- `sprites` declares the image files ([§5](#5-sprites)); `clothing_standard` says what she wears in standard cells while waiting (`phase_1`) and during the act (`phase_2`) ([§7](#7-clothing-maps-how-a-class-looks-in-each-cell)).

The log line `[GNX] class <id> registered: <name>` shows each class's ID.

> **When** a class has no `clothing_big` or `clothing_tent`, like this Witch, she can still enter big cells (G.BANG, TRANSFER…) and tentacle cells (BIND, T.WALL…), where the game falls back to vanilla drawing code that does not support a modded class, so parts are missing or wrong. Give every class all three maps, or keep it out with `only_listed_cells`.

### 6.1 Class IDs

Vanilla classes use 0–13 ([Appendix A](#appendix-a-vanilla-ids-and-cell-list)); new classes get 14–9999. Normally GNX makes the ID as a [hash](#2-glossary) of `"<folder>.<name>"`; renaming either changes it ([3.4](#34-duplicate-ids)).

`class_id` is **read only with `"override": true`**:

- If that ID exists, your entry is **merged** into the class ([6.2](#62-override-changing-an-existing-class)).
- If not, a new class is created at exactly that ID. This is the only way to pin a class to a chosen number.

> **When** a pinned ID is already used by another mod, no second class is made: the entry is merged into that mod's class.

### 6.2 override: changing an existing class

`"override": true` with a `class_id` changes an existing class, usually a vanilla one. GNX **merges the top-level keys**: each key you write replaces the old value, every other key stays. You do not need to repeat sprites or clothing to change one number.

```json
[
  { "override": true, "class_id": 0, "preg_c_override": 3 }
]
```

Every new Peasant (class 0) gets 3 pregnancies; everything else stays vanilla. The log shows `[GNX] class_id 0 override (merge)`.

On vanilla classes (0–13) these keys have **no effect**; the game's built-in rules apply:

- `birth_class`, `birth_classes`, `birth_spr` ([§14](#14-pregnancy-and-birth))
- `mon_spr_overrides` ([§16](#16-special-classes-and-monster-sprite-overrides))
- `carry_head` / `carry_hair` sprites ([6.5](#65-ogre-carry-sprites)); `carry_base_spr` works on every class
- `only_listed_cells`

**Clothing maps are filled in.** In `clothing_standard`, `clothing_big`, `clothing_tent` and the three `naked_*` maps, every part you leave out comes from the old class, so `"clothing_standard": { "phase_1": {...} }` keeps the old `phase_2`. A missing or unloadable sprite in your map is replaced by the old one, with `[GNX-WARN] Mod 'my_mod' class 0: 2 sprite(s) missing or not loadable, using the vanilla class's instead`. A part with `leg_any` gets no old `leg_0`–`leg_2`. In a **new** non-special class, only a sprite that fails to load is replaced by the Peasant's, with the same warning; a part or phase you leave out is not filled in ([7.10](#710-complete-example-special-class)). A new non-special class that leaves out `clothing_standard`, `clothing_big` or `clothing_tent` entirely wears the Peasant's there (`[GNX-WARN] ... has no clothing_standard ...: using the vanilla peasant's`).

> **When** an override contains another object, that object is not merged but replaced as a whole. Write the complete object.
> - `clothing_giant`: replaced completely.
> - `mon_spr_overrides`: replaced completely.
> - `birth_spr`: replaced completely.
> - `post_raid`: replaced completely.
> - `birth_class`: `{ "goblin": 2 }` sets the other three species to 0.
> - `voice`: `{ "pitch": 1.0 }` without `bank` loses the voice bank.

> **When** Hathor (9), Nyx (10), Selene (11), Morrigan (12) or Bastet (13) is overridden without `fap_mul` and `bap_mul`, the defaults 1 and 0 replace their built-in raid strength. Write both keys.

> **When** **another mod's** class (ID ≥ 14) is overridden with new `carry_head`/`carry_hair` sprites, they replace the old ones.

### 6.3 Core fields

| Key | What it means | Type | Default |
|---|---|---|---|
| `name` | Class name: used in refs (`"my_mod.Witch"`, case-sensitive), for the hash ID and as the class name in game. | text | `"UNKNOWN"` (always set it) |
| `override` | `true` = change an existing class or create one at a fixed `class_id` ([6.2](#62-override-changing-an-existing-class)). | true/false | `false` |
| `class_id` | ID number, read only with `"override": true`. | number | hash (14–9999) |
| `is_special` | A "special" class with one skin tone and its own clothing format, like Lilith or Nyx ([§16](#16-special-classes-and-monster-sprite-overrides)). | true/false | `false` |
| `has_hair` | `true` = each unit gets one of 3 hair variants from the `hair` sprites; `false` = no hair layer. | true/false | `true` |
| `hand_color` | Hand overlay (gloves or skin colour) for normal classes in standard and big cells; tentacle cells use the per-leg `hand` of `clothing_tent`. 6 frames: 3 skins × open/closed. | sprite or -1 | `-1` |
| `icon` | Head icon in menus and on the raid screen, 3 frames (one per skin). Without it the game shows an unrelated picture from its icon sheet, so always set it. | sprite or -1 | `-1` |
| `icon_hair` | Hair on the icon, 3 frames (one per hair variant); drawn only with `icon` and hair. | sprite or -1 | `-1` |
| `lore` | A short text about her, shown on her page of the CAPTIVES guide (settings > DEBUG > CAPTIVES, [17.3](#173-built-in-menus-spawn-and-gnx-debug)). About 150 characters fit. Translatable through `lang/`. | text | none |
| `default_leg` | Fixed [leg variant](#2-glossary) for the class: `1` or `2` (normal poses) or `0` (kneeling body of vanilla Shaman, Warrior and Bastet). | number | random 1 or 2 |
| `scr_unit` | Passive effect in a cell: `0` = milk refills over time like Hathor, `1` = remaining pregnancies slowly refill to the starting number like Selene, `-1` = none. | number | `-1` |
| `only_listed_cells` | `true` = enters only cells whose `required_class` lists it ([§8](#8-cells-cellsjson)); vanilla cells must be patched to allow it ([§12](#12-patching-vanilla-cells-and-classes)). IDs ≥ 14 only. | true/false | `false` |
| `free_cells_when` | A quest condition ([QUESTS_SCHEMA.md](QUESTS_SCHEMA.md)), e.g. `{ "type": "state_equals", "key": "dael_free", "value": 1 }`. While it holds, `only_listed_cells` is lifted: the class may enter every cell. Checked each time, so a quest's `set_state` side effect frees her at once, and the save keeps it with the mod's state. New in GNX 1.6.1. | object | none |
| `voice` | Fixed moan voice, e.g. `{ "bank": "soft", "pitch": 1.0 }`, with a bank from your own `sounds.json` ([§18](#18-sounds-soundsjson)). | object | random voice |

> **When** a special class (`is_special: true`) has none of `clothing_standard`, `clothing_big`, `clothing_tent` and `clothing_giant`, she has no pictures for cells that draw the captive from her clothes: every vanilla captive cell and mod cells in `base+class` mode. Since 1.6.1 GNX keeps her out of those cells (before, she crashed the game with `clothing_standard not set before reading it`). She still enters cells that draw her themselves (`fixed` or `class_map` mode, [§10](#10-cell-sprites-human_spr-and-monster_art)) and cells whose `required_class` lists her; `free_cells_when` does not change that.

**One cell only, then everywhere.** To keep a class in her own cell until a quest frees her:

```json
// classes.json
{ "name": "Dael", "is_special": true, "only_listed_cells": true,
  "free_cells_when": { "type": "state_equals", "key": "dael_free", "value": 1 } }

// cells.json, her desk: "required_class" goes in "physical"
"physical": { "required_class": ["my_mod.Dael"], ... }

// quests.json, the reward event, and dael_free in the manifest's save_state fields
"side_effects": [ { "type": "set_state", "key": "dael_free", "value": 1 } ]
```

The desk's `required_class` also keeps every other class out of the desk. After the quest she can enter any cell that has pictures for her: give her clothing maps ([§7](#7-clothing-maps-how-a-class-looks-in-each-cell)) for the vanilla cells.

### 6.4 Raid strength and pregnancy

| Key | What it means | Type | Default |
|---|---|---|---|
| `fap_mul` | Enemy **HP** the class adds to a raid encounter: `fap_mul × unit level`. | number | `1` |
| `bap_mul` | Enemy **AP** (attack power) added: `bap_mul × unit level`. | number | `0` |
| `preg_c_override` | How many times a unit can get pregnant; each birth uses one. `-1` = unlimited ([§14](#14-pregnancy-and-birth)). | number | 4–9, by unit level |
| `preg_mon_type_override` | Forces the children's species, whoever bred her: `0` goblin, `1` hobgoblin, `2` tentacle, `3` ogre. | number | breeding monster's species |

Vanilla `fap_mul`/`bap_mul`: Peasant 1/0, Cleric 1/4, Knight 3/1, Ranger 2/5, Nun 0/2, Samurai 6/2, Shaman 1/2, Warrior 5/0.

### 6.5 Ogre carry sprites

In PATROL (h_type 24) an ogre can carry a unit around. For classes with ID ≥ 14, GNX draws the carried unit from `sprites` entries with these exact names; no other key points to them.

```json
{
  "name": "Witch",
  "carry_base_spr": { "leg_1": "gnx:carry_base", "leg_2": "gnx:carry_base", "leg_0": "gnx:carry_base_kneel" },
  "sprites": {
    "carry_head": { "strip": "strips/spr_h_witch_carry_head.png", "frames": 24, "origin_from": "spr_ogre_carry_head_peasant" },
    "carry_base": { "strip": "strips/spr_h_witch_carry_base.png", "frames": 24, "origin_from": "spr_ogre_carry_base" },
    "carry_base_kneel": { "strip": "strips/spr_h_witch_carry_base_v3.png", "frames": 24, "origin_from": "spr_ogre_carry_base_v3" }
  }
}
```

- `carry_head`: the head, 8 walk frames × 3 skin tones = 24.
- `carry_hair` (not used, the Witch has no hair): 8 frames × 3 hair variants = 24.
- `carry_base_spr`: the body, either one sprite or one per leg variant (`leg_0`, `leg_1`, `leg_2`); missing poses stay vanilla. Also 8 × 3 frames. Unlike the other two, it also works on vanilla classes.
- Canvas 115 × 115 with origin (55, 114), like the vanilla carry sprites, or `origin_from`.

For **special** classes `carry_head` is the **whole** carried body (8 frames, one skin), and `carry_hair` and `carry_base_spr` are ignored. Without `carry_head`, **nothing** is drawn on the ogre's back.

The ogre's own walking sprite is the `patrol` key of `mon_spr_overrides` ([§16](#16-special-classes-and-monster-sprite-overrides)), or, new in 1.5.2, the address `ogre.carry.walk` of the class's `monster_art` ([16.7](#167-monster_art-by-class-and-for-all-monsters)).

### 6.6 Other class keys

| Key | Purpose | Section |
|---|---|---|
| `sprites` | The class's image files | [§5](#5-sprites) |
| `sprite_variants` | Other art for `sprites` keys while conditions hold (new in 1.6.1) | [5.10](#510-art-that-changes-during-play-conditions-and-sprite_variants) |
| `clothing_standard`, `clothing_big`, `clothing_tent`, `clothing_giant` | Look in each cell type | [§7](#7-clothing-maps-how-a-class-looks-in-each-cell) |
| `naked_standard`, `naked_big`, `naked_tent` | Bare body under the clothes | [§7](#7-clothing-maps-how-a-class-looks-in-each-cell) |
| `raid_spawns`, `trade_stage` | Raid enemies and the trader's shop | [§13](#13-raid-spawns-and-the-trade-shop) |
| `birth_class`, `birth_classes`, `birth_spr` | Offspring and birth animations | [§14](#14-pregnancy-and-birth) |
| `post_raid`, `tower_boss_condition` | Cage escape and tower boss | [§15](#15-bosses-cage-escape-and-tower) |
| `gb1_breast_d2`, `mon_spr_overrides` | Special sprites in some vanilla cells | [§16](#16-special-classes-and-monster-sprite-overrides) |
| `monster_art` | Replace vanilla monster sprites by address, on captives of this class | [16.7](#167-monster_art-by-class-and-for-all-monsters) |
| `mon_sprite_swap` | Old key: replace vanilla monster sprites by name, in every cell | [16.11](#1611-mon_sprite_swap-replacing-monster-sprites-by-name-old-key) |
| `carry_base_spr` | Ogre carry body | [6.5](#65-ogre-carry-sprites) |
| `milk_lvl`, `sell_lvl` | Milk level the class gives; from which level the raid trader buys her | [Classes: milk_lvl and selling](#classes-milk_lvl-and-selling) |
| `cell_bonus` | More or less gold and mood in some cells | [8.6](#classes-that-pay-more-or-less-in-some-cells-cell_bonus) |
| `clothing_standard.max_row` | Special classes: where their standard strips end | [16.2](#162-clothing_standardmax_row) |
| `class_name` | Old name of `name`, read only next to `birth_classes` in old mods; write `name` | [§14](#14-pregnancy-and-birth) |

> **When** the classes file is not a JSON list `[ ... ]` (even for one class), loading stops with `Mod '<folder>': <file> is not a JSON array`.

> **When** a modded class has neither `clothing_standard` nor `clothing_giant`, the self-test reports `[GNX-TEST] FAIL  T16 mod class entries invalid: <ids>`. T16 does not check the phases, so treat `clothing_standard` with `phase_1` and `phase_2` as required for normal classes. A new class that is not special and has no clothing map at all wears the vanilla Peasant's. A new **special** class (`is_special`) with none of `clothing_standard`, `clothing_big` and `clothing_tent` gets a log warning (since 1.6): the Peasant's clothes do not fit a special class, and she stops the game in any vanilla cell. Keep such a class in your own cells.

---

## 7. Clothing maps: how a class looks in each cell

**In short:** a *clothing map* tells GNX which sprites to draw for your class in a group of cells. For a normal class the game draws a shared bare body (the "base body") and your map adds clothes, head and hair on top. There is one map per cell type (standard, big, tentacle, giant), with sprites per [phase](#2-glossary) (animation stage) and per [leg variant](#2-glossary).

```json
{
  "name": "Witch",
  "clothing_standard": {
    "phase_1": {
      "leg_1": { "head": "gnx:idle_head", "breast": "gnx:idle_breast", "leg": "gnx:idle_leg_1", "leg_part": "gnx:idle_legp" },
      "leg_any": { "head": "gnx:idle_head", "breast": "gnx:idle_breast", "leg": "gnx:idle_leg_2", "leg_part": "gnx:idle_legp" },
      "cape": "gnx:idle_cape"
    },
    "phase_2": {
      "leg_1": { "head": "gnx:loop_head", "breast": "gnx:loop_breast", "leg": "gnx:loop_leg_1", "leg_part": "gnx:loop_legp" },
      "leg_any": { "head": "gnx:loop_head", "breast": "gnx:loop_breast", "leg": "gnx:loop_leg_2", "leg_part": "gnx:loop_legp" }
    }
  }
}
```

**What this example does:**

- `clothing_standard` is used in standard cells such as WALL 1 or RIDE 1.
- `phase_1` is the idle animation (waiting), `phase_2` the loop (the act); ejaculation (phase 3) reuses `phase_2`.
- `leg_1` is for units with leg variant 1; `leg_any` is the fallback for every other pose, here pose 2.
- `head`, `breast`, `leg` and `leg_part` (a separate piece such as a skirt hem) are the clothing sprites. `hair` is left out because the Witch has no hair.
- `cape` is a phase-level extra sprite, drawn on the cell's cape layer (type 11). Among vanilla standard cells only M.PRESS 1 and DISPLAY have that layer.
- The `gnx:` sprites must be declared in the class's `sprites` ([§5](#5-sprites)); they are left out to keep the example short.

### 7.1 Which map is used in which cell

The `mode` and `base_body` of a cell's `human_spr` ([§10](#10-cell-sprites-human_spr-and-monster_art)) decide which map GNX reads:

| Cell setting | Vanilla cells | Normal class uses | Special class uses |
|---|---|---|---|
| `base+class`, `base_body: "standard"` | WALL 1, WALL 2, TITFUCK, MILK 1, BIRTH 1, ORAL, WALL 3, WALL 4, M.PRESS 1, DISPLAY, DRINK, BIRTH 2, PRONE, RIDE 1, FOREPLAY | `clothing_standard` (+ `naked_standard`) | `clothing_standard` tables |
| `base+class`, `base_body: "big"` | TRANSFER, G.BANG 2, G.BANG 1, M.PRESS 2, BEHIND, RIDE 2, G.BANG 3, PATROL | `clothing_big` (+ `naked_big`) | `clothing_big` tables |
| `base+class`, `base_body: "tent"` | BIND 1, BIND 2, T.WALL 1, T.WALL 2, T.WALL 3, MILK 2, RECOVER | `clothing_tent` (+ `naked_tent`) | `clothing_tent` tables |
| GIANT (`h_type` 37) | GIANT | `clothing_giant`, otherwise `clothing_standard` | `clothing_giant`, otherwise `clothing_standard` |
| `mode: "fixed"` | DAIRY, CHAINS, L.SHRINE | nothing: the cell has its own sprites | nothing |
| no `human_spr` | CLONE, CLEAN, S.SHRINE, F.SHRINE, R.SHRINE | nothing: no class sprites here | nothing |

Custom cells follow their own `human_spr`. In `fixed` and `class_map` mode the cell supplies the sprites and clothing maps are ignored. In custom standard cells the start phase also uses `phase_1`.

Which cells a class may enter is a separate question, decided by the cell's `required_class` ([§8](#8-cells-cellsjson)). Vanilla GIANT, for example, allows only Selene (11) and must be patched ([§12](#12-patching-vanilla-cells-and-classes)) for any other class, even one with `clothing_giant`.

### 7.2 Leg keys

Every unit has [leg variant](#2-glossary) 1 or 2 (random) or 0 (kneeling body, set with `default_leg: 0`). Maps choose sprites per pose with these keys:

| Key | Used for | Read in |
|---|---|---|
| `leg_1` | leg variant 1 | all normal maps, `naked_*`, `carry_base_spr` |
| `leg_2` | leg variant 2 | all normal maps, `naked_*`, `carry_base_spr` |
| `leg_0` | leg variant 0 (kneeling) | `clothing_standard`, `clothing_tent`, `naked_*`, `carry_base_spr`, **not** `clothing_big` |
| `leg_any` | fallback when the unit's pose key is missing | all normal maps and `naked_*` |

Without the pose key and `leg_any`, GNX finds no clothes and falls back to the game's own code, which has no sprites for a modded class.

### 7.3 clothing_standard

| Key | What it means | Type | Default |
|---|---|---|---|
| `phase_1` | Idle sprites | object | required |
| `phase_2` | Loop sprites (also ejaculation) | object | required |
| `phase_N.leg_1` / `leg_2` / `leg_0` / `leg_any` | One entry per leg variant ([7.2](#72-leg-keys)) | object | — |
| `phase_N.cape` | Sprite for the cape layer (type 11) | sprite or -1 | `-1` |
| `max_row` | Special classes only ([§16](#16-special-classes-and-monster-sprite-overrides)) | number | — |

A leg entry has `hair` (3 hair variants per cell row), `head` (with face), `breast` (upper body clothing), `leg` and `leg_part` (a separate piece such as a skirt hem), each sprite or -1, default `-1`.

There is **no `hand` key** here: GNX ignores it and draws the class's `hand_color`. Standard strips hold every standard cell pose: 90 frames for idle, 225 for loop ([5.5](#55-how-frames-are-arranged-in-a-strip)).

### 7.4 clothing_big

Used in big cells. Its three phases have **different names**, and the leg keys hold sprites directly instead of objects:

```json
{
  "name": "Witch",
  "clothing_big": {
    "start": { "head": "gnx:big_start_head", "breast": "gnx:big_start_breast", "leg_1": "gnx:big_start_leg_1", "leg_2": "gnx:big_start_leg_2" },
    "idle": { "head": "gnx:big_idle_head", "breast": "gnx:big_idle_breast", "leg_1": "gnx:big_idle_leg_1", "leg_2": "gnx:big_idle_leg_2" },
    "loop": { "head": "gnx:big_loop_head", "breast": "gnx:big_loop_breast", "leg_any": "gnx:big_loop_leg" }
  }
}
```

| Key | What it means | Type | Default |
|---|---|---|---|
| `start`, `idle`, `loop` | Phases 0, 1 and 2 (loop also for ejaculation) | object | — |
| `<phase>.head`, `.breast`, `.hair` | Head, upper body clothing, optional hair | sprite or -1 | `-1` |
| `<phase>.leg_1`, `leg_2`, `leg_any` | Leg clothing for pose 1, pose 2 or any pose | sprite or -1 | — |

- `leg_0` is **not read** here; kneeling units use `leg_any`.
- There is no `leg_part`, `cape` or `hand` key; the hand uses `hand_color`.
- Without `clothing_big`, or without the needed phase, GNX falls back to the game's own code.

### 7.5 clothing_tent

Used in tentacle cells. Same shape as `clothing_standard`, with `phase_1` (idle), `phase_2` (loop and ejaculation) and `phase_4` (birth); example in [7.9](#79-complete-example-normal-class). Leg entries have `hair`, `head`, `breast`, `hand`, `leg` and `leg_part` (sprite or -1, default -1). The per-leg **`hand`** replaces the class's `hand_color`, which tentacle cells ignore. Tentacle cells use class sprites only when the class has a `clothing_tent`.

### 7.6 clothing_giant

Used only in the vanilla GIANT cell (`h_type` 37). It always uses the special-class table format, for normal and special classes alike, and no `start`/`idle`/`loop`:

```json
{
  "name": "Witch",
  "clothing_giant": {
    "phase_1": {
      "spr_array": [-1, "gnx:giant_idle_head", "gnx:giant_idle_breast", "gnx:giant_idle_hand", "gnx:giant_idle_leg_a", "gnx:giant_idle_leg_b", -1],
      "spr_c_array": [-1, -1, "gnx:giant_idle_breast_c", "gnx:giant_idle_hand_c", "gnx:giant_idle_leg_a_c", "gnx:giant_idle_leg_b_c"]
    },
    "phase_2": {
      "spr_array": [-1, "gnx:giant_loop_head", "gnx:giant_loop_breast", "gnx:giant_loop_hand", "gnx:giant_loop_leg_a", "gnx:giant_loop_leg_b", -1],
      "spr_c_array": [-1, -1, "gnx:giant_loop_breast_c", "gnx:giant_loop_hand_c", "gnx:giant_loop_leg_a_c", "gnx:giant_loop_leg_b_c"]
    }
  }
}
```

- Phase keys are `phase_0`, `phase_1`, `phase_2` and `phase_4`; GIANT uses 1 (idle), 2 (loop, also ejaculation) and 4 (birth), never 0.
- `spr_array` is the full body and `spr_c_array` the clothes, slot by slot ([7.7](#77-special-class-tables-spr_array-and-spr_c_array)). There is no base body, so draw the complete body.
- GIANT draws one frame per animation frame (idle 2, loop 5, birth 2), with no cell rows and no skin tones. Slots `[4]` and `[5]` are the two legs, which the cell mirrors; `[6]` goes on the cape layer. Hair and head overlay (`spr_c_array` `[0]`, `[1]`) are not drawn. Vanilla Selene's tables follow this layout.
- Without `clothing_giant`, GNX uses `clothing_standard` and the standard base body, but GIANT draws only the first frames of those strips, so the class looks wrong.
- A **special** class with `clothing_giant` but without the phase the cell asks for gets no new sprites for it; there is no fallback to `clothing_standard`.
- `clothing_giant` does not let the class into GIANT: patch the cell's `required_class` ([§12](#12-patching-vanilla-cells-and-classes)).

### 7.7 Special-class tables: spr_array and spr_c_array

Special classes (`"is_special": true`, [§16](#16-special-classes-and-monster-sprite-overrides)) have no base body. Each phase of `clothing_standard`, `clothing_big` and `clothing_tent` is a table of the full body (`spr_array`) and the clothes (`spr_c_array`), with these phase keys:

| Map | Phase keys for special classes |
|---|---|
| `clothing_standard` | `phase_1`, `phase_2` |
| `clothing_big` | `phase_0` (start), `phase_1` (idle), `phase_2` (loop), not `start`/`idle`/`loop` |
| `clothing_tent` | `phase_1`, `phase_2`, `phase_4` |
| `clothing_giant` | `phase_0`, `phase_1`, `phase_2`, `phase_4` (all classes) |

Each list position ("slot") is one body part:

| Slot | `spr_array` (body) | `spr_c_array` (clothes) | Cell layer type |
|---|---|---|---|
| `[0]` | not used | hair | drawn with the head (10) |
| `[1]` | head | head overlay | 10 |
| `[2]` | breast | breast clothes | 6 |
| `[3]` | hand | hand clothes | 7 |
| `[4]` | leg | leg clothes | 8 |
| `[5]` | leg part | leg part clothes | 9 |
| `[6]` | cape / extra | read only as a variant list ([7.7a](#77a-clothing-variants)); a single sprite here is ignored | 11 |

Write all 7 entries in `spr_array` and at least 6 in `spr_c_array`, with `-1` for unused slots. `spr_c_array[6]` is read only as a variant list ([7.7a](#77a-clothing-variants)); a single sprite there is ignored. A shorter list is filled up with `-1`, so the missing slots draw nothing (cells with a cape layer, M.PRESS 1, DISPLAY and GIANT, read slot `[6]`).

There is no leg choice in these tables: a special class has one fixed body per phase. Use `default_leg` to fix its pose elsewhere, for example on the ogre carry.

### 7.7a Clothing variants

New in GNX 1.5.2. A slot of `spr_c_array` can be a **list** instead of one sprite: the first entry is the clothing as before, the others are variants of it. Each variant is an ordinary key of `sprites`.

```json
{
  "phase_2": {
    "spr_array": [-1, "gnx:loop_head", "gnx:loop_breast", "gnx:hand", "gnx:loop_leg", "gnx:loop_legp", -1],
    "spr_c_array": [
      -1,
      "gnx:loop_head",
      ["gnx:loop_breast_c", "gnx:loop_breast_c_maid", "gnx:loop_breast_c_bikini"],
      "gnx:hand_c",
      ["gnx:loop_leg_c", "gnx:loop_leg_c_maid"],
      "gnx:loop_legp_c",
      -1
    ]
  }
}
```

- **The cell's clothing button** (the round buttons in the cell's window) goes clothing → variant 1 → variant 2 → … → no clothing → clothing. Without lists it stays the game's on/off. A button showing a variant has a colour of its own: blue, pink, green, gold, then blue again. White is the clothing, the darker look no clothing, as before.
- **Which slots go with which button.** The breast `[2]`, the hand `[3]` and the leg `[4]` have buttons. The leg part `[5]` goes with the leg. The cape `[6]` and the head overlay `[1]` go with the breast; the head has no button of its own, so a hat goes with the top. The hair `[0]` has no variants. For the cape the list's first entry is the cape of the clothing state, in place of `spr_array[6]`.
- **How many steps:** the most variants among the slots of one button. A shorter list shows its first entry, the clothing, for the variants it lacks; `-1` in a list means no clothing in that slot in that variant (the cape gone with the bikini top: `["gnx:loop_cape", -1, "gnx:loop_cape"]`).
- **Where:** every table with `spr_c_array`: the special classes' `clothing_*` phases with `by_class` and `by_mon_type`, `class_map` entries and their leg entries ([10.5](#105-class_map)), `fixed`, and `extend` ([12.4a](#124a-adding-your-classes-to-another-mods-cell-extend)). Not the normal classes' named tables (`head`, `breast`, `leg_1`, ...).
- **The choice belongs to the cell**, like its clothing buttons: it is saved with the cell, starts at the clothing when the cell is built, and a captive who comes in wears what the cell's buttons show. Only the cell shows variants; the prison, the carry and the icons show the clothing. Give every phase the same lists: a phase without the chosen variant shows the clothing (the button turns white) and the next click goes on from the clothing; back in a phase that has the variant, it shows again. A phase that keeps the art on screen (a GIANT phase without its own `clothing_giant` table) keeps its variants as well.
- **A variant strip has the layout of the strip it replaces:** the phase's frames per row, the same rows, and for a normal class the 3 skin blocks, because it is drawn with the same frame number. The frame rule ([22.5](#225-the-frame-rule-for-every-mod-cell)) checks variants like any strip.
- A list in `spr_array` is a mod error; its first entry is used. GNX 1.5.1 draws a slot with a list without clothes.

### 7.8 naked_standard, naked_big, naked_tent

A normal class is drawn as the shared vanilla bare body plus its clothes. The `naked_*` maps replace that bare body for your class only, for example for another skin colour, a tail or a different body shape. They apply only to normal classes, and only when the matching clothing map is used for that phase.

```json
{
  "name": "Witch",
  "naked_standard": {
    "hand": "gnx:naked_hand",
    "phase_1": {
      "leg_1": { "head": "gnx:naked_idle_head", "breast": "gnx:naked_idle_breast", "leg": "gnx:naked_idle_leg_1", "leg_part": "gnx:naked_idle_legp" }
    },
    "phase_2": {
      "leg_1": { "head": "gnx:naked_loop_head", "breast": "gnx:naked_loop_breast", "leg": "gnx:naked_loop_leg_1", "leg_part": "gnx:naked_loop_legp" }
    }
  },
  "naked_big": {
    "hand": "gnx:naked_hand",
    "idle": {
      "head": "gnx:naked_big_idle_head",
      "breast": "gnx:naked_big_idle_breast",
      "leg_1": "gnx:naked_big_idle_leg_1",
      "leg_0": { "head": "gnx:naked_big_idle_head_kneel", "breast": "gnx:naked_big_idle_breast_kneel", "leg": "gnx:naked_big_idle_leg_kneel" }
    }
  }
}
```

| Map | Structure |
|---|---|
| `naked_standard` | `hand` + `phase_1`, `phase_2`; leg entries `leg_1`/`leg_2`/`leg_0`/`leg_any` with `head`, `breast`, `leg`, `leg_part`. |
| `naked_tent` | Like `naked_standard`, with `phase_1`, `phase_2`, `phase_4`. |
| `naked_big` | `hand` + `start`, `idle`, `loop`, each with `head`, `breast` and leg sprites `leg_1`/`leg_2`/`leg_any`, plus an optional `leg_0` **object** (`head`, `breast`, `leg`) for kneeling units. |

- Each sprite replaces the matching vanilla base body sprite and needs its frame layout. Anything left out, or failing to load, stays vanilla.
- `hand` replaces the bare hand in all phases; like the base hand it needs 6 frames (3 skins × open/closed).

### 7.9 Complete example: normal class

The Witch with all three maps for normal cells. With `default_leg: 1` only `leg_1` or `leg_any` is needed. Sprites are declared as in [§6](#6-classes-classesjson) and left out here.

```json
{
  "name": "Witch",
  "has_hair": false,
  "default_leg": 1,
  "hand_color": "gnx:hand",
  "clothing_standard": {
    "phase_1": {
      "leg_any": { "head": "gnx:idle_head", "breast": "gnx:idle_breast", "leg": "gnx:idle_leg_1", "leg_part": "gnx:idle_legp" }
    },
    "phase_2": {
      "leg_any": { "head": "gnx:loop_head", "breast": "gnx:loop_breast", "leg": "gnx:loop_leg_1", "leg_part": "gnx:loop_legp" }
    }
  },
  "clothing_big": {
    "start": { "head": "gnx:big_start_head", "breast": "gnx:big_start_breast", "leg_any": "gnx:big_start_leg" },
    "idle": { "head": "gnx:big_idle_head", "breast": "gnx:big_idle_breast", "leg_any": "gnx:big_idle_leg" },
    "loop": { "head": "gnx:big_loop_head", "breast": "gnx:big_loop_breast", "leg_any": "gnx:big_loop_leg" }
  },
  "clothing_tent": {
    "phase_1": {
      "leg_any": { "head": "gnx:tent_idle_head", "breast": "gnx:tent_idle_breast", "hand": "gnx:tent_hand", "leg": "gnx:tent_idle_leg", "leg_part": "gnx:tent_idle_legp" }
    },
    "phase_2": {
      "leg_any": { "head": "gnx:tent_loop_head", "breast": "gnx:tent_loop_breast", "hand": "gnx:tent_hand", "leg": "gnx:tent_loop_leg", "leg_part": "gnx:tent_loop_legp" }
    },
    "phase_4": {
      "leg_any": { "head": "gnx:tent_birth_head", "breast": "gnx:tent_birth_breast", "hand": "gnx:tent_hand", "leg": "gnx:tent_birth_leg", "leg_part": "gnx:tent_birth_legp" }
    }
  }
}
```

Standard cells get idle and loop clothes for any leg variant, with the hand from `hand_color`. Big cells get start, idle and loop clothes, with plain sprites as leg keys. Tentacle cells get idle, loop and birth clothes, each with its own `hand`.

### 7.10 Complete example: special class

The special example class "Queen". Every phase is a full-body table; `clothing_tent` follows the same pattern with `phase_1`, `phase_2` and `phase_4`.

```json
{
  "name": "Queen",
  "is_special": true,
  "has_hair": false,
  "clothing_standard": {
    "phase_1": {
      "spr_array": [-1, "gnx:q_idle_head", "gnx:q_idle_breast", "gnx:q_hand", "gnx:q_idle_leg", "gnx:q_idle_legp", -1],
      "spr_c_array": [-1, -1, "gnx:q_idle_breast_c", "gnx:q_hand_c", "gnx:q_idle_leg_c", "gnx:q_idle_legp_c"]
    },
    "phase_2": {
      "spr_array": [-1, "gnx:q_loop_head", "gnx:q_loop_breast", "gnx:q_hand", "gnx:q_loop_leg", "gnx:q_loop_legp", -1],
      "spr_c_array": [-1, -1, "gnx:q_loop_breast_c", "gnx:q_hand_c", "gnx:q_loop_leg_c", "gnx:q_loop_legp_c"]
    }
  },
  "clothing_big": {
    "phase_0": {
      "spr_array": [-1, "gnx:q_big_start_head", "gnx:q_big_start_breast", "gnx:q_hand", "gnx:q_big_start_leg", -1, -1],
      "spr_c_array": [-1, -1, "gnx:q_big_start_breast_c", "gnx:q_hand_c", "gnx:q_big_start_leg_c", -1]
    },
    "phase_1": {
      "spr_array": [-1, "gnx:q_big_idle_head", "gnx:q_big_idle_breast", "gnx:q_hand", "gnx:q_big_idle_leg", -1, -1],
      "spr_c_array": [-1, -1, "gnx:q_big_idle_breast_c", "gnx:q_hand_c", "gnx:q_big_idle_leg_c", -1]
    },
    "phase_2": {
      "spr_array": [-1, "gnx:q_big_loop_head", "gnx:q_big_loop_breast", "gnx:q_hand", "gnx:q_big_loop_leg", -1, -1],
      "spr_c_array": [-1, -1, "gnx:q_big_loop_breast_c", "gnx:q_hand_c", "gnx:q_big_loop_leg_c", -1]
    }
  }
}
```

- `"is_special": true` switches all maps to the table format. With one skin tone her strips are a third as long as a normal class's (standard idle 30 frames, loop 75; [§16](#16-special-classes-and-monster-sprite-overrides)).
- `clothing_big` uses `phase_0/1/2` instead of `start/idle/loop`.
- The hand (`q_hand`, slot `[3]`) needs only 2 frames (open/closed).

> **When** `clothing_standard` lacks `phase_1` or `phase_2`, the game hits an error as soon as the class enters a standard cell: GNX reads both without checking.

> **When** `clothing_standard` or `clothing_big` has a `hand` key, it is ignored. Use `hand_color` there, and the per-leg `hand` only in `clothing_tent`.

> **When** a normal class uses `spr_array` tables, or a special class uses `start`/`idle`/`loop`, it gets no sprites: the two kinds of class use different formats under the same map names.

---

## 8. Cells (cells.json)

**In short:** a cell is one room slot in your dungeon. The player builds it from the build menu, puts a captive in it, and monsters come to it for a scene. `cells.json` (named by the `cells` key in [manifest.json](#4-manifestjson)) is a list of cell objects. Each object adds a new cell or, if its ID already exists, patches that cell ([§12](#12-patching-vanilla-cells-and-classes)).

A cell entry has four big parts:

- top-level keys: name, build menu tab, price, payout (this section);
- `physical`: how the cell behaves: scripts, layers, effects ([§9](#9-the-physical-block-how-a-cell-behaves));
- `human_spr` and `mon_spr`: how the captive and the monsters are drawn ([§10](#10-cell-sprites-human_spr-and-monster_art));
- `sprites`: the cell's own sprite list ([§5](#5-sprites)).

### 8.1 Minimal example: the ALTAR cell

A standard-size breeding cell that reuses the vanilla WALL 1 body pose, with its own back wall and goblin sprites. Every key the loader requires is present.

```json
[
  {
    "name": "ALTAR",
    "category": "breed",
    "mon_types": [0],
    "price": 200,
    "spawn_info": { "coin": 2, "mood": 1, "coin_mul": false, "mood_mul": false },
    "physical": {
      "allow_preg": true,
      "max_mon_num": 1,
      "anal": -1,
      "slot_dirt_init": 0,
      "character_row": 0,
      "layers": [
        [12, "spr_dirt_wall", false, -1, false],
        [0, "gnx:altar_back", false, -1],
        [2, "spr_slot_wall_1_handc", true, -1],
        [5, "spr_slot_wall_1_extra", false, -1],
        [7, -1, false, -1, false],
        [8, -1, false, -1, false]
      ],
      "scr_idle": "scr_slot_h_state_idle",
      "scr_h": ["scr_slot_h_base_start", "scr_slot_h_base_wait", "scr_slot_h_base_sloop", "scr_slot_h_base_floop", "scr_slot_h_base_wait", "scr_slot_h_base_ej", "scr_slot_h_base_wait"],
      "scr_draw": "scr_draw_slot_gnx",
      "hand_x": [17, 6],
      "hand_y": [-42, -40],
      "hand_xscale": [1, 1],
      "hand_angle": [90, 0],
      "hand_frames": {
        "frame_1": [1],
        "frame_2": [2, 3],
        "frame_3": [2, 3]
      },
      "sp_spr": "spr_sp_v_start",
      "sq_x": 22,
      "sq_y": [-31, -30],
      "sp_x": 22,
      "sp_y": [-28, -33],
      "sp_anim_x": 0,
      "sp_anim_y": -1
    },
    "human_spr": { "mode": "base+class", "base_body": "standard" },
    "mon_spr": {
      "start": {
        "body": {
          "leg_any": { "alpha": "gnx:gob_altar_start", "line": "gnx:gob_altar_start_line" }
        },
        "hand": "gnx:gob_altar_start_hand",
        "hand_xscale": "random"
      },
      "loop": {
        "body": {
          "leg_any": { "alpha": "gnx:gob_altar_loop", "line": "gnx:gob_altar_loop_line" }
        },
        "hand": { "leg_any": "gnx:gob_altar_loop_hand" }
      }
    },
    "sprites": {
      "altar_back": { "strip": "strips/spr_slot_altar_back.png", "frames": 1, "origin_from": "spr_slot_wall_1_back" },
      "gob_altar_start": { "strip": "strips/spr_h_goblin_altar_start_alpha.png", "frames": 2, "origin_from": "spr_h_goblin_body_start_v1_alpha" },
      "gob_altar_start_line": { "strip": "strips/spr_h_goblin_altar_start_line.png", "frames": 2, "origin_from": "spr_h_goblin_body_start_v1_line" },
      "gob_altar_start_hand": { "strip": "strips/spr_h_goblin_altar_start_hand.png", "frames": 2, "origin_from": "spr_h_goblin_hand_start_alpha" },
      "gob_altar_loop": { "strip": "strips/spr_h_goblin_altar_loop_alpha.png", "frames": 5, "origin_from": "spr_h_goblin_body_loop_v1_alpha" },
      "gob_altar_loop_line": { "strip": "strips/spr_h_goblin_altar_loop_line.png", "frames": 5, "origin_from": "spr_h_goblin_body_loop_v1_line" },
      "gob_altar_loop_hand": { "strip": "strips/spr_h_goblin_altar_loop_hand.png", "frames": 5, "origin_from": "spr_h_goblin_hand_loop_v1_alpha" }
    }
  }
]
```

**What this example does**

- There is no `h_type` (ID number); GNX makes one from `"my_mod.ALTAR"` ([8.3](#83-h_type-the-cells-id)). Other files refer to the cell by that text (folder + `.` + `name`, case-sensitive). Since 1.5.2 the manifest's `mod_id` or `name` also works in place of the folder.
- `"category": "breed"` puts it in the standard breeding tab, as a standard-size (45 px) cell ([8.4](#84-category-build-menu-tab-and-cell-size)).
- `"mon_types": [0]`: only goblins come ([8.5](#85-mon_types-which-monsters-come)). `"price": 200` is the cell price; built through NEW → CUSTOM it costs 300 with the standard slot ([8.4](#84-category-build-menu-tab-and-cell-size)). `spawn_info` is the gold and mood paid when a scene ends ([8.6](#86-spawn_info-gold-and-mood)).
- `physical` is copied from vanilla WALL 1, except the back wall layer `"gnx:altar_back"` ([§9](#9-the-physical-block-how-a-cell-behaves)). Like WALL 1, its body layers draw only the captive's legs (type 8) and hands (type 7); a pose that also shows the head or breast needs layers 10 and 6 ([9.4](#94-layers-what-gets-drawn)).
- `human_spr` with `base+class` draws the captive like a vanilla cell: the vanilla base body plus the class's clothing, in the WALL 1 pose because `character_row` is 0 ([§10](#10-cell-sprites-human_spr-and-monster_art)).
- `mon_spr` replaces the goblin's sprites: `start` is the first animation, `loop` the main one, and `leg_any` means "for every captive leg variant". A plain sprite name such as `"gnx:gob_altar_start_hand"` is a fill sprite with no outline ([Appendix C](#appendix-c-old-monster-keys)). Since 1.5.2 the same is written with `monster_art` ([10.8](#108-monster_art-monster-sprites-in-a-cell)).
- `sprites` declares every `gnx:` sprite of the cell (`origin_from`: [5.3](#53-the-origin)). The start strips have 2 frames (the idle animation length) and the loop strips 5.

### 8.2 Top-level fields

| Key | What it means | Type | Default |
|-----|---------------|------|---------|
| `h_type` | The cell's ID number. Leave it out ([8.3](#83-h_type-the-cells-id)). | number | hash of `"<folder>.<name>"` (100–9999) |
| `name` | Name in the build menu and second half of the ref `"my_mod.ALTAR"`. Vanilla names are uppercase. | text | required in practice: refs, the hash ID and the menu text use it (a cell without it still loads) |
| `category` | Build menu tab, and with it the cell size ([8.4](#84-category-build-menu-tab-and-cell-size)). | text | required |
| `locked` | `true` = registered but not in the build menu until the quest side effect `unlock_cell` (QUESTS_SCHEMA.md). | true/false | `false` |
| `mon_types` | Monster types the cell calls in ([8.5](#85-mon_types-which-monsters-come)). | list | goblins and hobgoblins |
| `slot_type` | Leave it out and set `base_body` in `human_spr`. It does not set the cell size. Only when `base_body` is left out, GNX reads `2` as `"big"` and `3` as `"tent"` ([10.1](#101-human_spr-the-three-modes)); `1`, the number of the vanilla big cells, does not mean big here. | number | `0` |
| `price` | Build cost in gold. | number | `100` |
| `item_price` | Items the build costs on top of the gold, such as a raid drop ([8.8](#88-item_price-items-a-build-costs)). New after 1.6. | list | none |
| `code_text` | Short code on the cell's blueprint item (vanilla WALL 1: `"A"`). | text | `-1` (none) |
| `spawn_info` | Gold and mood paid when a scene ends ([8.6](#86-spawn_info-gold-and-mood)). | object | `-1` (no payout); give it to any cell with a scene |
| `physical` | How the cell behaves ([§9](#9-the-physical-block-how-a-cell-behaves)). | object | required |
| `human_spr` | How the captive is drawn ([§10](#10-cell-sprites-human_spr-and-monster_art)). | object | `base+class` with `base_body` from `category` |
| `monster_art` | Monster sprites in this cell: goblins, hobgoblins and ogres, with places and anal scenes ([10.8](#108-monster_art-monster-sprites-in-a-cell)). New in 1.5.2; wins over the old `mon_spr` keys. | object | none (vanilla sprites) |
| `mon_spr` | Old key: goblin sprites in this cell ([Appendix C](#appendix-c-old-monster-keys)). | object | none (vanilla sprites) |
| `mon_spr_hob`, `mon_spr_ogr` | Old keys: hobgoblin and ogre sprites. | object | none (falls back to `mon_spr`) |
| `mon_spr_p0` … `mon_spr_ogr_p2` | Old keys: sprites for one [placement](#2-glossary) only ([§11](#11-multi-monster-cells)). | object | none |
| `sfx_type` | Sound set ([§18](#18-sounds-soundsjson)). | text | none |
| `tent_spr`, `milk_spr`, `infant_spr`, `band_spr` | Tentacle, milk overlay, newborn and floor band of an underground cell ([§24](#24-underground-cells), new in 1.5). | object or sprite | GNX parts |
| `sprites` | The cell's sprite list ([§5](#5-sprites)). `wall` and `wall_2` are drawn automatically ([8.7](#87-sprites-and-the-wall-key)). | object | none |
| `triggers` | What the cell does when something happens: a scene starts, a monster leaves ([§29](#29-cell-triggers-reacting-to-events)). New in 1.5.6. | object | none |

### 8.3 h_type: the cell's ID

Vanilla cells use 1–42 (0, 16, 26 and 35 are not cells; [Appendix A](#appendix-a-vanilla-ids-and-cell-list)).

**Leave `h_type` out.** GNX then makes a hash ID (100–9999) from `"<folder>.<name>"` ([3.4](#34-duplicate-ids)); renaming either changes it. The log shows the result: `[GNX] cell OK: h=<id> name=ALTAR cat=breed`.

If you do write `h_type`:

- Write a plain whole number: `"h_type": 500`. A number in quotes (`"500"`) is read as that number (new in GNX 1.5.2; it stops GNX 1.5.1); other text, a negative number or a fraction is a mod error and the cell gets its hash ID.
- Use 100 or higher. 43–99 registers, but custom monster sprites for vanilla captives (class ID below 14) and the `mon_positions` strip rows ([§11](#11-multi-monster-cells)) need 100+.
- An ID that already exists makes the entry a patch, not a new cell ([§12](#12-patching-vanilla-cells-and-classes)).

### 8.4 category: build menu tab and cell size

`category` decides the build menu tab and, with it, the size of the cell that gets built; `slot_type` has no effect on this. Modded cells do not appear in these tabs, though: they are all listed under **NEW → CUSTOM**, where `category` decides only the size.

| `category` | Build menu tab | Cell size | Vanilla cells in this tab |
|------------|----------------|-----------|---------------------------|
| `breed` | standard breeding | standard, 45 px | WALL 1–4, M.PRESS 1, PRONE, RIDE 1 |
| `utility` | standard utility | standard, 45 px | BIRTH 1–2, MILK 1, DISPLAY, DRINK |
| `pleasure` | standard pleasure | standard, 45 px | TITFUCK, ORAL, FOREPLAY |
| `b_breed` | big breeding | big, 77 px | G.BANG 1–3, M.PRESS 2, BEHIND, RIDE 2 |
| `b_utility` | big utility | big, 77 px | TRANSFER, PATROL, CLONE |
| `b_other` | big other | big, 77 px | DAIRY, GIANT, CHAINS, L/F/S/R.SHRINE |
| `t_breed` | tentacle breeding | tentacle, 45 px | T.WALL 1–3, BIND 1–2 |
| `t_utility` | tentacle utility | tentacle, 45 px | CLEAN, MILK 2, RECOVER |
| `xl_breed` | XL breeding | XL, 150 px | none |
| `ug_breed` | none, NEW → CUSTOM only | big, 77 px, with a pit below the floor line ([§24](#24-underground-cells), new in 1.5); standard or XL with `ug_size` ([24.8](#248-standard-and-xl-pits-ug_size)) | none |

**Blueprint colour.** A modded cell's blueprint takes the colour of its `category`, as in the base game: blue for `breed`, `utility` and `pleasure`, red for `b_breed`, `b_utility`, `xl_breed` and `ug_breed`, green for `t_breed` and `t_utility`, and the special print for `b_other` (new in 1.6.1; before, every modded cell showed the shrine marble).

**The CUSTOM list.** A pillar's NEW menu gets a sixth entry, **CUSTOM**, once at least one modded cell (`h_type` above 42) is unlocked.

- It lists every unlocked modded cell: standard, big, tentacle, XL, then underground. XL cells are left out when the floor has no room for a 150 px slot.
- One click builds a slot of the right size next to the pillar with the cell in it, for the slot price (CELL 100, BIG CELL 300, TENTACLE 150, XL CELL 500; an underground cell takes a big slot) plus the cell's `price` and its `item_price` ([8.8](#88-item_price-items-a-build-costs)). The `cell_built` quest hooks fire as for a normal build.
- The normal lists show vanilla cells only; newly unlocked modded cells mark CUSTOM as new.

- The menu of an existing empty slot (BREED / UTILITY / …) also ends with CUSTOM when a modded cell fits that slot's size, and puts the cell into that slot for its `price` only (new in 1.5).

> **When** `category` has an unknown value (it is case-sensitive, so `"Breed"` is unknown), the cell is registered but never appears in a build menu, and a quest `unlock_cell` on it logs `[GNX-WARN] unlock: cell h=<id> is not in any build category - skipped`.

### 8.5 mon_types: which monsters come

`mon_types` lists the monster types the cell calls in: `0` goblin, `1` hobgoblin, `2` tentacle, `3` ogre, or the name of a custom monster type from a `monsters.json` ([28](#28-custom-monster-types-monstersjson)), such as `[0, "wolf"]`. Each call picks one type from the list at random; without the key, goblins and hobgoblins come.

- A custom type is written by name, never by number: `4` is a mod error. A name that no installed mod declares is left out with a warning (a map mod's type can still arrive later, [28.6](#286-maps-and-village)). The names work in `mon_placements` too.
- `mon_types` also filters your custom monster sprites: a type not in the list never gets this cell's `mon_spr` sprites, and `monster_art` for it is a mod error.
- With `mon_placements` ([§11](#11-multi-monster-cells)) the placements decide which types come. `mon_types` is then only the sprite filter, so it must still list every type used in the placements.
- In the vanilla cells 4, 17–24 and 36–39 the game itself decides which monsters come; a patched `mon_types` only filters the sprites there.

### 8.6 spawn_info: gold and mood

`spawn_info` is the payout the player gets each time a scene ends normally (after the ejaculation step, when the monsters leave). It is also shown in the build menu and the cell's window. Write all four keys: a missing `coin` or `mood` counts as 0, a missing `coin_mul` or `mood_mul` as `false`. A `spawn_info` that is not an object is a mod error and is left out.

```json
{
  "spawn_info": { "coin": 2, "mood": 1, "coin_mul": true, "mood_mul": false }
}
```

| Key | What it means | Type | Default |
|-----|---------------|------|---------|
| `coin` | Base gold value, not the gold amount itself (see the formula). Vanilla uses 0–3 (0.5 also occurs). | number | `0` |
| `mood` | Base mood value. Vanilla uses 0.5–3. | number | `0` |
| `coin_mul` | `true` = gold grows with the captive's level. | true/false | `false` |
| `mood_mul` | `true` = mood grows with the captive's level. | true/false | `false` |

How the payout is computed (`L` = the captive's level, counted up to 5; `true` = 1, `false` = 0):

- **Gold** = (B + 2 × `coin`) × (1 + L × `coin_mul`) × mood bonus, rounded down. B is 1 when `coin` is above 0, otherwise 0. The mood bonus is ×1.2 at a mood bar of 75–94, ×1.4 at 95 or more, otherwise ×1.
- **Mood bar change** = `mood` × 0.125 × (1 + L × `mood_mul`), on a bar from 0 to 100.

**Worked example.** The example above, a level 3 captive, mood bar at 80:

- Gold = (1 + 2 × 2) × (1 + 3 × 1) × 1.2 = 5 × 4 × 1.2 = **24 gold**.
- Mood = 1 × 0.125 × (1 + 3 × 0) = **+0.125**.
- With `"coin": 0` the cell pays **no gold**.

Tentacle cells pay too, with the same formula, at the end of each tentacle scene.

> **When** a cell with a scene has no `spawn_info`, it pays no gold or mood at the end of its scenes, and the log says `[GNX-WARN] cell <h_type> has no spawn_info: no gold or mood at the end of its scenes` (before 1.5 the game stopped with an error). Underground cells get a default ([24.1](#241-what-gnx-fills-in)). Cells without monsters do not need it.

#### Classes that pay more or less in some cells: cell_bonus

New in GNX 1.5.6. A class key that changes what a captive of this class pays at the end of a scene in the cells it lists, for example a girl whose favourite cell is DRINK:

```json
{
  "name": "Hathor",
  "class_id": 8,
  "override": true,
  "cell_bonus": [
    { "cells": [11], "gold": 0.5, "mood": 0.25 },
    { "cells": ["HOT TUB", "other_mod.SPA"], "mood": 1 },
    { "cells": [1, 2], "gold": -0.5 }
  ]
}
```

| Key | Meaning | Type | Default |
|-----|---------|------|---------|
| `cells` | The cells: a vanilla h_type number (DRINK is 11), a cell of this mod by name, or `"folder.NAME"` for another mod's cell. One cell or a list. | number, text or list | required |
| `gold` | Added to the cell's gold, as a fraction of it: `0.5` = +50 %, `1` = twice, `-0.5` = half, `-1` = none. | number | `0` |
| `mood` | The same for mood. | number | `0` |

- The fraction applies to the payout of [8.6](#86-spawn_info-gold-and-mood) before the mood bar rate; gold is rounded down as usual. Entries naming the same cell add up. A payout never turns negative: `-1` or lower means none.
- Only the payout changes: a negative value does not keep monsters from bringing her to that cell.
- Vanilla classes take it through an `override` ([6.2](#62-override-changing-an-existing-class)); an `override` with `cell_bonus` replaces the earlier list, one without keeps it.
- A cell that no loaded mod or the game has, or an entry without `cells`, is a mod error and is skipped: `[GNX] ERROR: Mod 'my_mod' class Hathor: cell_bonus: cell 'HOT TUB' is not a cell of the game or of any loaded mod; skipped`.

### 8.7 sprites and the wall key

`sprites` is the cell's own sprite list, in the format of [§5](#5-sprites); references work as in [5.4](#54-gnx-references-and-vanilla-sprite-names).

`sprite_variants` next to it changes the art of its keys while conditions hold, such as another wall on one map (new in 1.6.1, [5.10](#510-art-that-changes-during-play-conditions-and-sprite_variants)).

One key is special: `wall`. `scr_draw_slot_gnx` draws it first, under all layers, as the cell's back wall, using the frame of the cell's random background variant (picked when the cell is built). It can replace a type 0 background layer.

**A second wall** (new in 1.5). A mod cell can also give `wall_2`:

```json
{
  "sprites": {
    "wall": { "strip": "strips/spr_slot_altar_wall_1.png", "frames": 1, "origin_from": "spr_slot_wall_1_back" },
    "wall_2": { "strip": "strips/spr_slot_altar_wall_2.png", "frames": 1, "origin_from": "spr_slot_wall_1_back" }
  }
}
```

- The swap button of the cell's window then switches between the two walls, like the two backgrounds of the vanilla tentacle cells, without an unlock. The choice is saved per cell.
- With two walls, and in underground cells, the wall replaces the plain cell background, so no vanilla background shows through.
- `wall_2` works only in mod cells. A patch of a vanilla cell ignores it: `[GNX-WARN] mod 'my_mod': sprites.wall_2 works only for mod cells, not vanilla cell h=<N>; ignored`

> **When** a layer shows nothing, check the log line `[GNX] cell sprites h=<id>: [0]=… [1]=…`: it lists the resolved sprite of every layer, and `-1` there means a broken name.

### 8.8 item_price: items a build costs

`item_price` makes a cell cost items as well as gold: a trophy from a raid, cow bells, milk. New after 1.6.

```json
{
  "name": "MINOTAUR_CELL",
  "price": 500,
  "item_price": [
    { "item": "Minotaur", "num": 1 },
    { "item": 4, "lvl": 2, "num": 3, "refund": 0 }
  ]
}
```

| Key | What it means | Type | Default |
|-----|---------------|------|---------|
| `item` | A mod item by name ([25.1](#251-items)): `"Minotaur"` in your own mod, `"other_mod.Minotaur"` from another; or a vanilla item number: `2` COW BELL, `3` HELL ORB, `4` MILK. | text or number | required |
| `num` | How many the build takes, 1 or more. | whole number | required |
| `lvl` | MILK only: the grade, 0–4. Without it, any grade counts. | whole number | any grade |
| `refund` | How many come back when the cell is sold, 0 up to `num`. | whole number | `num` (all of them) |

- **Building.** The build button needs the gold *and* every item. When something is missing, nothing is taken and the build does not happen. Gold and items are taken on the same click.
- **The price tag** lists the gold (left out when `price` is 0) and then each item as `+ <num> <icon>`. A missing item shows `have/need` in dark text, such as `0/1`.
- **Milk.** A MILK entry without `lvl` takes the lowest grades first. Entries with a `lvl` are taken before it, so `{ "item": 4, "lvl": 2, "num": 2 }` together with `{ "item": 4, "num": 3 }` needs five MILK, two of them of grade 2.
- **Selling.** The cell remembers what it took (saved with the game). Selling it gives back `refund` of each item, shown as floating item icons over the cell; milk comes back at the grades that were paid, highest first. Items of a mod that is no longer loaded are not given back.
- **COPY DOWN** takes the items of every cell it copies, in one go, and refuses with `Not enough items to copy this floor: <item> have/need, ...` when they are short. With FREE COPY on, it takes no items, as it takes no gold. Each copied cell remembers its own items.
- Works on a patch of a vanilla cell too ([12.2](#122-what-a-patch-changes)): the vanilla WALL 1 can cost a mod item.
- Blueprints and other vanilla items that do not stack cannot be a price.

> **When** an entry is wrong, the cell still loads, but its build button stays locked and the tag shows `?` for that entry, with a mod error: an unknown item name, a vanilla number other than 2–4, a missing `item` or `num`, or `item_price` that is not a list. Smaller mistakes are mod errors that leave the entry usable: an item listed twice (its counts are added up), `lvl` on an item that is not MILK (ignored), and a `lvl` or `refund` out of range (cut to the nearest allowed value).

---

## 9. The physical block: how a cell behaves

**In short:** `physical` controls what the cell does: which scripts run the scene, which picture layers it draws and in which order, where the captive's hands and fluid effects go, who may enter, and how many monsters come. Most keys are required, so the easiest start is to copy a vanilla cell's values (the ALTAR in [§8](#8-cells-cellsjson) copies WALL 1).

```json
{
  "physical": {
    "allow_preg": true,
    "max_mon_num": 1,
    "anal": -1,
    "slot_dirt_init": 0,
    "character_row": 0,
    "layers": [
      [12, "spr_dirt_wall", false, -1, false],
      [0, "gnx:altar_back", false, -1],
      [2, "spr_slot_wall_1_handc", true, -1],
      [5, "spr_slot_wall_1_extra", false, -1],
      [7, -1, false, -1, false],
      [8, -1, false, -1, false]
    ],
    "scr_idle": "scr_slot_h_state_idle",
    "scr_h": ["scr_slot_h_base_start", "scr_slot_h_base_wait", "scr_slot_h_base_sloop", "scr_slot_h_base_floop", "scr_slot_h_base_wait", "scr_slot_h_base_ej", "scr_slot_h_base_wait"],
    "scr_draw": "scr_draw_slot_gnx",
    "hand_x": [17, 6],
    "hand_y": [-42, -40],
    "hand_xscale": [1, 1],
    "hand_angle": [90, 0],
    "hand_frames": {
      "frame_1": [1],
      "frame_2": [2, 3],
      "frame_3": [2, 3]
    },
    "sp_spr": "spr_sp_v_start",
    "sq_x": 22,
    "sq_y": [-31, -30],
    "sp_x": 22,
    "sp_y": [-28, -33],
    "sp_anim_x": 0,
    "sp_anim_y": -1,
    "required_class": ["my_mod.Witch", 0],
    "sign_y_base": -84
  }
}
```

This is the `physical` block of vanilla WALL 1 with the ALTAR's back wall (`gnx:altar_back`), explained key by key in 9.1–9.8. Two optional keys are added: `required_class` lets only the Witch and the peasant (class 0) in ([9.9](#99-optional-keys)), and `sign_y_base` sets the height of a sign layer; this cell has none, so it only shows an optional key.

### 9.1 Required keys

Every new cell needs these keys. If `category`, `physical` or one of these keys is missing, GNX skips the cell and reports it in the `Mod loading problem(s)` box, for example `[GNX] ERROR: Mod 'my_mod': cell 'ALTAR' physical is missing: sq_x sq_y - cell skipped`. `layers` is not checked this way: a missing `layers` is not a mod error but a GameMaker Code Error while the mods load, which stops the game. A patch ([§12](#12-patching-vanilla-cells-and-classes)) needs none of them.

| Key | What it means | Type | Default |
|-----|---------------|------|---------|
| `allow_preg` | Captives can get pregnant in this cell. | true/false | required |
| `max_mon_num` | Monsters in the cell at once; `0` for cells without monsters, more than 1: [§11](#11-multi-monster-cells). | number | required |
| `anal` | `-1` = never; `false`/`true` = rolled ([9.2](#92-anal)). | `-1` or true/false | required |
| `slot_dirt_init` | Dirt level when built: `0` = clean, `-1` = never gets dirty. | number | required |
| `layers` | Picture layers, drawn in list order ([9.4](#94-layers-what-gets-drawn)). | list | required |
| `scr_idle` | Script that runs while no scene is playing. | text | required |
| `scr_h` | Scripts for the scene steps ([9.5](#95-scr_idle-and-scr_h-the-scene-scripts)). | list | required |
| `scr_draw` | Draw script; use `"scr_draw_slot_gnx"`. | text | required |
| `hand_x`, `hand_y`, `hand_xscale`, `hand_angle` | Hand position, mirroring and angle per hand pose; `[]` if the cell never draws hands ([9.7](#97-hands-hand_x-hand_y-hand_xscale-hand_angle-hand_frames)). | list | required |
| `sq_x`, `sp_x` | X position of the squirt and splash effects; `-1` turns the effect off. Per monster placement: `place_fx` ([11.5](#115-independent-places)). | number | required |
| `sq_y`, `sp_y` | Y positions as `[normal, anal]`; a 1-entry list is used for both. | list | required |
| `sp_anim_x`, `sp_anim_y` | How far the splash moves per animation frame. | number | required |

Optional keys with defaults: `character_row` (0), `sp_spr` (-1), `hand_frames` (none), and everything in [9.9](#99-optional-keys) and [9.10](#910-advanced-vanilla-pattern-fields).

An underground cell (`ug_breed`) needs none of these keys: GNX fills them in ([24.1](#241-what-gnx-fills-in)).

### 9.2 anal

`anal` decides whether a scene can be an anal scene.

- `-1`: never. Most vanilla cells use this.
- `false` or `true` on **standard and XL cells** (both behave the same): GNX rolls every time a monster enters, by the captive's pregnancy counter `preg_c` (pregnancies left, [§14](#14-pregnancy-and-birth)): about 66 % when `preg_c` is below 1 (a 60 % roll, then 15 %), otherwise 15 %. `-1` (unlimited) also counts as below 1. Being pregnant right now does not matter.
- On **big and tentacle cells** there is no roll: `true` = always anal, `false` = never.

An anal scene:

- causes no pregnancy; the pregnancy chance for later scenes rises instead;
- uses the second entry of `sq_y` and `sp_y`;
- in a `base+class` cell with custom goblin sprites, gives a vanilla captive (class ID below 14) the **vanilla** goblin sprites instead of your `mon_spr`, which match the vanilla poses that cell reuses. `fixed` and `class_map` cells keep your `mon_spr`. Hobgoblin sprites are not affected.

If your cell has no anal scenes, use `-1`, not `false`: `false` is rolled like `true`.

Vanilla uses `false` only on WALL 1–4.

### 9.3 character_row

`character_row` picks the strip row (cell pose) this cell uses. Frame = (row × skins + skin) × frames per row + current frame, with `skins` 3 in base+class and class_map mode, 1 in fixed mode ([5.5](#55-how-frames-are-arranged-in-a-strip)).

- **base+class:** the shared vanilla base body strips and the class clothing strips are used, and their rows are the vanilla cells. For standard cells the row is the vanilla cell ID minus 1: WALL 1 = 0, WALL 2 = 1, TITFUCK = 2, ORAL = 5, WALL 3 = 6, WALL 4 = 7, M.PRESS 1 = 8, PRONE = 12, RIDE 1 = 13, FOREPLAY = 14. So `character_row` chooses which vanilla pose your cell reuses; copy that cell's `layers` too, so the right body parts are drawn.
- **fixed and class_map:** the strips are yours. Use row 0 unless they have more rows.

Monster strips use the same row (monster frame = row × frames per row + current frame), so your `mon_spr` strips need frames in that row. With `mon_positions` ([§11](#11-multi-monster-cells)) the monster row is the placement number instead.

> **When** `character_row` is above 0, a one-row monster strip may still show the right frames, because frame numbers past the end of a strip wrap around. The safe choice is `character_row: 0` for cells with their own art.

### 9.4 layers: what gets drawn

`layers` is a list; each entry is one picture layer:

```json
{
  "layers": [
    [0, "gnx:altar_back", false, -1],
    [7, -1, false, -1, false]
  ]
}
```

| Position | What it means | Type |
|----------|---------------|------|
| `[0]` | Layer type (table below). | number |
| `[1]` | Sprite: `"gnx:<key>"`, a vanilla name, or `-1`. Body layers (types 6–11) take `-1`; the game fills them from the captive's sprite tables. | sprite or -1 |
| `[2]` | MOD-window flag. `true` = the layer gets a row in the cell's MOD window (opened by clicking a built cell), where the player can change it; `-2` = always drawn, never listed; `false` = neither. | true/false or -2 |
| `[3]` | Always `-1`; the game uses it for the clothing overlay at runtime. Any other number is drawn as a sprite. | -1 |
| `[4]` | Optional "replace" flag: `true` = when a clothing overlay is shown, draw only the overlay, not the body under it. | true/false |

The loader keeps only the first five positions.

**Layer types**

| Type | Draws | Notes |
|------|-------|-------|
| 0 | Background or extra picture | A multi-frame sprite animates with the scene; a one-frame sprite is drawn as is. Use `false` at `[2]`. |
| 1 | Sign | Drawn at height `sign_y_base`. With `[2] = true` the player can put it left or right, or hide it. |
| 2 | Hand pose overlay (player choice) | Starts as "none". With `[2] = true` the player picks one of its frames in the MOD window; the frame number picks the `hand_x`/`hand_y`/… entry and turns on the hands (type 7). |
| 3 | Leg pose overlay (player choice) | Like type 2; a choice turns on the leg part (type 9). |
| 5 | Extra picture | Frame 0 while the cell is empty, frame 1 with a captive (a one-frame sprite always shows its frame). |
| 6 | Breast | Body layer, `spr_array[2]`. |
| 7 | Hands | Body layer, `spr_array[3]`, drawn twice (mirrored) at `hand_x`/`hand_y`, only when an earlier type 2 layer has a pose chosen or this layer has `-2` at `[2]`. |
| 8 | Legs | Body layer, `spr_array[4]`. The monster's `touch` and `enter` overlays are drawn here. |
| 9 | Leg part | Body layer, `spr_array[5]`, only when an earlier type 3 layer has a pose chosen, or with `-2` at `[2]`. |
| 10 | Head and hair | Body layer, `spr_array[1]`; hair from `spr_c_array[0]`. |
| 11 | Cape or extra body part | Body layer, `spr_array[6]`. |
| 12 | Dirt | Drawn only while the cell is dirty. Frame = dirt level − 1, so it needs 3 frames. |
| 14 | A monster | `[14, placement]`, two positions only: the monster in that placement (from 0) is drawn here, between the layers before and after it. New in 1.6.1, see below. |

`spr_array` is the captive's sprite table for the current phase ([§10](#10-cell-sprites-human_spr-and-monster_art)). Types 6, 7 and 8 get a clothing on/off switch in the MOD window when a captive enters. Vanilla types 4, 13 and 14 (special MOD-window controls) are not drawn by `scr_draw_slot_gnx`.

**Monsters among the layers (new in 1.6.1).** Monsters are normally drawn over the whole cell, and in a cell with several monsters the first one in is on top. A `[14, placement]` entry draws the monster of that placement at its place in the list instead, so a monster can stand behind the captive and another in front:

```json
"layers": [
  [0, "gnx:room_back", false, -1],
  [14, 1],
  [8, -1, false, -1, false],
  [6, -1, false, -1, false],
  [10, -1, false, -1, false],
  [14, 0]
]
```

**What this example does:** the monster in placement 1 is drawn after the background and before the captive (behind her), the one in placement 0 after her head (in front of her and of the other monster).

- A placement with no `14` entry is drawn as before, over the cell. Its mood bubble always stays in front.
- Only while the monster is inside the cell: on its way in or out it is drawn as usual.
- Only cells drawn by `scr_draw_slot_gnx` read type 14. A vanilla cell takes it through a patch that sets `physical.scr_draw` to `scr_draw_slot_gnx` with its own `layers` ([§12](#12-patching-vanilla-cells-and-classes)). The vanilla cells keep their own fixed order: G.BANG 3, BEHIND and RIDE 2 already draw the ogre behind the captive, M.PRESS 2 in front.
- `[14]` without a placement is a mod error and is ignored.

**Player options in the MOD window.** A cell can let the player choose a hand pose, a leg pose and clothing on or off, in the MOD window a click on the built cell opens:

```json
{
  "physical": {
    "layers": [
      [2, "gnx:hand_pose", true, -1],
      [3, "gnx:leg_pose", true, -1],
      [8, -1, false, -1, false],
      [9, -1, false, -1, false],
      [6, -1, false, -1, false],
      [7, -1, false, -1, false],
      [10, -1, false, -1, false]
    ],
    "hand_x": [10, 12],
    "hand_y": [-40, -42],
    "hand_xscale": [1, 1],
    "hand_angle": [0, 0]
  }
}
```

These keys go into the cell's `physical` block, next to its other keys.

- **Hand pose / leg pose:** a type 2 or 3 layer with `true` at `[2]` gets a row with arrows; each frame of its sprite is one pose, and the first choice turns on the hands (type 7) or the leg part (type 9). Give `hand_x` / `hand_y` / `hand_xscale` / `hand_angle` one entry per hand pose.
- **Clothing on/off:** the breast (6), hands (7) and legs (8) get a switch when the captive's sprite table has a clothing overlay for that layer: in `fixed` and `class_map` tables the matching `spr_c_array` entry (index 2 breast, 3 hands, 4 legs), in `base+class` cells the class's clothing. No overlay, no switch.

The rows appear only for what the cell can show, in this order: hand pose, leg pose, breast, hands, legs. Vanilla's PATROL has no such options, because the game has no clothed art for a carried captive.

**HOME** (new in 1.5.6): a cell with a captive in it, where breeding is allowed, gets a HOME row. On, the cell becomes her home: after a birth, milking or RECOVER, TRANSFER carries her back to it instead of the nearest free cell, when it is free, on her floor and within the TRANSFER's reach (otherwise she goes where she would have gone). A cell is the home of one captive (a cell with several captives: one per seat, [11.6](#116-several-captives-physicalprisoners)); choosing it for another takes it from the first. The home is saved with her. Dragging her by hand does not change it.

**LOOP** (new in 1.5.6): every cell whose scene has `scr_slot_h_base_sloop` (most breed and pleasure cells, vanilla ones too) gets a LOOP row at the bottom of its window. While it is on, the monster stays after its ejaculation and the scene plays its loop again; each round pays and can make her pregnant, as [`scene_repeat`](#99-optional-keys) does. Off, the monster leaves after the round it is in. The switch is saved with the cell. A breed-and-birth cell ([9.5](#95-scr_idle-and-scr_h-the-scene-scripts)) gives birth only once LOOP is off and the monster has left.

**Draw order.** The first entry is at the back, the last in front. Before the layers, the game draws the plain cell background and then the `wall` sprite, if any ([8.7](#87-sprites-and-the-wall-key)).

**Auto-added layers.** For `fixed` and `class_map` cells ([§10](#10-cell-sprites-human_spr-and-monster_art)), GNX appends any missing layer of type 10, 6, 7, 8 or 9 at the **end** of the list, in front of everything. base+class cells get nothing added: without your body layers the captive is not drawn. To control the order, list all body layers yourself.

> **When** layers are set up, these rules apply:
> - Type 2 must come before type 7, and type 3 before type 9, because the hands and the leg part check the earlier choice.
> - Layers of type 6–10 need all five positions (`[type, -1, false, -1, false]`); a four-entry body layer can cause an error when clothing is drawn.
> - A type 2 or 3 layer with `false` at `[2]` never gets a choice, so the hands (or leg part) never show. Use `true`.
> - Auto-added type 7 and 9 layers have `false` at `[2]`, so in a fixed cell without a type 2 layer the `spr_array[3]` hands never show. Add `[7, -1, -2, -1, false]` to always draw them (with `hand_x[0]` etc.).

### 9.5 scr_idle and scr_h: the scene scripts

`scr_idle` runs while the cell waits, and calls monsters to it. `scr_h` lists the scene scripts, one per step: the scene starts at the first entry, and each script moves to the next when done. The ejaculation script ends the scene: the monsters leave, the payout happens, and the cell returns to `scr_idle`.

Most vanilla breeding cells use the 7-entry list from the example: start (the monster gets in position), pause, slow loop, fast loop, pause, ejaculation (the scene ends), and a pause that is normally not reached. Other lengths work. Vanilla FOREPLAY skips the start: `["scr_slot_h_base_sloop", "scr_slot_h_base_floop", "scr_slot_h_base_wait", "scr_slot_h_base_ej", "scr_slot_h_base_wait"]`.

| Script | Used for | Vanilla cells using it |
|--------|----------|------------------------|
| `scr_slot_h_state_idle` | idle (`scr_idle`) | most breeding cells |
| `scr_slot_h_base_start` | start; the captive keeps her idle animation, sped up | WALL 1–4, M.PRESS 1, PRONE, RIDE 1, TITFUCK, ORAL |
| `scr_slot_h_big_start` | start; the captive switches to her start ([phase](#2-glossary) 0) sprites | M.PRESS 2, BEHIND, RIDE 2 |
| `scr_slot_h_base_wait`, `_sloop`, `_floop`, `_ej` | pause, slow loop, fast loop, ejaculation | most breeding cells |
| `scr_slot_h_base_ej_2` | shorter ejaculation | TITFUCK |
| `scr_slot_h_gnx_places` | the whole scene of a cell with independent places, as its only `scr_h` entry ([11.5](#115-independent-places), new in 1.5) | none |

Other vanilla scripts (G.BANG, CHAINS, DAIRY, GIANT, birth and milk cells) are written for their own cells; check how the vanilla cell uses one before reusing it. The tentacle scripts make a cell that runs on its own: [9.11](#911-self-running-cells-the-tentacle-scripts).

**Breed and give birth in one cell** (new in 1.5.4): put `"scr_slot_h_giant_birth", "scr_slot_h_giant_birth_ej"` after the base list, as the vanilla GIANT cell does, and set `allow_preg` to true. The scene still ends at the ejaculation; when the monster leaves a pregnant captive, the cell goes on to `scr_slot_h_giant_birth` instead of idling, plays the birth (her [phase](#2-glossary) 4 sprites) and returns to idle. Example: `["scr_slot_h_base_start", "scr_slot_h_base_wait", "scr_slot_h_base_sloop", "scr_slot_h_base_floop", "scr_slot_h_base_wait", "scr_slot_h_base_ej", "scr_slot_h_base_wait", "scr_slot_h_giant_birth", "scr_slot_h_giant_birth_ej"]`. Only the GIANT cell has an infant picture; in other cells the birth plays without one. Do not put the birth scripts before the ejaculation: the monster is still in the cell and the scene never ends.

Since 1.5.6 the birth in such a cell can be longer and have its own art (the vanilla GIANT cell is unchanged):

- `frames.birth` ([22.1](#221-physicalframes)) gives the labour strips (`phase_4`) their own frame count, and `birth_rounds` (1 to 99, default 3) how many times the labour plays.
- A `human_spr` table `phase_birth_ej` (fixed, or in a class_map entry) is the captive's art after the labour. It plays once, with `frames.birth_ej` frames (default: the `frames.birth` count), at one frame per second; the newborn comes out when its last frame is done. Without the table the birth ends as in vanilla.

```json
"physical": {
  "scr_h": ["scr_slot_h_base_start", "scr_slot_h_base_wait", "scr_slot_h_base_sloop", "scr_slot_h_base_floop", "scr_slot_h_base_wait", "scr_slot_h_base_ej", "scr_slot_h_base_wait", "scr_slot_h_giant_birth", "scr_slot_h_giant_birth_ej"],
  "frames": { "birth": 4, "birth_ej": 3 },
  "birth_rounds": 2
}
```

With `"phase_4"` and `"phase_birth_ej"` tables in `human_spr`, she plays her 4 labour frames twice, then her 3 birth frames once, and the newborn comes out.

> **When** a cell where monsters come (`scr_idle` other than `scr_slot_h_tent_idle` or `scr_slot_h_gnx_ug_idle`) lists `scr_slot_h_tent_birth`, `scr_slot_h_tent_birth_ej`, `scr_slot_h_gnx_ug_birth` or `scr_slot_h_gnx_ug_milk`, it is a mod error when the game starts: `Cell '<name>': scr_slot_h_tent_birth only works with scr_idle scr_slot_h_tent_idle or scr_slot_h_gnx_ug_idle; for monsters and birth in one cell use scr_slot_h_giant_birth and scr_slot_h_giant_birth_ej`. Those scripts wait for a scene without monsters, so the monster stays stuck or the birth never comes. The cell still loads; use the GIANT birth scripts instead.

Since 1.5 the base scripts above also play the cell's own frame counts and timing ([§22](#22-scene-timing-frame-counts-start-ej-and-loop-strips)), and they and the tentacle scripts play intermissions ([§23](#23-intermissions)). Underground cells have their own scripts, `scr_slot_h_gnx_ug_*`, which GNX fills in ([§24](#24-underground-cells)).

> **When** a script name is wrong (names are case-sensitive), it is a mod error when the game starts: `script '<name>' does not exist in this game or GNX version (misspelled, or from a newer GNX?); the cell skips that step`. The cell then skips that step of its scene and idles. GNX 1.5.2 and older only logged `[GNX] WARNING: script not found: <name>`, and the game stopped with "Trying to execute non-existing script" when the cell reached that step.
>
> **When** a fixed-mode cell uses `scr_slot_h_big_start`, it needs a `phase_0` entry in `human_spr` ([§10](#10-cell-sprites-human_spr-and-monster_art)). `scr_slot_h_base_start` never switches to phase 0.

### 9.6 scr_draw

Use `"scr_draw_slot_gnx"`: it draws the `wall` sprite, the layers and the splash effect. Vanilla draw scripts handle cell-specific extras and do not draw `wall`. A wrong name logs `[GNX] WARNING: script not found: <name>` and causes an error when the cell is drawn.

### 9.7 Hands: hand_x, hand_y, hand_xscale, hand_angle, hand_frames

These keys place the **captive's** hands (layer type 7); the monster's hand is part of `monster_art` ([10.8](#108-monster_art-monster-sprites-in-a-cell)) or of the old `mon_spr` ([Appendix C](#appendix-c-old-monster-keys)).

Each list has **one entry per frame of the type 2 hand pose overlay**: pose N chosen by the player uses entry N; with `-2` at `[2]` of the type 7 layer, entry 0. Vanilla WALL 1 has 2 entries, WALL 2 has 3, RIDE 1 none.

| Key | What it means | Type | Default |
|-----|---------------|------|---------|
| `hand_x` | Pixels from the cell's left edge. | list | required |
| `hand_y` | Pixels from the cell's floor line; negative = up. | list | required |
| `hand_xscale` | `1` = normal, `-1` = flipped. | list | required |
| `hand_angle` | Rotation in degrees. | list | required |
| `hand_frames` | Body frames that switch the hand to its second frame, per phase. | object | none |

Each hand is drawn twice: at `hand_x`, and mirrored at the same distance from the cell's right edge.

**hand_frames** keys are phases: `frame_1` idle (also the start of standard cells), `frame_2` loop, `frame_3` ejaculation, `frame_4` tentacle birth. Each lists body animation frames during which the hand shows its next frame (for example a closed hand); otherwise it shows its first frame. Vanilla T.WALL 1/2 use `"frame_4": [1]`. Since 1.5 there are also `frame_0` for the start of underground cells and `frame_<name>` for an intermission, such as `frame_loop_ej` ([§23](#23-intermissions)).

### 9.8 Fluid effects: sp_spr, sq_*, sp_*

Positions are pixels from the cell's bottom-left corner: x to the right, negative y up.

| Key | What it means | Type | Default |
|-----|---------------|------|---------|
| `sq_x` | X of the squirt particles during the loops; `-1` = no squirt. | number | required |
| `sq_y` | Y as `[normal, anal]`. | list | required |
| `sp_spr` | Splash sprite that stays after the scene (vanilla: `"spr_sp_v_start"`). | sprite or -1 | `-1` |
| `sp_x` | X of the splash and its drips; `-1` = no splash. | number | required |
| `sp_y` | Y as `[normal, anal]`. | list | required |
| `sp_anim_x`, `sp_anim_y` | Pixels the splash moves per body animation frame, to follow the body. | number | required |
| `fx_floor` | Pixels below the floor line where the squirt drops and drips land; negative = above it. New in 1.5. | number | 0 (underground cells: pit depth − 4) |

`sq_y` and `sp_y` must be lists even with one value (`[-30]`), which is then used for both cases. With a splash (`sp_x` not -1), set `sp_spr` too. In a cell with several captives these positions go into each seat ([11.6](#116-several-captives-physicalprisoners)).

### 9.9 Optional keys

| Key | What it means | Type | Default |
|-----|---------------|------|---------|
| `character_row` | Strip row of the cell's pose ([9.3](#93-character_row)). | number | `0` |
| `required_class` | Which classes may be put in the cell (below). | number, text or list | anyone |
| `slot_range` | Effect radius in cells; on a breeding cell only a range indicator in the MOD window (vanilla CLEAN, TRANSFER, PATROL and shrines use it with own scripts). | number | `-1` (none) |
| `range_draw_func` | Script drawing that indicator, only with `slot_range`: `"scr_draw_mod_range"` (default look) or `"scr_draw_l_shrine_range"`. | text | default indicator |
| `scr_unoccupy` | Script run when the captive leaves. `"scr_gnx_unoccupy_log"` only logs `[GNX] scr_gnx_unoccupy_log slot h=<id>`. | text | none |
| `sign_y_base` | Height of the type 1 sign, in pixels from the floor line (vanilla −84 to −92); without it the sign sits at the floor line. | number | none |
| `sign_y_jitter` | Random extra height (−jitter to +jitter) picked when built; only with `sign_y_base`. | number | `2` |
| `mon_placements`, `mon_positions` | Multi-monster settings ([§11](#11-multi-monster-cells)). | list | none |
| `transfer` | `false` = the hobgoblins of a TRANSFER cell take no captive out of this cell and bring none in (below). New in 1.5. | true/false | `true` (underground cells `false`) |
| `frames`, `start_loops`, `ej_start`, `ej_hold`, `ej_holds`, `loop_scale` | The cell's own frame counts and scene timing ([§22](#22-scene-timing-frame-counts-start-ej-and-loop-strips)). New in 1.5. | object, number or list | vanilla |
| `intermissions` | Short extra phases between the main phases ([§23](#23-intermissions)). New in 1.5. | object | none |
| `underground`, `underground_gap`, `speed`, `milk_items`, `milk_interval`, `birth_rounds`, `birth_rest`, `infant_*` | Underground cells ([§24](#24-underground-cells)). New in 1.5. `birth_rounds` also works in cells on the GIANT birth scripts ([9.5](#95-scr_idle-and-scr_h-the-scene-scripts)) since 1.5.6. | number or object | see §24 |
| `scene_repeat` | Rounds one monster plays before it leaves: after each ejaculation the round pays its gold and mood and rolls the pregnancy as a finished scene does, the monster stays and the scene goes back to its first `scr_slot_h_base_sloop` step. A number or `[min, max]` (picked once per scene), 1 to 20. Only scenes with `scr_slot_h_base_sloop` and `scr_slot_h_base_ej` or `_ej_2`; not with independent places. A patch can add it to a vanilla cell ([§12](#12-patching-vanilla-cells-and-classes)). New in 1.5.6. | number or list | `1` |
| `remove_spent` | `true` = a spent captive (no pregnancy left, not pregnant) leaves the game when a scene ends in this cell; the cell is left empty (below). New in 1.5.6. | true/false | `false` |
| `remove_bosses` | With `remove_spent`: `true` = bosses (Lilith, Hathor, Nyx, Selene, Morrigan, Bastet, the Princess) and `is_special` classes are removed too. New in 1.5.6. | true/false | `false` |
| `monsters_join`, `join_preg` | Monsters join the scene of a cell on the tentacle scripts ([9.11](#911-self-running-cells-the-tentacle-scripts)). New in 1.5.6. | true/false, text | `false`, `"tentacle"` |

**required_class** limits who can be placed in the cell: a class ID (`"required_class": 0`), a class ref `"<folder>.<class name>"` (`"required_class": "my_mod.Witch"`), or a list of both (`["my_mod.Witch", 0]`).

Refs are case-sensitive and work for any mod ([3.3](#33-load-order)). A ref that is not found logs `[GNX-WARN] cell h=<id> required_class ref '<ref>' not found. Check: folder name + class name must match exactly (case-sensitive).`, and the self-test reports `[GNX-TEST] FAIL  T84 bad required_class: …`. That entry matches nobody: a single unresolved ref lets **nobody** in, while in a list only that entry fails.

On big cells, `required_class` replaces the vanilla class locks of DAIRY (Hathor), GIANT (Selene), CHAINS (Morrigan) and L.SHRINE (Lilith). A class with `only_listed_cells: true` ([§6](#6-classes-classesjson)) enters only cells whose `required_class` lists it.

> **When** a cell is a tentacle cell (`t_breed`, `t_utility`), `required_class` is **not checked**: every class can be placed there, except `only_listed_cells` classes the cell does not list.

**TRANSFER and modded classes.** After birth or milking, or in a TRANSFER cell, vanilla sends Lilith, Morrigan and Hathor to their own cells (L.SHRINE 39, CHAINS 38, DAIRY 36). A modded class (ID ≥ 14) treats every cell whose `required_class` lists it as its own: GNX tries a free one in range first, otherwise a regular cell (still subject to `required_class` and `only_listed_cells`).

**remove_spent** gives population control: in a cell with `"remove_spent": true`, a captive who can no longer get pregnant leaves the game at the end of a scene, instead of staying or being swapped by the frog shrine. She does not go back to the prison and is gone for good. Bosses and special classes stay unless the cell also has `"remove_bosses": true`. It works in any cell with an ending scene, vanilla cells too through a patch ([§12](#12-patching-vanilla-cells-and-classes)): `[ { "h_type": 1, "physical": { "remove_spent": true } } ]`. Each removal writes `[GNX] remove_spent: cell h=<id> removed a spent captive (class <id>)` to the log.

A cell with `"transfer": false`, which every underground cell has by default, is left alone both ways: TRANSFER hobgoblins carry no captive out of it and none into it, also not as her own cell (new in 1.5). The player can still move captives by hand.

### 9.10 Advanced vanilla-pattern fields

Starting values some vanilla cells need. Only the matching vanilla scripts read them; with the GNX draw script and standard scene scripts most do nothing.

| Key | What it does | Type | Vanilla cells using it |
|-----|--------------|------|------------------------|
| `bar_glow_rep` | Glow repeat count for the captive's progress bar. | number | RECOVER (`0`) |
| `milk_step` | Starting milking step counter. | number | MILK 1 (`0`) |
| `milk_num` | Starting milk counter. | number | MILK 2 (`0`) |
| `drink_num` | Starting drink counter. | number | DRINK (`0`) |
| `mon_index` | Only its length is used: a zero-filled list of that length. | list | DRINK (`[0, 0]`) |
| `blink_spr` | Captive blink sprite; only the DAIRY draw script uses it. | sprite | DAIRY (`spr_cow_blink`) |
| `anim_struct_overrides` | Extra animation values set when built; `char_state` is also applied when a captive enters. | object | DAIRY, TRANSFER, PATROL |
| `visual` | Turns on the "visual" display mode used by vanilla scripts. | true/false | TRANSFER, PATROL (`true`) |
| `slot_front` | Sprite in front of the cell, drawn only by the vanilla tentacle draw script, not `scr_draw_slot_gnx`. | sprite or -1 | T.WALL 1–3, MILK 2, RECOVER |
| `sp_place_init` | `true` = start an empty list of splash places. | true/false | G.BANG 1, CHAINS |
| `set_timer` | Starting value of a timer used by vanilla scripts. | number | G.BANG 1–3, CHAINS (`0`) |
| `slot_h` | `false` = no captive can be put in the cell. | true/false | S/F/R.SHRINE, CLEAN, CLONE (`false`) |
| `scr_slot_step` | Script run every step while the cell is **empty**; a captive entering replaces it, and it is cleared when she leaves. Use only with `slot_h: false`. | text | R.SHRINE, CLEAN, CLONE |
| `scr_slot_base` | Extra script run every step next to `scr_idle`/`scr_h`, not replacing them. | text | L.SHRINE (`scr_slot_h_lilith_idle`) |
| `candle_index` | Starting candle frame, used only by L.SHRINE scripts. | number | L.SHRINE (`0`) |
| `clone_wait` | Starting clone timer. | number | CLONE (`0`) |
| `extra_spawn_part` | `true` = one extra particle switch. A mod cell on the tentacle scripts no longer needs it to survive a load in its fast loop (since 1.6). | true/false | T.WALL 1–3, BIND 1–2 |
| `dirt_fix_inc` | `true` = while the cell exists, dirt no longer lowers mood. Selling the cell gives it back (since 1.6.1; before, a mod cell kept the effect until the game was reloaded). | true/false | L.SHRINE |
| `death_fix_inc` | `true` = while the cell exists, fewer monsters die of hunger (the hunger deaths are halved). Selling the cell gives it back (since 1.6.1). | true/false | S.SHRINE |
| `del_item_type` | When built, removes the first inventory item of this type. | number | DAIRY (`2`) |

> **When** `scr_slot_step` or `scr_slot_base` has a typo, nothing warns; the script simply never runs.

#### Shrine food and DRINK cells (new in 1.6.1)

Two top-level cells.json keys (beside `name`, not in `physical`) give a mod cell what R.SHRINE and DRINK do:

| Key | What it does | Type |
|-----|--------------|------|
| `food_every` | `{"frames": 3000, "amount": 9}`: while the cell is built, it gives `amount` food every `frames` frames of game time (at least 60), with the game's food popup, as R.SHRINE does. It works with or without a captive. A negative `amount` takes food, never below 0. | object |
| `like` | `"DRINK"`: the game's drink code treats the cell as a DRINK cell: goblins leaving a cell up to 3 slots away come to drink, each one gives food half the time when it leaves (more for a higher-level captive), the captive refills her milk (8 sips) when her class makes milk (Hathor) or she already has milk, TRANSFER carries captives in and out as for DRINK, and other cells do not send their monsters into it. Only standard-size cells (`category` `breed`, `utility` or `pleasure`). | text |

A `like` DRINK cell uses the vanilla drink scripts and its own art:

```json
"like": "DRINK",
"category": "utility",
"physical": {
  "max_mon_num": 2, "drink_num": 0, "mon_index": [0, 0], "slot_range": 3,
  "scr_idle": "scr_slot_drink_idle",
  "scr_h": ["scr_slot_h_drink_loop"],
  "scr_draw": "scr_draw_slot_drink",
  "layers": [[0, "spr_slot_drink_back", false, -1], [2, "spr_slot_drink_handc", true, -1], [7, -1, false, -1, false], [10, -1, -2, -1, false, -1], [6, -1, -2, -1, true], [1, "spr_slot_drink_sign", true, -1]]
}
```

`scr_draw_slot_drink` draws the drinking goblin with the game's own art; with your own art use `scr_draw_slot_gnx` and the drinking monster's art in `monster_art` ([10.9](#109-monster_art-reference)).

> **When** `like` is anything but `"DRINK"`, the cell is not standard size, or its `scr_idle` is not `scr_slot_drink_idle` (the drink code reads what the drink scripts set up), it is a mod error and the key is ignored. `drink_num` and `mon_index` default to the vanilla DRINK's `0` and `[0, 0]`. A `scene_requires` ([29.6](#296-cells-that-use-up-and-make-resources)) also keeps the goblins from coming to drink. The frog shrine (F.SHRINE) and the Lilith shrine's event after a raid have no key: they need their own window and story.

### 9.11 Self-running cells: the tentacle scripts

**In short:** a cell on the game's tentacle scripts runs on its own. Drop a captive in and it plays idle, loop, ejaculation and, when she is pregnant, the birth, with no monster walking in. The vanilla T.WALL 1-3 and BIND 1-2 cells use them.

```json
"scr_idle": "scr_slot_h_tent_idle",
"scr_h": ["scr_slot_h_tent_sloop", "scr_slot_h_tent_floop", "scr_slot_h_tent_ej", "scr_slot_h_tent_birth", "scr_slot_h_tent_birth_ej"]
```

Use the list as it is, in this order: the scripts jump to each other by place (the idle sends a pregnant captive straight to the birth, the ejaculation goes on to the birth only when she got pregnant). Copy the rest of `physical` (layers, `scr_draw`, squirt places) from a vanilla tentacle cell ([Appendix A](#appendix-a-vanilla-ids-and-cell-list)).

| Script | What it does | Captive [phase](#2-glossary) and frames |
|--------|--------------|------------------------------------------|
| `scr_slot_h_tent_idle` (`scr_idle`) | Waits while the captive rests, then starts the scene. Calls no monster. A pregnant captive goes straight to the birth. | 1, 2 frames |
| `scr_slot_h_tent_sloop` | Slow loop, about 6 to 7 seconds. | 2, 5 frames |
| `scr_slot_h_tent_floop` | Fast loop, about 6 to 7 seconds, on the first 4 of the 5 frames. | 2 |
| `scr_slot_h_tent_ej` | Ejaculation: 5 to 7 pulses on frames 2 to 4, then the payout. Rolls the pregnancy: pregnant, she goes on to the birth, else back to idle. | 3 |
| `scr_slot_h_tent_birth` | Starts the birth and places the newborn. | 4, 2 frames |
| `scr_slot_h_tent_birth_ej` | Plays the newborn out, adds the monster to the nest, and returns to idle. | 4 |

- **What is born:** the game's tentacle, or the cell's `tentacle_type` when it has one ([28.10](#2810-tentacle-types)).
- **Timing:** these scripts keep the vanilla frame counts and speeds; `physical.frames` does not change them ([§22](#22-scene-timing-frame-counts-start-ej-and-loop-strips)). Intermissions work ([§23](#23-intermissions)).
- **The newborn picture** is drawn in the vanilla tentacle cells only. In a mod cell the birth plays and the monster is added, with no newborn drawn.
- **A captive who can no longer get pregnant** (her pregnancy count used up) goes back to idle after each ejaculation, as in the vanilla cells, and the frog shrine may swap her ([24.7](#247-effects-transfer-and-the-frog-shrine)).

**Monsters joining the tentacles** (new in 1.5.6): with `"monsters_join": true`, monsters come into the cell while the tentacles are busy and play their own scene next to them, the way [independent places](#115-independent-places) do. The tentacle scene never stops for them.

```json
"physical": {
  "scr_idle": "scr_slot_h_tent_idle",
  "scr_h": ["scr_slot_h_tent_sloop", "scr_slot_h_tent_floop", "scr_slot_h_tent_ej", "scr_slot_h_tent_birth", "scr_slot_h_tent_birth_ej"],
  "allow_preg": true,
  "max_mon_num": 1,
  "mon_placements": [[0]],
  "monsters_join": true,
  "join_preg": "tentacle"
}
```

- **When they come:** about every 4 to 6 seconds one empty placement of `mon_placements` is filled, while the tentacle scene runs: the slow loop, the fast loop and the ejaculation (in an underground pit also its start and the intermissions between). While she rests, gives birth or is milked nobody is called, and the monsters inside leave at once.
- **Each monster** plays start, slow loop, fast loop and ejaculation on its own clock, with the cell's `monster_art` ([10.8](#108-monster_art-monster-sprites-in-a-cell)), then walks out. Leaving pays `spawn_info` and adds dirt as a scene does. Its start strips have the idle count (2), its loop and `ej` strips the loop count (5).
- **The captive** keeps the tentacle scene's pictures, squirts and sounds; a monster's own ejaculation adds its sound and a squirt.
- **`join_preg`** declares which pregnancies can happen here: `"tentacle"` (default) only the tentacle ejaculation, as before; `"monsters"` only a monster leaving (its own species); `"both"` either, the first roll that succeeds.
- **Where the child is born:** the cell's own child (its `tentacle_type`, a pit's tentacle) is born in the cell, with the cell's birth art. A monster's child is never born here: she goes back to idle, stays pregnant, and the tentacles go on with her until the TRANSFER hobgoblins carry her to a BIRTH cell in range (they take her out of a tentacle cell or pit only then), or the player drags her there. Entering stays as in the game: a tentacle cell takes no captive who is already pregnant by a monster.
- **Underground pits** ([§24](#24-underground-cells)) take it too (new in 1.5.6): the tentacles stay in the pit and the monsters come on top, each on its own clock, while the pit's scene and milking go on. Give the pit `mon_types`, `max_mon_num`, `mon_placements` and `monster_art` for the monsters, as any cell.
- Works on the vanilla tentacle cells too, through a patch ([§12](#12-patching-vanilla-cells-and-classes)): `[ { "h_type": 28, "mon_types": [0], "physical": { "monsters_join": true, "max_mon_num": 1, "mon_placements": [[0]] } } ]` lets goblins into BIND 2.

> **When** `monsters_join` is on a cell whose `scr_idle` is neither `scr_slot_h_tent_idle` nor the underground scene, it is a mod error and the key is ignored, except in a cell with several captives, where the monsters join its tentacle seats ([11.6](#116-several-captives-physicalprisoners)). A `join_preg` other than the three words is a mod error and `"tentacle"` is used.


---

## 10. Cell sprites: human_spr and monster_art

**In short:** `human_spr` decides where the captive's sprites come from; `monster_art` (new in 1.5.2) gives the monsters of this cell their own sprites. The `layers` say *where and in which order* body parts are drawn, `human_spr` says *which sprites* fill them. The older keys `mon_spr`, `mon_spr_hob` and `mon_spr_ogr` still work and are described in [Appendix C](#appendix-c-old-monster-keys).

**Which key do I use?**

| You want | Use | Read |
|---|---|---|
| Any re-skin of a game sprite at the same size, in one place or everywhere: outfits, props, backgrounds, a monster's sprite, and the sheets that many monsters share (`spr_mon_icon`, `spr_mon_icon_head`, `spr_infant_ui_head`) | `sprite_replace` in the manifest | [5.9](#59-replacing-game-sprites-sprite_replace) |
| New sprites for the monsters of one cell, at any size or frame count | `monster_art` in the cell | [10.8](#108-monster_art-monster-sprites-in-a-cell) |
| Monster sprites that fit the body of one class | `monster_art` in the class | [16.7](#167-monster_art-by-class-and-for-all-monsters) |
| A new look for all goblins, hobgoblins or ogres, or new walking, standing and carrying sprites, at any size | `monster_art` in the manifest (`world` for walking and standing) | [16.7](#167-monster_art-by-class-and-for-all-monsters), [16.8](#168-world-art-how-monsters-stand-walk-and-carry) |
| More than one loop pose in a cell, picked at random at each loop | `loop_variants` in the cell | [10.11](#1011-loop_variants-other-loop-poses) |
| A mod written before 1.5.2 | the old keys keep working | [Appendix C](#appendix-c-old-monster-keys), [16.4](#164-mon_spr_overrides-how-it-works) to [16.6](#166-override-keys-that-gnx-reads-but-does-not-apply), [16.11](#1611-mon_sprite_swap-replacing-monster-sprites-by-name-old-key) |

### 10.1 human_spr: the three modes

| `mode` | Where the captive's sprites come from | Use it when |
|--------|----------------------------------------|-------------|
| `"base+class"` | Vanilla base body strips plus each class's clothing ([§7](#7-clothing-maps-how-a-class-looks-in-each-cell)), at row `character_row`. | You reuse a vanilla pose. |
| `"fixed"` | One sprite table per phase, written in the cell; the same for every class, with optional per-class exceptions. | Your own pose, same look for everyone. |
| `"class_map"` | A sprite table per class, plus a `default` for all others. | Your own pose, different art per class. |

`human_spr` is optional; without it, or without `mode`, the cell uses `base+class`. Without `base_body`, GNX takes it from `category`: `b_…` (or `slot_type` 2, not 1) gives `"big"`, `t_…` (or `slot_type` 3) gives `"tent"`, all others `"standard"` ([10.7](#107-categories-and-base_body)). With `fixed` or `class_map`, write both keys anyway.

A [phase](#2-glossary) is an animation stage: 0 start, 1 idle, 2 loop, 3 ejaculation (the phase 2 table, unless the cell has a `phase_3` table), 4 tentacle birth. A `fixed` or `class_map` cell can give the ejaculation its own `phase_3` table (below), underground cells too ([§24](#24-underground-cells)), and intermissions have tables of their own, `phase_<name>` ([§23](#23-intermissions)).

### 10.2 base+class

```json
{
  "human_spr": { "mode": "base+class", "base_body": "standard" }
}
```

- The captive is drawn as in a vanilla cell: base body plus the class's `clothing_standard` (or `clothing_big`/`clothing_tent`, by `base_body`).
- `physical.character_row` picks the vanilla pose ([9.3](#93-character_row)). You must list the body layers (types 6–10) yourself.
- `is_special` classes use their own sprite tables instead ([§16](#16-special-classes-and-monster-sprite-overrides)).

### 10.3 fixed

```json
{
  "human_spr": {
    "mode": "fixed",
    "base_body": "standard",
    "phase_1": {
      "spr_array": [-1, "gnx:altar_idle_head", "gnx:altar_idle_breast", -1, "gnx:altar_idle_leg", -1, -1],
      "spr_c_array": ["gnx:altar_idle_hair", -1, "gnx:altar_idle_breast_c", -1, -1, -1, -1]
    },
    "phase_2": {
      "spr_array": [-1, "gnx:altar_loop_head", "gnx:altar_loop_breast", -1, "gnx:altar_loop_leg", -1, -1],
      "spr_c_array": ["gnx:altar_loop_hair", -1, "gnx:altar_loop_breast_c", -1, -1, -1, -1]
    }
  }
}
```

Every class looks the same in this cell. `phase_1` is used while idle (and for the start of a standard cell), `phase_2` for the loops and ejaculation. `spr_array` holds the body sprites (here head, breast, legs), `spr_c_array` the clothing overlays and the hair (here a breast overlay and hair).

| Phase key | Used for | Needed |
|-----|----------|--------|
| `phase_0` | start, only with `base_body: "big"` and `scr_slot_h_big_start` | big cells with `scr_slot_h_big_start` |
| `phase_1` | idle; also the start on non-big cells | always |
| `phase_2` | loops and ejaculation | always |
| `phase_4` | tentacle birth | tentacle cells with a birth step |
| `phase_3` | ejaculation: the captive's own pose for it (`fixed` and `class_map` cells, and underground cells, [§24](#24-underground-cells)). It plays the loop's frames, so its strips need the loop's frame count; without it the ejaculation uses the `phase_2` table. In `class_map`, an entry without `phase_3` keeps the loop art for that class. | no |
| `phase_idle_start`, `phase_start_loop`, `phase_loop_ej`, `phase_ej_birth` | intermissions ([§23](#23-intermissions)) | no |

The positions are the slots of [7.7](#77-special-class-tables-spr_array-and-spr_c_array): `[0]` hair (only in `spr_c_array`, drawn with the captive's hair colour), `[1]` head, `[2]` breast, `[3]` hand, `[4]` leg, `[5]` leg part, `[6]` cape (in `spr_array`; `spr_c_array[6]` is read only as a variant list, [7.7a](#77a-clothing-variants)). Write 7 positions in `spr_array` and at least 6 in `spr_c_array`, with `-1` for "nothing".

**Strip layout.** Fixed mode has no skin colours: one block per row, frame = row × frames per row + frame. The hair strip still has 3 blocks per row, one per hair colour ([§5](#5-sprites)).

> **When** phases or lists are missing:
> - Without `phase_1` or `phase_2` the self-test reports `[GNX-TEST] FAIL  DROUTE h=<id> FIXED_MISSING_PHASE`; in game, the missing phase uses the vanilla sprites for that cell size.
> - A big fixed cell with `scr_slot_h_big_start` but no `phase_0` shows the vanilla big-cell base body during the start.
> - Lists shorter than 7 positions are filled up with `-1`: the missing positions draw nothing.

### 10.4 by_class and by_mon_type (fixed mode only)

Inside a fixed-mode phase, `by_class` gives some classes their own sprites, and inside a `by_class` entry `by_mon_type` can change them again for one monster type.

```json
{
  "phase_2": {
    "spr_array": [-1, "gnx:altar_loop_head", "gnx:altar_loop_breast", -1, "gnx:altar_loop_leg", -1, -1],
    "spr_c_array": ["gnx:altar_loop_hair", -1, -1, -1, -1, -1, -1],
    "by_class": {
      "my_mod.Witch": {
        "spr_array": [-1, "gnx:witch_altar_loop_head", "gnx:witch_altar_loop_breast", -1, "gnx:witch_altar_loop_leg", -1, -1],
        "spr_c_array": [-1, -1, -1, -1, -1, -1, -1],
        "by_mon_type": {
          "1": {
            "spr_array": [-1, "gnx:witch_altar_hob_head", "gnx:witch_altar_hob_breast", -1, "gnx:witch_altar_hob_leg", -1, -1],
            "spr_c_array": [-1, -1, -1, -1, -1, -1, -1]
          }
        }
      }
    }
  }
}
```

Every class uses the phase's own lists except the Witch, who uses her `by_class` entry, or its `by_mon_type` entry when the monster is a hobgoblin (`"1"`). Checks go `by_mon_type` → `by_class` → the phase's lists.

- `by_class` keys: a class ref `"<folder>.<class name>"` or a class ID as text (`"9"` = vanilla Hathor), resolved when the cell loads, so classes of any mod work ([3.3](#33-load-order)). A miss logs `[GNX-WARN] by_class '<ref>' not found. Check: folder name + class name must match exactly (case-sensitive).`
- `by_mon_type` keys: `"0"` goblin, `"1"` hobgoblin, `"2"` tentacle, `"3"` ogre.
- In `class_map` mode `by_mon_type` sits directly in a phase of a class's entry ([10.5](#105-class_map)), without `by_class`.
- Each entry needs a 7-position `spr_array` and a `spr_c_array` with at least 6 positions, as in [10.3](#103-fixed).

> **When** a cell holds several monsters ([§11](#11-multi-monster-cells)), `by_mon_type` looks only at the **first** one.

### 10.5 class_map

```json
{
  "human_spr": {
    "mode": "class_map",
    "base_body": "standard",
    "default": {
      "phase_1": {
        "spr_array": [-1, "gnx:altar_idle_head", "gnx:altar_idle_breast", -1, "gnx:altar_idle_leg", -1, -1],
        "spr_c_array": ["gnx:altar_idle_hair", -1, -1, -1, -1, -1, -1]
      },
      "phase_2": {
        "spr_array": [-1, "gnx:altar_loop_head", "gnx:altar_loop_breast", -1, "gnx:altar_loop_leg", -1, -1],
        "spr_c_array": ["gnx:altar_loop_hair", -1, -1, -1, -1, -1, -1]
      }
    },
    "classes": {
      "my_mod.Witch": {
        "phase_1": {
          "spr_array": [-1, "gnx:witch_altar_idle_head", "gnx:witch_altar_idle_breast", -1, "gnx:witch_altar_idle_leg", -1, -1],
          "spr_c_array": ["gnx:witch_altar_idle_hair", -1, "gnx:witch_altar_idle_breast_c", -1, "gnx:witch_altar_idle_leg_c", -1, -1]
        },
        "phase_2": {
          "spr_array": [-1, "gnx:witch_altar_loop_head", "gnx:witch_altar_loop_breast", -1, "gnx:witch_altar_loop_leg", -1, -1],
          "spr_c_array": ["gnx:witch_altar_loop_hair", -1, "gnx:witch_altar_loop_breast_c", -1, "gnx:witch_altar_loop_leg_c", -1, -1]
        }
      }
    }
  }
}
```

The Witch uses her own entry under `classes`, with clothing overlays; every other class uses `default`. Phases and positions are as in fixed mode ([10.3](#103-fixed)).

- `classes` keys: class refs or class IDs as text; refs to **any** mod work, as they are resolved again after all mods load. A miss logs `[GNX-WARN] class_map h=<id> unresolved ref: <ref>`.
- class_map strips keep **3 skin blocks per row**, unlike fixed mode; `is_special` classes use one.
- Per phase `spr_array`, `spr_c_array` and `by_mon_type` are read: `by_mon_type` gives the class other art when the first monster in the cell is of that type, with the keys of [10.4](#104-by_class-and-by_mon_type-fixed-mode-only) (new in GNX 1.5.2; before it did nothing here). `by_class` does nothing here: the entry already belongs to one class.
- A class with no entry and no `default` fails the self-test (`[GNX-TEST] FAIL  DROUTE h=<id> c=<class> CLASS_MAP_NO_MATCH`) and gets the vanilla fallback sprites. So does a listed class whose entry lacks the needed phase: `default`'s phase is **not** used (verbose log: `[GNX-WARN] class_map h=<id> c=<class> missing phase_<n>`).

**Leg entries (new in GNX 1.5.2).** A captive of a normal class has one of three bodies, her [leg variant](#2-glossary): `leg_1` or `leg_2` (drawn at random when she is made, Peasant to Samurai) or `leg_0` (the kneeling body, always for Shaman and Warrior). An entry of `classes`, or `default`, can bring a table set for each of them:

```json
{
  "human_spr": {
    "mode": "class_map",
    "classes": {
      "0": {
        "leg_1": {
          "phase_1": {
            "spr_array": [-1, "gnx:pit_peasant_idle_head", "gnx:pit_body1_idle_breast", -1, "gnx:pit_body1_idle_leg", -1, -1],
            "spr_c_array": ["gnx:pit_peasant_idle_hair", -1, -1, -1, -1, -1, -1]
          }
        },
        "leg_2": {
          "phase_1": {
            "spr_array": [-1, "gnx:pit_peasant_idle_head", "gnx:pit_body2_idle_breast", -1, "gnx:pit_body2_idle_leg", -1, -1],
            "spr_c_array": ["gnx:pit_peasant_idle_hair", -1, -1, -1, -1, -1, -1]
          }
        }
      }
    }
  }
}
```

**What this example does:** a Peasant with leg variant 1 is drawn with the body `pit_body1`, one with variant 2 with `pit_body2`; both have the Peasant's head and hair. The other phases are left out here.

- **Keys:** `leg_1`, `leg_2`, `leg_0` and `leg_any`, each an object built like an entry: phase tables, intermission tables ([§23](#23-intermissions)) and, in an underground cell, `milk_spr`, `infant_spr` and `tent_spr` ([Underground cells](#underground-cells-milk-and-newborn-per-class)).
- **Which one a captive gets:** the one for her leg variant, else `leg_any`, else the entry itself.
- **What a leg entry leaves out comes from its entry:** a phase table, `milk_spr` or `infant_spr` it does not have is the entry's; a `tent_spr` phase it does not have is the entry's, else the cell's. So shared tables can sit in the entry, next to the leg entries.
- A captive whose entry has leg entries, but none for her variant and no `leg_any`, uses the entry's own tables; without the needed phase there, she gets the vanilla fallback sprites, as above. Classes Peasant to Samurai only have variants 1 and 2, Shaman and Warrior only 0.
- Their strips follow the frame rule like the entry's ([22.5](#225-the-frame-rule-for-every-mod-cell)); normal classes need 3 skin blocks per row ([5.5](#55-how-frames-are-arranged-in-a-strip)).
- GNX 1.5.1 does not read leg entries: it draws the entry's own tables for every variant. A mod that must also work there keeps full tables in the entry.

### 10.6 Dispatch order

When a phase starts, GNX picks the captive's sprites in this order:

1. GIANT (h_type 37) and the class has `clothing_giant` → that `clothing_giant` phase ([§7](#7-clothing-maps-how-a-class-looks-in-each-cell)).
2. `mode: "fixed"` → `by_mon_type` → `by_class` → the phase's lists. A missing phase goes to step 5.
3. `mode: "class_map"` → the class's entry or `default` → that phase. A missing entry or phase goes to step 5.
4. Otherwise (base+class): `is_special` classes use their own tables by `base_body`, all others the base body plus their clothing.
5. Vanilla fallback: the built-in sprites for that cell size.

### 10.7 Categories and base_body

`category` ([8.4](#84-category-build-menu-tab-and-cell-size)) sets the cell size. Pick the matching `base_body`:

| `category` | Cell size | `base_body` |
|------------|-----------|-------------|
| `breed`, `utility`, `pleasure` | standard, 45 px | `"standard"` |
| `b_breed`, `b_utility`, `b_other` | big, 77 px | `"big"` |
| `t_breed`, `t_utility` | tentacle, 45 px | `"tent"` |
| `xl_breed` | XL, 150 px | no XL value, the default is `"standard"`; see below |
| `ug_breed` | big, 77 px, with a pit below the floor line | `"big"` when the cell has a `human_spr` (GNX sets it, [§24](#24-underground-cells)); without `human_spr`, `"standard"` |

In fixed and class_map mode `base_body` only decides whether the start uses `phase_0` (only with `"big"`). There is no XL base body, so an XL cell should use fixed or class_map mode with its own sprites (and `"standard"` or `"big"`).

### 10.8 monster_art: monster sprites in a cell

`monster_art` (new in 1.5.2) gives the monsters of one cell their own sprites. It holds one block per monster type (`goblin`, `hobgoblin`, `ogre`, or the name of a custom type, [28.5](#285-where-a-type-name-works)), and inside each block one block per phase. It uses the cell's `sprites` block ([5.1](#51-the-sprites-dict)), so `gnx:` keys work as everywhere else, and so do game sprite names.

```json
{
  "mon_types": [0, 3],
  "monster_art": {
    "goblin": {
      "start": { "body": "gnx:gob_start", "hand": "gnx:gob_start_hand", "hand_xscale": "random" },
      "loop": {
        "body": {
          "leg_1": { "fill": "gnx:gob_v1", "line": "gnx:gob_v1_l" },
          "any": { "fill": "gnx:gob", "line": "gnx:gob_l" }
        },
        "head": ["gnx:head_a", "gnx:head_b"],
        "pen": "gnx:gob_pen"
      },
      "ej": { "body": "gnx:gob_ej" },
      "placement": { "1": { "loop": { "body": "gnx:gob_second", "pen": "gnx:gob_pen" } } }
    },
    "ogre": { "loop": { "body": "gnx:ogre_loop" } }
  }
}
```

(Every `gnx:` key also needs an entry in the cell's `sprites`, as in [8.1](#81-minimal-example-the-altar-cell).)

**What this example does**

- `"mon_types": [0, 3]`: goblins and ogres come. Art for a monster that is not in `mon_types` is a mod error.
- `goblin.start`: the start has a body and a hand; `"hand_xscale": "random"` mirrors the hand at random, one side per monster for its whole scene.
- `goblin.loop`: the body depends on the captive's leg variant (`leg_1`, otherwise `any`), and a body can be a pair of fill and outline (`fill` and `line`). The head is a list: one of the two heads is picked at random, once for each monster and scene. `pen` is a single sprite.
- `goblin.ej`: the ejaculation changes only the body; every other part comes from `loop`.
- `goblin.placement."1"`: the goblin standing at placement 1 of a multi-monster cell ([§11](#11-multi-monster-cells)) gets another body. It keeps every other phase of the goblin block.
- `ogre.loop.body` is a plain sprite, so the ogre is one opaque body ([10.9](#109-monster_art-reference)).
- The goblin has no `touch` or `enter`: at placement 0 they are cleared (nothing is drawn) instead of keeping the last phase's.

**Where it goes and what it replaces**

- `monster_art` is a cell key, like `human_spr`. It works in new cells and in patches of vanilla cells and of other mods' cells ([§12](#12-patching-vanilla-cells-and-classes)). A patch replaces the whole block of each monster type it names, as `mon_spr` patches do.
- **Old keys:** per monster type and per call, if the cell's `monster_art` has art that fits, it is used; otherwise the old keys `mon_spr`, `mon_spr_hob`, `mon_spr_ogr` and the placement keys apply as before. Load order does not change this. A cell can carry both: GNX 1.5.1 and older read only the old keys. The old keys are described in [Appendix C](#appendix-c-old-monster-keys).
- **There is no fallback between the game's monster types.** A cell whose `monster_art` has only `goblin` gives its hobgoblins the same sprites they would have without it. A custom type is the one exception: with no block of its own it draws its `like`'s block (a wolf that is `like` a goblin draws the goblin block). Its own old set `mon_spr_<name>` comes before that like's block: a cell with `mon_spr_wolf` and a `goblin` block draws wolves with `mon_spr_wolf`. The full order is in [28.4](#284-art-what-is-drawn-when). If the cell also has `mon_spr`, that includes the old fallback to `mon_spr`.
- **Your own sprites beat class and global art** ([16.7](#167-monster_art-by-class-and-for-all-monsters)), because those swap game sprites by name and your sprites have other names. A game sprite you use here is swapped like any other.
- **Old versions:** set `"min_gnx_version": "1.5.2"` in the manifest ([4.2](#42-the-version-check)). GNX 1.5.0 and older ignore that key, load the mod anyway and do not know `monster_art`: a mod cell that has only `monster_art` shows vanilla monsters there.

### 10.9 monster_art reference

**Blocks**

| Block | Where | Holds |
|---|---|---|
| `goblin`, `hobgoblin`, `ogre` | directly in `monster_art` | phases, `anal`, `placement` |
| a phase | in a monster block, in `anal`, or in a placement block | parts |
| `anal` | in a monster block or in a placement block | phases |
| `placement` | in a monster block | the keys `"0"`, `"1"`, `"2"`; each holds phases and `anal` |

No family (`standard`, `giant` and so on) is written in a cell: the cell is its own pose. Families are for class and global art ([16.7](#167-monster_art-by-class-and-for-all-monsters)).

**Phases.** The first column is the key, the second says when the game draws it, the third what happens when the block is missing.

| Phase | Used during | When missing |
|---|---|---|
| `start` | the start step | no art: the monster is drawn as without `monster_art` |
| `loop` | slow and fast loop | no art: as above |
| `ej` | ejaculation | each missing part comes from `loop` |
| `idle_start` | intermission before the start ([§23](#23-intermissions)) | `start`, else `loop` |
| `start_loop` | intermission between start and loop | `loop` |
| `loop_ej` | intermission between loop and ejaculation | `ej` merged with `loop` |
| `ej_birth` | intermission after the ejaculation, into the birth | `ej` merged with `loop` |
| `ej_end` | after the ejaculation, in cells with independent places ([11.5](#115-independent-places)) | `ej` merged with `loop` |
| `loop_solo` | the loop of a pair alone in its loop, in a cell with several captives ([11.6](#116-several-captives-physicalprisoners), new in 1.6); a mod error in any other cell | `loop` |

An intermission block is accepted only on a cell that plays that intermission: a mod cell that declares it in `physical.intermissions` ([§23](#23-intermissions)) (`ej_birth` also needs a cell with a birth scene, a tentacle or underground one), and for `ej_end` a cell with independent places and an `ej_end` entry. Vanilla cells have no intermissions, and a patch cannot add them, so such a block on a vanilla cell is a mod error (`Cell 3 monster_art.goblin.idle_start: not played on this cell`). The same goes for a cell that does not declare it. The error drops the whole monster block.

"Merged" means part by part: `loop_ej` first, then `ej`, then `loop`; each part comes from the first block that has it. Phase -1, the pose a monster has when it reaches the cell, uses `loop` in cells with an ID of 100 or more and no art in vanilla cells (ID below 100).

**Parts**

| Part | Phases | Sprite | Pair | Variants | List | `"none"` |
|---|---|---|---|---|---|---|
| `body` | all | yes | yes | yes | yes | no |
| `hand` | all | yes | yes | yes | yes | yes |
| `head` | all but `start` | yes | yes | yes | yes | yes |
| `pen` | all | yes | no | yes | yes | yes |
| `touch` | all | yes | no | yes | yes | yes |
| `enter` | all but `start` | yes | no | yes | yes | yes |
| `hand_xscale` | `start` and `loop` | `"random"` only | | | | |

- **Sprite:** a `gnx:` key or a game sprite name.
- **Pair:** `{ "fill": sprite, "line": sprite }`; `line` is optional. The fill is tinted or see-through by the game's monster display setting, the line is the outline. A pair with no `line` has no outline; a plain sprite keeps its automatic outline when it is a game sprite whose name ends in `_alpha` (as in the old keys), and has none otherwise. A line without a `fill`, `"line": "none"` and a list as `fill` are mod errors.
- **Variants:** an object with the keys `leg_0`, `leg_1`, `leg_2`, `any`, `cow`, `lilith`, `nyx`, `morrigan` and `cat`. Here the fallback key is `any`, not `leg_any` as in clothing maps. Each value is a sprite, a pair (where the part takes one), a list or `"none"`. The leg keys follow the captive's [leg variant](#2-glossary); the class keys are registry names of vanilla classes ([Appendix A](#appendix-a-vanilla-ids-and-cell-list)): `lilith` 8, `cow` = Hathor 9, `nyx` 10, `morrigan` 12, `cat` = Bastet 13. An object that mixes `fill` and variant keys is a mod error.
- **List:** one or more sprites or pairs, one picked at random. An empty list, `"none"` inside a list, a list inside a list and a variant object inside a list are mod errors.
- **`"none"`:** the part is not drawn. In a variant object it says "no hand at leg 2". On `touch` and `enter` it is the same as leaving them out at placement 0. `body` cannot be `"none"`.
- **`hand_xscale`:** `"random"` mirrors the hand at random in `start` and `loop`, and in every phase that takes its parts from that block (`ej`, the intermissions); any other value, or the key in another phase, is a mod error. Each monster picks one side for its scene and keeps it in `ej` and the intermissions, the same way as a list (**Random picks** below).
- **Comments:** a key that starts with `_` or `//` is ignored, at every level.
- **`start` and `loop` need a `body`;** without it they are a mod error. `ej` and the intermissions may leave it out and use the table above.
- **`touch` and `enter`** belong to the cell, not to the monster. In a cell with several monsters the last one's pick wins. They use the captive's frame layout (3 skin blocks per row in base+class and class_map cells, 1 in fixed mode), as in [C.2](#c2-mon_spr-reference). On vanilla cells the one-row rule of [10.10](#1010-anal-scenes-places-vanilla-cells-and-where-art-is-not-drawn) applies instead.

**Which variant is used.** The body is resolved first, in this order: the captive's vanilla class key (`cow`, `lilith`, `nyx`, `morrigan`, `cat`), then her leg key (`leg_0`, `leg_1`, `leg_2`), then `any`, then the other legs (`leg_1`, `leg_2`, `leg_0`). The last step keeps the fix for kneeling captives: with only `leg_1` art, a kneeling captive (leg 0) gets it. A leg outside 0 to 2 counts as leg 1. **Every other part** is looked up in the same way, but with the leg the body picked, then `any`; if none fits, the part is not drawn, so a kneeling body never gets a standing hand.

**If no body fits the captive** (for example `"body": { "cow": "gnx:x" }` and a Witch), the cell has no art for that monster and that call, and the monster is drawn as without `monster_art`. This is not an error.

**Ogres.** In a cell, an ogre is drawn as one opaque body unless its body has a line: with fill and outline it follows the player's MON TYPE and OPACITY settings, as goblins do. `hand`, `head` and `pen` are drawn only then, so they need a pair with a `line` on every body variant of that block (and of the loop body, for `ej` and the intermissions that have no body of their own). Otherwise it is a mod error. Each block is judged alone: a placement block's parts never merge with the monster block's for this rule.

**Missing parts**

| Case | Result |
|---|---|
| A phase has a body, a part is not listed | not drawn. `touch` and `enter`: cleared at placement 0, left alone at the other placements (the slot is shared) |
| No `start` or `loop` block, no block for this monster, or the body fits nobody | the monster is drawn as without `monster_art` |
| `ej` lacks a part | the part of `loop` |
| An intermission block is missing | the table above |
| Anal scene, see [10.10](#1010-anal-scenes-places-vanilla-cells-and-where-art-is-not-drawn) | |

**Random picks.** A list is picked once for each monster and scene, with fill and line from the same entry, so a head does not flicker and fill and line stay together. A scene that starts again after loading a save picks again. Parts of one monster that are lists use the same roll, so two lists of equal length stay in step.

**Errors.** These are mod errors; the entry is left out and the rest of the mod loads: a wrong shape, a block or part where it is not allowed, an unknown monster, phase, part or variant, a missing sprite, art for a monster that the cell's `mon_types` leaves out, art for a monster the game never calls to that cell, `start` or `loop` without a body, a wrong `hand_xscale`, and the rules of [10.10](#1010-anal-scenes-places-vanilla-cells-and-where-art-is-not-drawn). A mistake in one monster's block does not stop the other monsters' blocks. Check your files with `check_mod.py` ([§26](#26-checking-your-mod-schemas-and-check_modpy)).

### 10.10 Anal scenes, places, vanilla cells and where art is not drawn

**Anal scenes.** A cell with `physical.anal` rolls an anal scene on every arrival ([9.2](#92-anal)). The scene reads the `anal` block of the placement first, then of the monster.

- **Mod cells (ID 100 or more) with no `anal` block** read the normal blocks. A cell with `"anal": true` draws your art in every scene, not the vanilla goblin.
- **Vanilla cells (ID below 100) with no `anal` block** keep the game's own anal art.
- **An `anal` block reads only anal blocks.** A phase it does not list gets no art from `monster_art`, not even from the normal block, and the monster is drawn as without `monster_art`. In a cell with no `mon_spr` that is the vanilla goblin, for example at the start of the scene when the `anal` block has only `loop`. Give the `anal` block every phase you use.
- **`base+class` cells:** without an `anal` block, a vanilla class (ID below 14) in an anal scene gets the vanilla goblin instead of your art, as with `mon_spr` ([9.2](#92-anal)), because your art may not fit the vanilla anal poses. A cell that gives its own captive art (`fixed` or `class_map`) keeps your art, and so does a cell with an `anal` block.
- **Wall cells:** a scene that uses an `anal` block does not add the cell's crate, as the vanilla anal scene does not.
- **In cells with several monsters** an anal scene is rolled again at every arrival, so a monster can change from the normal blocks to the anal blocks at its next phase. The game's own poses already do this.

**Placements.** `placement` blocks inherit per phase: a phase the placement does not list comes from the monster block. A placement's `anal` block is read before the monster's.

**Vanilla cells: one row per phase.** The frame of a monster in a vanilla cell includes the row of that cell, which a custom strip does not follow. A strip of exactly one row works on every row, because it wraps: **2 frames for `start`, 5 for every other phase.** A single frame is a still image and fits every phase. The checker applies this to every list entry and every line; a strip that is a whole multiple of the row is only logged, because it shows the wrong row past row 0, and any other count is a mod error:

```
[GNX] ERROR: Cell 6 monster_art.goblin.loop.body: has 3 frames, one row here is 5
```

Mod cells follow the frame rule of [22.5](#225-the-frame-rule-for-every-mod-cell), including a cell with its own `physical.frames`: a phase of another length needs strips for it. A patch of a mod cell is checked against the cell's own counts too, but a patch that gives only `loop` on a cell whose `start` has another length does not report the missing `start` (the start plays from the cell's other sets or the vanilla sheets). Give both.

**Cells where the art is not drawn.** On a vanilla cell the following is a mod error or is refused per part, because it would be accepted and never drawn. The cause is the game's own scene code, which sets the monster's sprites itself in these cells:

| Cell | Refused |
|---|---|
| 18 (G.BANG 2), 24 (PATROL) | every monster: G.BANG 2 draws its second goblin itself, PATROL never calls the function that picks the art |
| 4 (MILK 1), 11 (DRINK) | goblins |
| 21 (BEHIND), 22 (RIDE 2) | goblins and hobgoblins; an ogre only as `body` with no `line`: these cells draw the ogre's body fill and nothing else |
| 23 (G.BANG 3) | an ogre only as `body` with no `line`; a `placement` block for the hidden placement (placement 0 for goblins and hobgoblins, placement 1 for the ogre) |
| 36 (DAIRY), 37 (GIANT), 38 (CHAINS), 39 (L.SHRINE) | goblins, hobgoblins and ogres: the cell sets the monster's sprites itself, or hides the monster and draws it |

Besides that, art for a monster **that the game never calls into the cell** is refused, because it could never be drawn: goblins only in cells 4 and 19; hobgoblins only in 17; ogres only in 20, 21, 22, 24 and 38; goblins and hobgoblins in 18 and 36; all three in 23, 37 and 39. In the other vanilla cells goblins and hobgoblins are called, and ogres only when the cell's `mon_types` or `mon_placements` list them (a patch can add that, from any mod and in any load order: art is judged once every mod's cells are in). Cells 5, 10, 11, 12, 25, 27 to 34 and 40 to 42 are not judged, because monsters reach them another way (cell 11 still refuses goblins, by the table above). Each refusal is a mod error naming the cell, the monster and, where only a part is refused, the phase and part: `[GNX] ERROR: Cell 4 monster_art.goblin: not drawn on this cell`.

Class and global art ([16.7](#167-monster_art-by-class-and-for-all-monsters)) still reaches these cells, by swapping the sprites they draw. A later GNX may lift the part of this list that comes from the scene code.

**Old and new keys together:** see [10.8](#108-monster_art-monster-sprites-in-a-cell). Two mods that both set `monster_art` for the same monster type of a cell: the one loaded last replaces the other's whole block for that type.

---

### 10.11 loop_variants: other loop poses

New in GNX 1.5.6. A mod cell can have more than one loop pose. At the start of each loop the cell picks one at random: its own art or one of its `loop_variants`. The captive and the monsters change together, and the pick holds for the whole loop (slow and fast) and its ejaculation.

```json
{
  "human_spr": { "mode": "fixed", "phase_1": { ... }, "phase_2": { ... } },
  "monster_art": { "goblin": { "start": { ... }, "loop": { "body": "gnx:gob_loop" }, "ej": { "body": "gnx:gob_ej" } } },
  "loop_base_weight": 1,
  "loop_variants": [
    {
      "weight": 2,
      "human_spr": { "phase_2": { "spr_array": [-1, "gnx:alt_loop_head", "gnx:alt_loop_breast", -1, "gnx:alt_loop_leg", -1, -1] } },
      "monster_art": { "goblin": { "loop": { "body": "gnx:gob_loop2" } } }
    }
  ]
}
```

| Key | Where | Meaning | Default |
|-----|-------|---------|---------|
| `loop_variants` | cell | List of variants. Each needs `human_spr`, `monster_art` or both. | none |
| `weight` | variant | How often this variant is picked, against the others and `loop_base_weight`. | `1` |
| `loop_base_weight` | cell | How often the cell's own loop art is picked. `0` = always a variant. | `1` |
| `human_spr` | variant | `phase_2` and `phase_3` tables (fixed cell), or `default` and `classes` entries holding them (class_map cell). The mode and `base_body` stay the cell's. | the cell's |
| `monster_art` | variant | Per monster type, `loop` and `ej` blocks, written as in [10.8](#108-monster_art-monster-sprites-in-a-cell). | the cell's |

- **What a variant leaves out stays the cell's.** A variant with only a goblin body keeps the captive's loop, the other monsters' art and every part of the goblin block it does not name (`placement`, `anal`, `start`).
- **Same frame counts.** The scene timing is the cell's, so a variant's loop strips need the frame counts of the cell's loop strips. In a fixed cell a `phase_2` strip with another frame count is a mod error and that variant is skipped.
- **Only the loop and the ejaculation.** A variant's `human_spr` takes `phase_2` and `phase_3`; its monster blocks take `loop` and `ej`. Anything else is a mod error and the variant is skipped, as is a variant whose art the [10.9](#109-monster_art-reference) rules refuse.
- A variant's `human_spr` needs the cell's `human_spr` mode `fixed` or `class_map`. In a class_map cell, a variant's `classes` entries are read when the cell loads: name classes of the game or of mods that load before this one.
- New mod cells only, for now: `loop_variants` in a patch of a vanilla or another mod's cell is not read.
- **Cells with several captives** ([11.6](#116-several-captives-physicalprisoners), new in 1.6): the captives are drawn from the seats, so a variant has no `human_spr` there (a mod error, the variant is skipped). Its `prisoners` list has one object per seat with that seat's `loop`, `loop_solo` and `ej` (a seat drawn from strips) or `human_spr` with `phase_2`, `phase_3` and `phase_loop_solo` (a seat with `human_spr`); `{}` keeps a seat's own art, and the frame counts are the seat's. Each seat picks its own variant when its pair goes into the loop: one seat can play a variant while the other plays the cell's own art.

```json
"loop_variants": [
  { "prisoners": [ { "loop": "gnx:p1_loop_b" }, {} ], "monster_art": { "ogre": { "loop": { "body": "gnx:ogre_loop_b" } } } }
]
```

## 11. Multi-monster cells

**In short:** a cell with `max_mon_num` above 1 holds several monsters at once. `mon_placements` gives each monster a [placement](#2-glossary) and the monster types allowed there; `monster_art` gives each monster type its own art, and a `placement` block each placement ([10.8](#108-monster_art-monster-sprites-in-a-cell)). This example is a big cell with a hobgoblin in front of the captive and a goblin or ogre behind her.

```json
[
  {
    "name": "BIG ALTAR",
    "category": "b_breed",
    "mon_types": [0, 1, 3],
    "price": 600,
    "spawn_info": { "coin": 3, "mood": 2, "coin_mul": true, "mood_mul": false },
    "physical": {
      "allow_preg": true,
      "max_mon_num": 2,
      "mon_placements": [
        [1],
        [0, 3]
      ],
      "anal": -1,
      "slot_dirt_init": 0,
      "layers": [
        [12, "spr_dirt_big", false, -1, false],
        [0, "gnx:big_altar_back", false, -1],
        [8, -1, false, -1, false]
      ],
      "scr_idle": "scr_slot_h_state_idle",
      "scr_h": ["scr_slot_h_big_start", "scr_slot_h_base_wait", "scr_slot_h_base_sloop", "scr_slot_h_base_floop", "scr_slot_h_base_wait", "scr_slot_h_base_ej", "scr_slot_h_base_wait"],
      "scr_draw": "scr_draw_slot_gnx",
      "hand_x": [],
      "hand_y": [],
      "hand_xscale": [],
      "hand_angle": [],
      "sp_spr": "spr_sp_v_start",
      "sq_x": 38,
      "sq_y": [-30],
      "sp_x": 38,
      "sp_y": [-30],
      "sp_anim_x": 0,
      "sp_anim_y": 1
    },
    "human_spr": {
      "mode": "fixed",
      "base_body": "big",
      "phase_0": {
        "spr_array": [-1, -1, -1, -1, "gnx:big_altar_start", -1, -1],
        "spr_c_array": [-1, -1, -1, -1, -1, -1, -1]
      },
      "phase_1": {
        "spr_array": [-1, -1, -1, -1, "gnx:big_altar_idle", -1, -1],
        "spr_c_array": [-1, -1, -1, -1, -1, -1, -1]
      },
      "phase_2": {
        "spr_array": [-1, -1, -1, -1, "gnx:big_altar_loop", -1, -1],
        "spr_c_array": [-1, -1, -1, -1, -1, -1, -1]
      }
    },
    "monster_art": {
      "hobgoblin": {
        "start": { "body": "gnx:hob_front_start" },
        "loop": { "body": "gnx:hob_front_loop" }
      },
      "goblin": {
        "start": { "body": "gnx:gob_back_start" },
        "loop": { "body": "gnx:gob_back_loop", "enter": "gnx:gob_back_enter" }
      },
      "ogre": {
        "start": { "body": "gnx:ogre_back_start" },
        "loop": { "body": "gnx:ogre_back_loop" }
      }
    },
    "sprites": {
      "big_altar_back": { "strip": "strips/spr_slot_big_altar_back.png", "frames": 1, "origin_from": "spr_big_slot_back" },
      "big_altar_start": { "strip": "strips/spr_h_big_altar_start.png", "frames": 2, "origin_from": "spr_h_base_big_start_head" },
      "big_altar_idle": { "strip": "strips/spr_h_big_altar_idle.png", "frames": 2, "origin_from": "spr_h_base_big_idle_head" },
      "big_altar_loop": { "strip": "strips/spr_h_big_altar_loop.png", "frames": 5, "origin_from": "spr_h_base_big_loop_head" },
      "hob_front_start": { "strip": "strips/spr_h_hobgoblin_big_altar_front_start.png", "frames": 2, "origin_from": "spr_h_hobgoblin_body_start_v1_alpha" },
      "hob_front_loop": { "strip": "strips/spr_h_hobgoblin_big_altar_front_loop.png", "frames": 5, "origin_from": "spr_h_hobgoblin_body_loop_v1_alpha" },
      "gob_back_start": { "strip": "strips/spr_h_goblin_big_altar_back_start.png", "frames": 2, "origin_from": "spr_h_goblin_body_start_v1_alpha" },
      "gob_back_loop": { "strip": "strips/spr_h_goblin_big_altar_back_loop.png", "frames": 5, "origin_from": "spr_h_goblin_body_loop_v1_alpha" },
      "gob_back_enter": { "strip": "strips/spr_h_goblin_big_altar_back_enter.png", "frames": 5, "origin_from": "spr_h_base_big_loop_head" },
      "ogre_back_start": { "strip": "strips/spr_h_ogre_big_altar_back_start.png", "frames": 2, "origin_from": "spr_h_ogre_body_start" },
      "ogre_back_loop": { "strip": "strips/spr_h_ogre_big_altar_back_loop.png", "frames": 5, "origin_from": "spr_h_ogre_body_loop" }
    }
  }
]
```

**What this example does**

- `b_breed` makes a big (77 px) cell. It starts with `scr_slot_h_big_start`, so the fixed `human_spr` has a `phase_0`. For brevity the whole captive is one sprite per phase on the leg layer (type 8, `spr_array[4]`); the other body layers are auto-added and stay empty.
- `"max_mon_num": 2` with two `mon_placements`: placement 0 (in front) takes only hobgoblins (`[1]`), placement 1 (behind) a goblin or ogre (`[0, 3]`). `mon_types` lists all three types, so they may use this cell's sprites.
- `monster_art.hobgoblin` is the front hobgoblin; `goblin` and `ogre` are the monsters behind her. Each type comes to one placement only, so no `placement` block is needed; when one type can stand at several placements, give each its own art with a `placement` block ([10.8](#108-monster_art-monster-sprites-in-a-cell)). The bodies are plain sprites (fill only). The ogre gets only a body: with a plain body it is drawn as one opaque sprite, and a hand, head or pen would need a pair with a `line` ([10.9](#109-monster_art-reference)). Mods written before 1.5.2 do the same with the old keys `mon_spr_hob_p0`, `mon_spr_p1` and `mon_spr_ogr_p1` ([11.2](#112-per-placement-sprite-keys)).
- Only the back monsters have `enter`, because `touch`/`enter` are shared by the whole cell ([11.4](#114-how-a-scene-runs-with-several-monsters)). The `enter` strips use the captive's frame layout ([C.2](#c2-mon_spr-reference)): fixed mode, one row, 5 loop frames.
- There is no `mon_positions`: each placement's art is already drawn in the right spot inside its strip, and all strips use row 0.

### 11.1 mon_placements

`mon_placements` has one entry per placement, as many as `max_mon_num`. Each entry lists the monster types allowed there (`0` goblin, `1` hobgoblin, `2` tentacle, `3` ogre, or a custom type's name, see [28](#28-custom-monster-types-monstersjson)).

- **Calling.** About every 4–6 s a cell that has room calls a monster: it picks a random free placement, then a random type from that placement's list. In a mod cell (new in 1.5) the pick is narrowed to the placements a monster can come to right now, and to those types there. A monster can come when one of its type wanders free on that floor and the scene's script may send it (`scr_slot_call_mon(true)`, as the standard scripts and independent places do; the vanilla MILK 1 and PATROL scripts use `false` and do not send wanderers), or when one waits in the nest and a door of that floor lets it through. When no placement can be filled right now, the pick is as in vanilla and nobody comes this time. Before 1.5 a mod cell could pick a placement whose types were all busy, and nobody came although another placement could have been filled.
- `mon_types` then no longer decides who comes, but it still filters the custom sprites, so it must contain every type from the placements.
- **Without `mon_placements`** each monster takes a free placement from 0 to `max_mon_num` − 1, with a type from `mon_types` (new in 1.5; before, every monster got placement 0 and they were drawn on top of each other).

**Checks** (new in 1.5), when the cell loads and when a patch changes `mon_types` or `mon_placements`:

- A list with more or fewer entries than `max_mon_num` is cut or filled to fit; filled placements take `mon_types`. Before, placements past `max_mon_num` could leave the cell waiting for good. The log says `[GNX-WARN] cell '<name>' of mod '<folder>': mon_placements has <n> places, max_mon_num is <m>; ...`
- A number outside 0–3, or a type not in `mon_types` (it would be invisible), is a mod error and is left out. An unknown type name is left out with a warning in the log ([28.5](#285-where-a-type-name-works)). A placement left without a type takes `mon_types`.

### 11.2 Per-placement sprite keys

These top-level keys are the old way to give one placement its own sprites; they work like `mon_spr` ([Appendix C](#appendix-c-old-monster-keys)). With `monster_art` use a `placement` block instead ([10.8](#108-monster_art-monster-sprites-in-a-cell)).

| Monster | Placement 0 | Placement 1 | Placement 2 |
|---------|-------------|-------------|-------------|
| goblin | `mon_spr_p0` | `mon_spr_p1` | `mon_spr_p2` |
| hobgoblin | `mon_spr_hob_p0` | `mon_spr_hob_p1` | `mon_spr_hob_p2` |
| ogre | `mon_spr_ogr_p0` | `mon_spr_ogr_p1` | `mon_spr_ogr_p2` |

Only placements 0–2 have keys. A monster at placement N falls back like this: goblin `mon_spr_p<N>` → `mon_spr`; hobgoblin `mon_spr_hob_p<N>` → `mon_spr_hob` → `mon_spr`; ogre `mon_spr_ogr_p<N>` → `mon_spr_ogr` → `mon_spr`. A hobgoblin never uses `mon_spr_p<N>`.

### 11.3 mon_positions

`mon_positions` (inside `physical`) shifts each placement's monster by a few pixels: a list of `{ "x": …, "y": … }`, one per placement. The shift works in every cell, including a patch of a vanilla cell ([§12](#12-patching-vanilla-cells-and-classes)).

```json
{
  "physical": {
    "max_mon_num": 2,
    "mon_placements": [
      [0],
      [0]
    ],
    "mon_positions": [
      { "x": -6, "y": 0 },
      { "x": 8, "y": -2 }
    ]
  }
}
```

Two goblins: the first moved 6 px left, the second 8 px right and 2 px up.

> **When** `mon_positions` is set in a cell with ID 100 or more (hashed IDs always are), the **monster strip row** becomes the placement number instead of `character_row`: placement 0 reads row 0, placement 1 row 1, and so on. A monster strip then needs rows up to the highest placement it is used at: one used only at placement 1 still needs row 1 (row 0 may stay empty). In the example above, with two goblins, the loop strip of the goblin at placement 1 has 2 rows × 5 = 10 frames. The captive's strips are not affected, and a patched vanilla cell keeps its own monster rows. If you need no pixel shift, leave `mon_positions` out and draw each placement in place, as in BIG ALTAR.

### 11.4 How a scene runs with several monsters

- **Monsters join during the scene.** The idle, wait, loop and ejaculation scripts keep calling monsters until the cell is full (the start scripts do not). When one arrives, the current step starts over.
- **A newcomer gets its cell sprites** when the next start, slow loop (`scr_slot_h_base_sloop`) or ejaculation step begins. Until then (in the fast loop or a wait) it shows its normal walking sprite.
- **touch and enter are shared.** The cell stores one of each, from the monster whose sprites were set last, and clears them when a monster leaves. Put `touch`/`enter` only in the placement that should show them.
- **Ejaculation ends the scene for everyone.** With `max_mon_num` above 1 the standard ejaculation script removes **all** monsters (independent places, [11.5](#115-independent-places), let each one leave on its own). The payout ([8.6](#86-spawn_info-gold-and-mood)) and the pregnancy roll happen once per scene. The offspring type, and `by_mon_type` ([10.4](#104-by_class-and-by_mon_type-fixed-mode-only)), use the first monster in the cell's list (the one called first).
- **Monsters still on their way are called off** (new in 1.5). A monster that was called but had not reached the cell when the scene ends stops where it is and wanders off: it does not come out of the cell and does not count as leaving for props ([19.10](#1910-reactions-to-a-cell-react)). Before, it was first put at the cell and sent out of it, so monsters seemed to leave that never went in. Its mood is as in vanilla: at a normal end it costs nothing; in the few cases where vanilla let such a monster wander off unserved, it still lowers the nest mood a little (−0.35) when it leaves. Monsters on another errand (a milk goblin, a TRANSFER carrier, a patrol ogre) end it as in vanilla and stay where they were. With VERBOSE on, the log shows each one: `[MON:<id>] CALLED OFF from h_type=<N> place=<n> task=0 state <s> -> 5 at x=<x> y=<y>`


### 11.5 Independent places

New in 1.5. With `"scr_h": ["scr_slot_h_gnx_places"]` every placement runs a scene of its own: a monster comes, plays its own start, slow loop, fast loop and ejaculation on its own clock, and leaves alone while the others go on. One monster in, one monster out, and they do not move in step.

```json
{
  "physical": {
    "max_mon_num": 3,
    "mon_placements": [
      [3],
      [1],
      [0]
    ],
    "anal": -1,
    "scr_idle": "scr_slot_h_state_idle",
    "scr_h": ["scr_slot_h_gnx_places"],
    "scr_draw": "scr_draw_slot_gnx"
  }
}
```

**What this example does:** an ogre stands on the left (placement 0), a hobgoblin in the middle (1) and a goblin on the right (2), each drawn with its own art (`monster_art`, [10.8](#108-monster_art-monster-sprites-in-a-cell), or the old keys of [11.2](#112-per-placement-sprite-keys)). Each comes when one of its type is free, plays its scene and leaves, whatever the other two are doing.

How one placement plays, with vanilla timing:

1. **Start:** the start strip 3–5 times at 2 frames per second (`start_loops`, [22.2](#222-start_loops)).
2. **Slow loop:** 9 frames per second for 6–7 s; **fast loop:** 11 frames per second for 6–7 s (`loop_scale`, [22.4](#224-loop_scale)).
3. **Ejaculation:** 5–7 holds (`ej_holds`, `ej_start`, `ej_hold`, [22.3](#223-the-ejaculation-ej_holds-ej_start-ej_hold)), with the ejaculation sound and a squirt.
4. **Leaving:** the monster goes out through the door. The cell pays `spawn_info` for it, rolls the pregnancy (with `allow_preg`), and the props next to the cell get `mon_exit` ([19.10](#1910-reactions-to-a-cell-react)). A goblin may go on to a DRINK cell, as after any scene.

Each placement varies its speed by up to 10 % every cycle, so monsters that arrived together drift apart.

- **Payout:** every monster that leaves is a scene of its own, so it pays `spawn_info` and adds dirt as a whole vanilla scene does. Three busy placements pay about three times as often as one shared scene; lower `spawn_info` if that is too much.
- **Pregnancy:** with `allow_preg`, the monster that is leaving is the father, not the first monster in the cell.

- **The captive** shows her idle pictures while nobody is inside, her start pictures while every monster inside is still starting (`phase_0` with `base_body` `"big"`, else her idle pictures), and her loop pictures as soon as one monster is past its start. Slap sounds, squirts and drips follow her loop. With one monster alone in the cell she also plays its ejaculation with it (new in 1.5.1, [Independent places](#independent-places-intermissions-ej_end-join_skip-and-speed)).
- **Calling:** about every 4–6 s one empty placement is filled, picked among those for which a monster is free right now ([11.1](#111-mon_placements)). A placement whose type has no free monster stays empty without holding up the others.
- **Strips:** the monsters' start strips need the start count and their loop and `ej` strips the loop count ([22.5](#225-the-frame-rule-for-every-mod-cell)); `frames` works as in [22.1](#221-physicalframes). `touch` and `enter` overlays follow the captive's frame, not a monster's.
- **Saves** keep each placement's phase and frame.

**Squirt and splash per placement** (new in GNX 1.6.1): `physical.place_fx` gives each placement its own squirt and splash spot, or none. It is a list with one entry per placement, in placement order:

```json
"place_fx": [
  { "sq_x": 12, "sq_y": [-20, -20], "sp_x": 12, "sp_y": [-18, -18] },
  false
]
```

- An entry takes `sq_x`, `sq_y`, `sp_x`, `sp_y`, `sp_anim_x` and `sp_anim_y`, written as the cell's own ([9.1](#91-required-keys)). A key it leaves out is the cell's.
- `false` (or `-1`, or `null`) = no squirt and no splash at that placement. A placement past the end of the list keeps the cell's own spot: above, placement 2 squirts at the cell's `sq_x`.
- **The squirt** comes from every placement with a monster inside; the squirt of an ejaculation in a cell with independent places comes from that monster's placement only.
- **The splash and its drips** come from every placement a monster has been in since the scene began, so they stay where they were once the cell is empty.
- It works in any cell with several placements. The splash is drawn at those spots with `"scr_draw": "scr_draw_slot_gnx"`; other draw scripts draw it at the cell's own spot.
- A cell with `prisoners` ([11.6](#116-several-captives-physicalprisoners)) gives each seat its spot in its own entry, so `place_fx` there is a mod error and is ignored. A `place_fx` that is not a list, or an entry that is neither an object nor `false`, is a mod error too.
- Intermissions ([§23](#23-intermissions)) play per monster, with `ej_end` after the ejaculation; `physical.join_skip` and `physical.speed` work here too. New in 1.5.1, see [Independent places](#independent-places-intermissions-ej_end-join_skip-and-speed); in GNX 1.5.0 intermissions here are a mod error.

> **When** `scr_h` holds other entries next to `scr_slot_h_gnx_places`, they are left out with a mod error, and the cell runs independent places with the places script alone. With `max_mon_num` below 1 it is a mod error, and the cell gets no monsters.

### 11.6 Several captives (physical.prisoners)

New in 1.6 (from Mav's GNX 1.5.4.5). A cell with `physical.prisoners` holds two or three captives. Each has a **seat**, and seat *n* plays with the monster of place *n* ([11.5](#115-independent-places)): every pair has its own start, loop and ejaculation, its own pay and its own pregnancy roll. A seat draws her captive in one of two ways:

- **with her own `human_spr`**: body layers as in a single cell (head, breast, legs, leg part, cape, hair, clothing overlays and clothing variants), with `fixed` or `class_map`, `by_class`, `by_mon_type`, leg entries and every phase table;
- **with phase keys** (`idle`, `loop`, …): one picture per phase.

Either way she gets the `touch` and `enter` overlays of her own monster, and with `sq_*` / `sp_*` her own squirt and splash. Each captive has a MOD window of her own for her clothing.

This example is an XL cell for two Liliths, each with her own ogre. Each seat has her own `human_spr`; for now the placeholder picture of each phase sits in the leg place of `spr_array`.

```json
{
  "name": "L.DUO",
  "category": "xl_breed",
  "mon_types": [3],
  "price": 800,
  "spawn_info": { "coin": 3, "mood": 2, "coin_mul": true, "mood_mul": false },
  "physical": {
    "required_class": [8],
    "allow_preg": true,
    "max_mon_num": 2,
    "mon_placements": [
      [3],
      [3]
    ],
    "anal": -1,
    "slot_dirt_init": -1,
    "layers": [
      [8, -1, false, -1, false],
      [9, -1, false, -1, false],
      [6, -1, false, -1, false],
      [10, -1, false, -1, false]
    ],
    "scr_idle": "scr_slot_h_state_idle",
    "scr_h": ["scr_slot_h_gnx_places"],
    "scr_draw": "scr_draw_slot_gnx",
    "hand_x": [],
    "hand_y": [],
    "hand_xscale": [],
    "hand_angle": [],
    "sq_x": -1,
    "sq_y": [0],
    "sp_x": -1,
    "sp_y": [0],
    "sp_anim_x": 0,
    "sp_anim_y": 0,
    "sp_spr": "spr_sp_v_start",
    "frames": { "idle": 2, "start": 2, "loop": 5 },
    "intermissions": {
      "idle_start": { "frames": 5, "speed": 6, "loops": 1 }
    },
    "prisoners": [
      {
        "human_spr": {
          "mode": "fixed",
          "base_body": "standard",
          "phase_0": { "spr_array": [-1, -1, -1, -1, "gnx:Prisoner_1_start", -1, -1], "spr_c_array": [-1, -1, -1, -1, -1, -1, -1] },
          "phase_1": { "spr_array": [-1, -1, -1, -1, "gnx:prisoner_1_idle", -1, -1], "spr_c_array": [-1, -1, -1, -1, -1, -1, -1] },
          "phase_2": { "spr_array": [-1, -1, -1, -1, "gnx:prisoner_1_loop", -1, -1], "spr_c_array": [-1, -1, -1, -1, -1, -1, -1] },
          "phase_loop_solo": { "spr_array": [-1, -1, -1, -1, "gnx:prisoner_1_loop_solo", -1, -1], "spr_c_array": [-1, -1, -1, -1, -1, -1, -1] },
          "phase_idle_start": { "spr_array": [-1, -1, -1, -1, "gnx:Prisoner_1_intermission_idle_start", -1, -1], "spr_c_array": [-1, -1, -1, -1, -1, -1, -1] }
        },
        "sq_x": 37,
        "sq_y": [-25],
        "sp_x": 30,
        "sp_y": [-20],
        "sp_anim_x": 0,
        "sp_anim_y": 0
      },
      {
        "human_spr": {
          "mode": "fixed",
          "base_body": "standard",
          "phase_0": { "spr_array": [-1, -1, -1, -1, "gnx:Prisoner_2_start", -1, -1], "spr_c_array": [-1, -1, -1, -1, -1, -1, -1] },
          "phase_1": { "spr_array": [-1, -1, -1, -1, "gnx:prisoner_2_idle", -1, -1], "spr_c_array": [-1, -1, -1, -1, -1, -1, -1] },
          "phase_2": { "spr_array": [-1, -1, -1, -1, "gnx:prisoner_2_loop", -1, -1], "spr_c_array": [-1, -1, -1, -1, -1, -1, -1] },
          "phase_loop_solo": { "spr_array": [-1, -1, -1, -1, "gnx:prisoner_2_loop_solo", -1, -1], "spr_c_array": [-1, -1, -1, -1, -1, -1, -1] },
          "phase_idle_start": { "spr_array": [-1, -1, -1, -1, "gnx:Prisoner_2_intermission_idle_start", -1, -1], "spr_c_array": [-1, -1, -1, -1, -1, -1, -1] }
        },
        "sq_x": 112,
        "sq_y": [-25],
        "sp_x": 105,
        "sp_y": [-20],
        "sp_anim_x": 0,
        "sp_anim_y": 0
      }
    ]
  },
  "monster_art": {
    "ogre": {
      "placement": {
        "0": {
          "start": { "body": "gnx:Ogre_1_start" },
          "loop": { "body": "gnx:Ogre_1_loop" },
          "loop_solo": { "body": "gnx:Ogre_1_loop_solo" },
          "ej": { "body": "gnx:Ogre_1_ej" },
          "idle_start": { "body": "gnx:Ogre_1_intermission_idle_start" }
        },
        "1": {
          "start": { "body": "gnx:Ogre_2_start" },
          "loop": { "body": "gnx:Ogre_2_loop" },
          "loop_solo": { "body": "gnx:Ogre_2_loop_solo" },
          "ej": { "body": "gnx:Ogre_2_ej" },
          "idle_start": { "body": "gnx:Ogre_2_intermission_idle_start" }
        }
      }
    }
  }
}
```

(Every `gnx:` key also needs an entry in the cell's `sprites`. The example mod `MultiPrisoner` has the whole cell.)

**What this example does**

- `"category": "xl_breed"` makes a 150 px cell; `"required_class": [8]` lets only Lilith in.
- `"max_mon_num": 2` with two ogre places and `"scr_h": ["scr_slot_h_gnx_places"]`: two independent places ([11.5](#115-independent-places)).
- `prisoners` has two seats. Seat 1 (the first entry) plays with the ogre of place 0, seat 2 with the ogre of place 1, whose art is in the `placement` blocks of `monster_art`.
- Each seat's `human_spr` is written as a cell's ([§10](#10-cell-sprites-human_spr-and-monster_art)). Its strips are the size of the whole cell, with her at her own spot in it; the ogres' strips are the same size, so a captive and her ogre are drawn over each other as one picture. Here only the leg place (`spr_array[4]`) holds a picture; head and breast strips go into places 1 and 2.
- The `layers` list the body layers in the order each captive is drawn: legs, leg part, breast, head ([9.4](#94-layers-what-gets-drawn)).
- Each seat squirts at its own `sq_x` / `sq_y` during its loop and leaves a splash at its own `sp_x` / `sp_y` after a scene, with the cell's `sp_spr`. The cell's own `sq_x` and `sp_x` stay `-1`.

**The keys of a seat**

| Key | What it is | Type | Default |
|---|---|---|---|
| `human_spr` | Her captive tables, as a cell's `human_spr`: mode `fixed` or `class_map` (below). | object | none: then the phase keys draw her |
| `idle` … `ej_end` | One picture per phase (below), when the seat has no `human_spr`. | sprite | `idle` and `loop` required |
| `sq_x`, `sq_y` | Her squirt during her loop and when her monster's ejaculation begins, as a cell's ([9.8](#98-fluid-effects-sp_spr-sq_-sp_)); `-1` = none. `sq_y` is one number or `[normal, anal]`. | number, number or list | `-1` |
| `sp_x`, `sp_y` | Her splash after a scene that paid, and its drips; `-1` = none. Needs the cell's `physical.sp_spr`. | number, number or list | `-1` |
| `sp_anim_x`, `sp_anim_y` | Pixels her splash moves per frame of hers. | number | `0` |
| `place` | The monster place she plays with (next release). Seats with the same `place` share its one monster ([11.6.1](#1161-one-monster-for-several-captives-place)). | number | the next place |
| `places`, `preg_places` | Several monster places for her alone, the first one leading, and which of them can make her pregnant (next release, [11.6.2](#1162-several-monsters-on-one-captive-places)). | list of numbers | none (one place); all of hers |
| `tent_loop`, `tent_ej` | A **tentacle seat**: her own tentacles, drawn over her loop and ejaculation art while they play (below). `frames.loop` frames each; `tent_ej` defaults to `tent_loop`. Either seat kind (strips or `human_spr`). | sprite | none |

**A seat's human_spr**

Everything a cell's `fixed` or `class_map` table has works here: `by_class` and `by_mon_type` ([10.4](#104-by_class-and-by_mon_type-fixed-mode-only)), `class_map` entries and `default` ([10.5](#105-class_map)), leg entries, clothing overlays, clothing variants ([7.7a](#77a-clothing-variants)) and hair in `spr_c_array`, skin blocks (`class_map`, as in a cell), strips marked `"loop"` ([22.6](#226-looping-captive-strips)). `by_mon_type` looks at the monster of her own place, not the first monster in the cell. `mode` `base+class` is not available: it draws the game's body for a single cell.

| Table | Shown while | Frames per row | When missing |
|---|---|---|---|
| `phase_1` | no monster in her place | `frames.idle` | required (fixed) |
| `phase_0` | her monster's start | `frames.start` | `phase_1` |
| `phase_2` | her monster's loop, while another pair is in its loop too | `frames.loop` | required (fixed) |
| `phase_loop_solo` | her monster's loop, while no other pair is in its loop | `frames.loop` | `phase_2` |
| `phase_3` | her monster's ejaculation | `frames.loop` | `phase_2` |
| `phase_idle_start`, `phase_start_loop`, `phase_loop_ej` | her monster's intermission of that name ([§23](#23-intermissions)) | its `frames` | the phase it comes from or leads into: `phase_0` (then `phase_1`), `phase_2`, `phase_3` (then `phase_2`) |
| `phase_ej_end` | her monster's `ej_end` | its `frames` | `phase_3`, then `phase_2` |

In `class_map`, each entry (and each leg entry) has these tables; a leg entry without `phase_loop_solo` or `phase_ej_end` takes its entry's.

- **Layers.** The captives are drawn where the cell's first body layer (types 6–11) is in `layers`, one after the other, each with all her body layers in the order of the list: head and hair (10), breast (6), legs (8), leg part (9, only with a chosen leg pose or `-2`, as in a cell), cape (11). The hands (7) are not drawn in a cell with prisoners.
- **Clothing.** Each captive has her own clothing switches and clothing variants ([7.7a](#77a-clothing-variants)): her MOD window sets them (below), and her seat keeps them, also for the next captive in that seat, as a cell keeps its own. The variants work as in a cell: the lists in `spr_c_array`, the breast button for the head and the cape, the leg button for the leg part.
- **Her monster's overlays.** The `touch` and `enter` parts of her monster's `monster_art` are drawn on her legs (layer 8), in her frame, as in a single cell: `touch` only with the alpha pictures on.

**Phase keys (one picture per phase)**

| Key | Shown while | Frames | When missing |
|---|---|---|---|
| `idle` | no monster in her place | `frames.idle` (2) | required |
| `start` | her monster's start | `frames.start` (2) | `idle` |
| `loop` | her monster's loop, while another pair is in its loop too | `frames.loop` (5) | required |
| `loop_solo` | her monster's loop, while no other pair is in its loop | `frames.loop` | `loop` |
| `ej` | her monster's ejaculation | `frames.loop` | `loop` |
| `idle_start`, `start_loop`, `loop_ej`, `ej_end` | her monster's intermission of that name ([§23](#23-intermissions)); only when the cell declares it | its `frames` | the phase it comes from or goes into: `start`, `loop`, `ej`, `ej` |

Each value is a `gnx:` key or a game sprite. A strip of one frame is a still image and fits every phase. The `touch` and `enter` overlays of her monster are drawn over her picture, in her frame.

```json
{
  "idle": "gnx:prisoner_1_idle",
  "start": "gnx:Prisoner_1_start",
  "loop": "gnx:prisoner_1_loop",
  "loop_solo": "gnx:prisoner_1_loop_solo",
  "idle_start": "gnx:Prisoner_1_intermission_idle_start"
}
```

**How it plays**

- **Frame by frame with her monster.** Each captive shows the phase of the monster of her place and its frame, so a pair's strips need the same frame counts. With no monster in her place she idles on her own clock.
- **loop and loop_solo.** A pair in its loop while no other pair is in its loop plays `loop_solo`, captive (`phase_loop_solo` or `loop_solo`) and monster (`monster_art`, phase `loop_solo`) alike. As soon as another pair is in its loop too, both play `loop`. The switch keeps the frame. A pair whose `loop_solo` is missing plays `loop` throughout.
- **Squirt and splash.** A seat with `sq_x` squirts on frame 2 of 5 of her loop (moved to the loop's frame count), more in the fast loop, and once when her monster's ejaculation begins. A seat with `sp_x` gets a splash when her monster leaves after a scene that paid; it grows and drips while her place is empty, and goes with a drip when her next loop begins, as a cell's.
- **One pair ends, the other goes on.** When a monster has done its ejaculation it leaves: the cell pays `spawn_info` and rolls the pregnancy for **that pair's captive**, with that monster as the father.
- **A monster comes only to a seat with a captive.** An empty seat's place is never called.

**The player**

- **Dropping.** A captive dropped on the cell goes to the seat under the cursor (the cell is split into equal parts, one per seat), or to the seat of a head she is dropped on. An occupied seat swaps, as in any cell. A captive dropped back on her own cell goes to the seat under the cursor when it is free, so she can change sides.
- **MOD window.** A click on the built cell opens the MOD window ([9.4](#94-layers-what-gets-drawn)) of the captive in the seat under the cursor (over an empty seat: of the captive the game sees). Its clothing rows (breast, legs) are hers; the other rows (background, sign, poses, the cell on/off) are the cell's, the same for every captive. While her window is open she is the captive the game sees.
- **Heads.** Each captive has a head over her seat. Taking it takes out only her: her monster leaves (no pay, no pregnancy) and the other pair goes on.
- **Counts.** The captives of every seat count as the game counts captives: the captive limit, the bosses that may still be met in raids (a boss kept in a second seat is not met again), the check for a stuck game, and `GNX DEBUG > NEW VOICES`.
- **Pregnant captives.** While the cell is idle, a pregnant captive is the one the game sees first, so a carrier takes her to a birth cell as from any cell. The carrier takes the captive it was sent for, whatever happens in the cell meanwhile; when she was taken out of her seat before it got there, it is called off and takes nobody (before, it could take the captive of the other seat). While a captive's MOD window is open, she is the one the game sees, so a carrier waits for the window to close.
- **Each captive lives on.** Milk and pregnancy go on for every captive, and each one rests while her place has no monster, not only the one the game sees.
- **A full cell.** A captive put into a cell whose seats are all taken, when nobody was taken out first, goes to the prison.
- **Saves** keep every seat, what each one shows (with her splash; the monsters set their overlays again), her clothing, and a captive held from a seat while the game was saved. When the cell has fewer seats than the save (its mod changed), or none, or its mod is gone, the captives of the missing seats go to the prison when the game loads. The others keep their clothing, also a captive moved to another seat (she starts that seat's look fresh), and a carrier sent for a captive who went to the prison is called off. So is a carrier on its way when the cell has no seats any more, unless the one it came for is the one left in the cell, and a carrier for a cell whose mod is gone (the cell is rebuilt as a vanilla cell with a new peasant, who is not the one it was sent for). Each seat keeps its clothing by layer position: a mod that changes the order of its body layers but not their number gives the captives the switches of the other layers (with another number of layers it starts over). The monster of a seat that is gone leaves the cell ([11.1](#111-mon_placements)), as `max_mon_num` changes with the seats.

> **When** `prisoners` is not a list of 2 or 3 objects, `scr_h` is not `["scr_slot_h_gnx_places"]`, or `max_mon_num` is not the number of monster places the seats use (the number of seats, unless seats share a place: [11.6.1](#1161-one-monster-for-several-captives-place)), it is a mod error and the cell is not registered (it is not in the build menu; a saved one becomes a plain cell, and its other captives go to the prison). So is a seat's `human_spr` that is no object, has a mode other than `fixed` or `class_map`, or lacks `phase_1` / `phase_2` (fixed) or any entry (class_map); a seat without `human_spr` and without `idle` or `loop`; and a seat key that is unknown. Phase keys next to a `human_spr` are a mod error and left out. These errors leave the prisoners unusable, so the cell is not registered either. A strip whose frame count does not fit is a mod error too, and it is still drawn (its frames wrap around). An intermission key the cell does not play is a mod error and is left out. `sq_x` or `sp_x` without its y, or `sp_x` in a cell without `sp_spr`, is a mod error, and that effect is off.

- The class and leg variants of `monster_art` ([10.9](#109-monster_art-reference)) follow the captive of the monster's own seat.
- The cell's own `sq_*` and `sp_*` are not used for the captives: give them `-1` and put the positions into the seats. Each pair has its own slap sound.
- Set `"min_gnx_version": "1.6"`. Older GNX ignore `prisoners`: the cell takes one captive and draws her with its (empty) tables.

**Limits** (as of 1.6)

- **Monsters and captives.** Each seat plays with the monster of its place and takes its phase and frame from it. By default each seat has a place of her own; with `place` several seats share one monster ([11.6.1](#1161-one-monster-for-several-captives-place)), with `places` one captive has several ([11.6.2](#1162-several-monsters-on-one-captive-places)). A cell has at most 3 monster places in all (three captives with four ogres cannot be made).
- **What does work:** different monsters per place. Each place of `mon_placements` can list several types, and each call picks one of them: `"mon_placements": [[3], [0, 1], [0, 1]]` (with `"mon_types": [0, 1, 3]`) gives the first captive an ogre and the other two a goblin or a hobgoblin. `monster_art` then needs a `placement` block for each type at each place it can come to, with the frame counts of that place's captive.
- `check_mod.py` does not check that `max_mon_num` equals the number of places the seats use; the game does when it loads the mod (`[GNX] ERROR: Cell '<name>': physical.prisoners has 3 captives on 3 monster place(s), so max_mon_num must be 3 (one monster per place); ignored`).

---
- **Each seat on its own:** `remove_spent` ([9.9](#99-optional-keys)) lets a spent captive go when the monster of her own seat leaves; the other seats stay. Cell `triggers` ([29](#29-cell-triggers-reacting-to-events)) run per seat: `on_mon_enter`, `on_ej` and the phase actions (`on_loop_start`, ...) see the captive of that seat as `source.unit_data`, and `payload.placement` / `payload.seat` is her seat (`loop_solo` counts as `loop`). `scene_repeat` and the LOOP row are not offered: like every cell with places, each monster plays one round.
- **loop_variants with seats:** each seat picks its own variant when its pair goes into the loop, and keeps it through that loop and its ejaculation (saved). A variant's `prisoners` gives the seats their loop art ([10.11](#1011-loop_variants-other-loop-poses)).
- **HOME with seats:** each seat is a home of its own. The HOME row of a seat's MOD window makes that seat her home ([9.4](#94-layers-what-gets-drawn)); TRANSFER brings her back into that seat while the other seats go on with their captives.
- **Tentacle seats** (`tent_loop`, new in 1.6): her tentacles play the tentacle cells' scene on their own, seat by seat: she rests until she is rested, then slow loop and fast loop (360 to 420 frames each), 5 to 7 ejaculations, the cell's pay, and the pregnancy roll for the cell's `tentacle_type` ([9.11](#911-self-running-cells-the-tentacle-scripts)). The other seats go on as usual. Pregnant (with any child), her tentacles rest and she is not born in the seat: the TRANSFER hobgoblins carry her to a BIRTH cell in range. `remove_spent` works there too.
- **`monsters_join` with seats:** monsters join a tentacle seat as they join a tentacle cell: only while her tentacles play, the monster plays its own strips next to them while she keeps her tentacles' picture, and it leaves when they stop. `join_preg` decides who makes her pregnant there (`"tentacle"`: only her tentacles). A seat without tentacles takes its monsters as usual. `monsters_join` in a cell with seats but no tentacle seat is a mod error at load (`Mod '<mod>': cell '<name>': monsters_join with physical.prisoners needs a tentacle seat (tent_loop) for the monsters to join; monsters_join ignored`).

#### 11.6.1 One monster for several captives (place)

New in the next release. A seat's `place` names the monster place she plays with. Seats with the same `place` share its one monster: both captives play with it at the same time, frame by frame, and their strips are drawn over its strip as one picture (draw each captive where she sits in the cell, in step with the monster's frames). `max_mon_num` and `mon_placements` count the places, not the seats.

```json
"physical": {
  "max_mon_num": 1,
  "mon_placements": [[3]],
  "scr_h": ["scr_slot_h_gnx_places"],
  "shared_preg": "one",
  "prisoners": [
    { "place": 0, "idle": "gnx:left_idle", "loop": "gnx:left_loop" },
    { "place": 0, "idle": "gnx:right_idle", "loop": "gnx:right_loop" }
  ]
}
```

- **The places** start at 0, and each seat takes the place of the seat before her or the next one: `[0, 0]` (two captives, one monster), `[0, 0, 1]` or `[0, 1, 1]` (three captives, two monsters), `[0, 0, 0]` (three captives, one monster). Without `place` a seat takes the next place, as before. A place in another seat's `places` list ([11.6.2](#1162-several-monsters-on-one-captive-places)) cannot be shared.
- **The monster** comes as soon as one captive of its place is in her seat. A captive who comes in while it plays joins its scene at once. Taken out while another captive of the place stays, she goes alone and the monster stays with the other one.
- **When it leaves,** every captive of its place is paid (each one's gold and mood, as a pair of its own). `physical.shared_preg` decides who may get pregnant: `"each"` (the default: every one of them rolls, as with a monster of her own), `"one"` (one of them, picked at random, rolls) or `"none"` (nobody). It only matters for a place with two or more captives in it; a captive alone in her place always rolls.
- **Its art** (`monster_art`, its overlays, its loop variant pick) is set once, with the first captive of its place; every captive of the place shows its touch and enter overlays and plays the same loop variant. `loop_solo` plays while it is the only monster in its loop, however many captives it has. The slap sound plays once per frame for the place.
- **Tentacle seats** keep a place of their own: a `tent_loop` seat that shares its place is a mod error.
- `remove_spent` checks only the first captive of the place when its monster leaves.

> **When** a `place` is not a whole number, is below the place of the seat before, or skips a place, it is a mod error and the cell is not registered (`Cell '<name>': physical.prisoners[1]: place must be 0 (the place of the seat before) or 1 (it is 2); the prisoners are ignored`). So is a tentacle seat that shares its place. A `shared_preg` other than the three words is a mod error and `"each"` is used.

#### 11.6.2 Several monsters on one captive (places)

New in the next release. A seat's `places` lists several monster places for her alone: one monster comes to each, and all of them play with her at the same time. She follows the **first** of her places that has a monster in it: her phase and frame are that monster's, and the others play their own strips on their own clocks, drawn over her (their art is in the `placement` blocks of `monster_art`, [10.9](#109-monster_art-reference)). When her first monster leaves while another still plays, she goes on with the next one.

```json
"physical": {
  "max_mon_num": 3,
  "mon_placements": [[3], [0, 1], [3]],
  "scr_h": ["scr_slot_h_gnx_places"],
  "prisoners": [
    { "places": [0, 1], "preg_places": [0], "idle": "gnx:a_idle", "loop": "gnx:a_loop" },
    { "idle": "gnx:b_idle", "loop": "gnx:b_loop" }
  ]
}
```

Here the first captive has an ogre (place 0) and a goblin or hobgoblin (place 1); the second captive has the ogre of place 2.

- **The places** of a `places` list are the next ones in order, after the places of the seats before her: `[0, 1]` for the first seat, then the next seat takes place 2. Nobody shares them. A seat has `place` or `places`, not both. A cell has at most 3 places in all.
- **Each monster pays** when it leaves (gold and mood, as a pair of its own). `preg_places` lists the places whose monster can make her pregnant: `[0]` only the first, `[]` none. Without it every one of her monsters can. A place in `preg_places` that is not one of hers is a mod error and left out.
- **Her art** (`human_spr`, `by_mon_type`) follows the monster she follows. Her touch and enter overlays are her first place's monster's; the others draw none on her. She plays `loop_solo` while no other captive's monster is in its loop: her own second monster does not count as another pair.
- **Taken out** while another captive stays, she ends the scenes of all her monsters.
- A tentacle seat (`tent_loop`) keeps one place of her own: `places` there is a mod error.

> **When** `places` is not a list of the next places in order, a seat has both `place` and `places`, another seat shares a place of a `places` list, or the places go past 2, it is a mod error and the cell is not registered (`Cell '<name>': physical.prisoners[0]: places must be the next places in order, [0, 1] here (...); the prisoners are ignored`).


---

## 12. Patching vanilla cells and classes

**In short:** a cell entry whose `h_type` already exists changes that cell instead of creating a new one. Use it to let your class into a vanilla cell, give it its own sprites there, or swap a vanilla cell's layers. Only some fields can be patched; the rest are ignored without a message.

This example lets the Witch use L.SHRINE (h_type 39) with her own sprites:

```json
[
  {
    "h_type": 39,
    "physical": {
      "required_class": ["my_mod.Witch"]
    },
    "human_spr": {
      "phase_1": {
        "by_class": {
          "my_mod.Witch": {
            "spr_array": [-1, "gnx:witch_shrine_idle_head", "gnx:witch_shrine_idle_breast", -1, "gnx:witch_shrine_idle_leg", -1, -1],
            "spr_c_array": [-1, -1, "gnx:witch_shrine_idle_breast_c", -1, "gnx:witch_shrine_idle_leg_c", -1, -1]
          }
        }
      },
      "phase_2": {
        "by_class": {
          "my_mod.Witch": {
            "spr_array": [-1, "gnx:witch_shrine_loop_head", "gnx:witch_shrine_loop_breast", -1, "gnx:witch_shrine_loop_leg", -1, -1],
            "spr_c_array": [-1, -1, "gnx:witch_shrine_loop_breast_c", -1, "gnx:witch_shrine_loop_leg_c", -1, -1]
          }
        }
      }
    },
    "sprites": {
      "witch_shrine_idle_head": { "strip": "strips/spr_h_witch_shrine_idle_head.png", "frames": 6, "origin_from": "spr_h_lilith_shrine_idle_head" },
      "witch_shrine_idle_breast": { "strip": "strips/spr_h_witch_shrine_idle_breast.png", "frames": 6, "origin_from": "spr_h_lilith_shrine_idle_breast" },
      "witch_shrine_idle_breast_c": { "strip": "strips/spr_h_witch_shrine_idle_breast_c.png", "frames": 6, "origin_from": "spr_h_lilith_shrine_idle_breast_c" },
      "witch_shrine_idle_leg": { "strip": "strips/spr_h_witch_shrine_idle_leg.png", "frames": 6, "origin_from": "spr_h_lilith_shrine_idle_leg" },
      "witch_shrine_idle_leg_c": { "strip": "strips/spr_h_witch_shrine_idle_leg_c.png", "frames": 6, "origin_from": "spr_h_lilith_shrine_idle_leg_c" },
      "witch_shrine_loop_head": { "strip": "strips/spr_h_witch_shrine_loop_head.png", "frames": 15, "origin_from": "spr_h_lilith_shrine_loop_head" },
      "witch_shrine_loop_breast": { "strip": "strips/spr_h_witch_shrine_loop_breast.png", "frames": 15, "origin_from": "spr_h_lilith_shrine_loop_head" },
      "witch_shrine_loop_breast_c": { "strip": "strips/spr_h_witch_shrine_loop_breast_c.png", "frames": 15, "origin_from": "spr_h_lilith_shrine_loop_head" },
      "witch_shrine_loop_leg": { "strip": "strips/spr_h_witch_shrine_loop_leg.png", "frames": 15, "origin_from": "spr_h_lilith_shrine_loop_leg" },
      "witch_shrine_loop_leg_c": { "strip": "strips/spr_h_witch_shrine_loop_leg_c.png", "frames": 15, "origin_from": "spr_h_lilith_shrine_loop_leg_c" }
    }
  }
]
```

**What this example does**

- `required_class` is **merged**: vanilla L.SHRINE allows Lilith (class 8), and after the patch Lilith and the Witch. You do not need to repeat `8`.
- L.SHRINE is a vanilla fixed-mode cell, so each phase gets a `by_class` entry for the Witch. The phases have no lists of their own, so Lilith keeps her vanilla sprites, and `mode`, `base_body` and every other field not given stay as they were.
- The hand position `[3]` is `-1`, so the Witch is drawn without the shrine's hand sprite.
- The frame counts are 6 = 3 skins × 2 idle frames and 15 = 3 × 5 loop frames. L.SHRINE is drawn by its own vanilla draw script, which reads a normal class with 3 skin blocks per row (the no-skin rule of [10.3](#103-fixed) is for mod cells). Its row number is high, but frame numbers past the end of a strip wrap around, so one row of 3 skin blocks is enough.

Every vanilla patch writes two lines to `gnx_debug.txt`. The warning also appears for intentional patches; ignore it then.

```
[GNX-WARN] mod 'my_mod' patches vanilla cell h=39 (h_type 1-42 are vanilla). Remove 'h_type' from cells.json to auto-assign a unique ID.
[GNX] patched h=39 by mod=my_mod
```

### 12.1 When an entry is a patch

An entry is a patch when it has an explicit `h_type` that is already registered: a vanilla cell (1–15, 17–25, 27–34, 36–42) or a cell of a mod that loaded earlier (see that mod's `[GNX] cell OK: h=<id> …` line). IDs 0, 16, 26 and 35 are not cells, so such an entry registers as a new cell. An entry without `h_type` is never a patch; its hash ID moves to the next free number on a clash.

### 12.2 What a patch changes

| Part | Fields a patch applies | Notes |
|------|------------------------|-------|
| top level | `name`, `price`, `code_text`, `spawn_info`, `slot_type`, `mon_types`, `sfx_type` | `name`, `price`, `spawn_info`, `code_text`: **no visible effect** on vanilla cells (built-in text). |
| item cost (new after 1.6) | `item_price` | Replaced as a whole, and works on vanilla cells: their build button takes the items too ([8.8](#88-item_price-items-a-build-costs)). Item names are read as the patching mod's. |
| monster sprites | `mon_spr`, `mon_spr_hob`, `mon_spr_ogr` | Replaced as a whole. On vanilla cells they affect only captives of class 14 or higher. |
| monster sprites (1.5.2) | `monster_art` | The block of each monster type that the patch names is replaced as a whole. On vanilla cells it affects every captive, vanilla classes included, in the cells where it is drawn ([10.10](#1010-anal-scenes-places-vanilla-cells-and-where-art-is-not-drawn)). |
| sprites | `sprites.wall`, `sprites.wall_2` (mod cells only, [8.7](#87-sprites-and-the-wall-key)) | Also used to resolve `gnx:` keys inside the patch. |
| `human_spr` | `mode`, `base_body`, `phase_0`, `phase_1`, `phase_2`, `phase_3`, `phase_4`, and the intermission tables `phase_<name>` ([§23](#23-intermissions)) | Phases are merged ([12.3](#123-merge-rules-across-mods)). |
| `physical` | every required key of [9.1](#91-required-keys), plus `character_row`, `hand_frames`, `sp_spr`, `mon_placements`, `required_class`, `range_draw_func`, `scr_unoccupy` | Each given field replaces the old value, except `required_class` (merged). A new `scr_h` gets the cell's intermissions put in again, and switches independent places on or off ([11.5](#115-independent-places)). |

**Ignored in a patch** (no message): `category`, `locked`, `human_spr.default` and `human_spr.classes` (class_map content), `mon_spr_p0` … `mon_spr_ogr_p2`, every field from [9.10](#910-advanced-vanilla-pattern-fields), `slot_range`, `sign_y_base` and `sign_y_jitter`. Also the keys new in 1.5 for timing, intermissions and underground cells: `frames`, `speed`, `start_loops`, `ej_start`, `ej_hold`, `ej_holds`, `loop_scale`, `intermissions`, `transfer`, `fx_floor`, `underground`, `underground_gap`, the milk and birth keys of [§24](#24-underground-cells), `tent_spr`, `milk_spr`, `infant_spr` and `band_spr`.

> **When** a patch contains these keys, they do less than expected:
> - `physical.mon_positions` shifts the monsters but keeps the cell's own monster strip rows ([11.3](#113-mon_positions)).
> - `by_class` works only in **fixed-mode** cells: vanilla DAIRY (36), CHAINS (38) and L.SHRINE (39). On a base+class cell (WALL 1, G.BANG …) phases are not read at all.

### 12.3 Merge rules across mods

Several mods can patch the same cell; patches are applied in load order (alphabetical by folder).

- **`required_class`:** merged. New refs are added to the existing list (vanilla plus earlier mods), duplicates are dropped, and a ref that is not found is left out with the `required_class ref … not found` warning.
- **`by_class`:** merged per class key, so mod A's Witch entry and mod B's Queen entry both stay. For the same class key, the later mod's entry replaces the whole earlier one, `by_mon_type` included.
- **`spr_array` / `spr_c_array` in a phase:** kept when the patch phase leaves them out, replaced when it gives them.
- **Everything else:** the later mod wins; a later `layers` list, for example, replaces the earlier one completely.

### 12.4 Example: let the Witch into GIANT

```json
[
  {
    "h_type": 37,
    "physical": {
      "required_class": ["my_mod.Witch"]
    }
  }
]
```

GIANT (h_type 37) accepts only Selene (11) through its `required_class`; the patch makes the list `[11, Witch]`. That is all access needs, while a `clothing_giant` block alone does not open GIANT. Give the Witch a `clothing_giant` too ([§7](#7-clothing-maps-how-a-class-looks-in-each-cell)): without it GIANT draws her `clothing_standard`, which has no GIANT pose, so she shows the wrong frames.

### 12.4a Adding your classes to another mod's cell (extend)

New in GNX 1.5.2. A patch cannot add `class_map` art (`human_spr.classes` is ignored in a patch) and depends on load order. An `extend` entry can, for any order of the mods: a mod puts its characters into a `class_map` cell of another mod without editing that mod. For example, a recolour of Hathor (class 9) joins the underground cell T.PIT:

```json
[
  {
    "extend": "T_PIT.T.PIT",
    "sprites": {
      "bluecow_start_head": { "strip": "strips/bluecow_ug_start_head.png", "frames": 2, "loop": true, "xorig": 0, "yorig": 86 },
      "bluecow_idle_head": { "strip": "strips/bluecow_ug_idle_head.png", "frames": 2, "xorig": 0, "yorig": 86 }
    },
    "human_spr": {
      "classes": {
        "BlueCow": {
          "phase_0": {
            "spr_array": [-1, "gnx:bluecow_start_head", "gnx:bluecow_start_breast", -1, "gnx:bluecow_start_leg", -1, "gnx:bluecow_start_cape"],
            "spr_c_array": [-1, -1, -1, -1, -1, -1, -1]
          },
          "phase_1": {
            "spr_array": [-1, "gnx:bluecow_idle_head", "gnx:bluecow_idle_breast", -1, "gnx:bluecow_idle_leg", -1, "gnx:bluecow_idle_cape"],
            "spr_c_array": [-1, -1, -1, -1, -1, -1, -1]
          },
          "milk_spr": { "loop": "gnx:bluecow_milk_loop" },
          "infant_spr": "gnx:bluecow_egg",
          "tent_spr": { "start": "gnx:bluecow_tent_start", "loop": "gnx:bluecow_tent_loop", "ej": "gnx:bluecow_tent_ej" }
        }
      }
    }
  }
]
```

This is an entry of the recolour mod's own `cells.json`; the other phases and most sprites are left out here. **What it does:** the class `BlueCow` of this mod gets its own art in T.PIT, milk, egg and tentacle included, and can be put into the cell; T.PIT itself is not touched.

- **`extend`:** the cell, as `"<folder>.<cell name>"` (the cell's `name`, as quests name cells) or its `h_type`. The cell must use `human_spr` mode `class_map`; anything else is a mod error and nothing is added.
- **`human_spr.classes`:** entries written exactly as the cell's own ([10.5](#105-class_map)): phase and intermission tables, leg entries, and in an underground cell `milk_spr`, `infant_spr` and `tent_spr` ([Underground cells](#underground-cells-milk-and-newborn-per-class)). A class of your mod may be written without its folder (`"BlueCow"`); classes of other mods as `"<folder>.<name>"`, vanilla classes by number.
- **`sprites`:** your mod's sprites for these entries, loaded from your folder and your atlas. The cell's own sprites cannot be named here; a sprite it shares with you must be in your mod too.
- **Order does not matter:** extend entries wait until every cell of every mod is loaded, then go in (a second pass over the cells). For a cell of a map mod they go in once that mod loads. A cell of a mod that is not installed, or not loaded on this map, is only a log line, so the recolour works without T.PIT; a wrong name for a cell of an installed mod is a mod error.
- **Who can enter:** an added class can enter the cell. A cell with a `required_class` list gets the class added to it; an underground cell without one lets in the classes it has art for, the added ones included.
- **A class the cell already has keeps the cell's art:** `[GNX-WARN] Mod 'BlueCow': extend 'T_PIT.T.PIT': the cell already has art for class <id> (...); the cell's is kept ("replace": true replaces it)`. When two mods add the same class, the first in load order stays.
- **`"replace": true`** (next to `extend`): your entries replace the art the cell, or an earlier mod, has for those classes, with its tentacle, milk and newborn. This is for a mod that recolours a class the cell already has, for example an `override` of vanilla Hathor (class 9) in a cell with its own `"9"` entry. With several such mods, the last in load order wins.
- **Checks:** the strips follow the cell's frame counts, as the cell's own do; errors name the cell and your mod: `[GNX] ERROR: Cell 'T.PIT' from mod 'BlueCow': strip 'bluecow_loop_head' (human_spr.phase_2) has 4 frames, it needs 5 per row`. `milk_spr` and `infant_spr` are checked before your mod loads, as in an underground cell; a broken one stops your mod from loading.
- The log shows each added class: `[GNX] cell 'T.PIT' h=5875: mod 'BlueCow' adds class 2911 (BlueCow.BlueCow)`.
- GNX 1.5.1 does not know `extend`: such an entry has no `category` or `physical`, so it is skipped with a mod error and your class does not get into the cell.

### 12.5 Patching classes

Classes are patched in `classes.json`: an entry with `"override": true` and the `class_id` of an existing class (vanilla 0–13 or another mod's) is merged into it. The fields you give replace the old ones, the rest stays, and the log shows `[GNX] class_id <id> override (merge)`. Without `override`, `class_id` is ignored and the entry becomes a new class ([§6](#6-classes-classesjson)).

> **When** one mod refers to another, load order matters only for an override of its class or a patch of its cell: that mod must load earlier (alphabetically). Class refs in `required_class`, fixed-mode `by_class` and `class_map` work with any mod ([3.3](#33-load-order)).

---

## 13. Raid spawns and the trade shop

**In short:** `raid_spawns` makes your class appear as a raid enemy, so the player can capture units of it; `trade_stage` puts it in the raid trader's shop. Both are class keys in `classes.json`.

```json
{
  "name": "Witch",
  "raid_spawns": [
    { "stage": 0, "level": 1, "weight": 10, "min_lvl": 0, "max_lvl": 1 },
    { "stage": 2, "level": 2, "weight": 25, "min_lvl": 2, "max_lvl": 3 }
  ],
  "trade_stage": 1
}
```

**What this example does:**

- The first entry adds the Witch to the Village (stage 0), encounter level 1, as unit level 0 or 1 (`min_lvl`–`max_lvl`). Her chance is small: weight 10 against the vanilla total of 100.
- The second adds her to the Forest (stage 2), encounter level 2, at unit level 2–3, with a higher weight.
- `"trade_stage": 1` lets the trader offer her once the player has the Mountain stage.

### 13.1 Stages and encounter levels

Stages: `0` Village, `1` Mountain, `2` Forest, `3` Castle, `4` Tower. Each stage has the encounter levels `0`, `1` and `2`, the difficulty the player selects, which the game shows as lvl 1–3: `"stage": 2, "level": 1` is Forest lvl 2. They are **not** unit levels: `min_lvl`/`max_lvl` set the spawned unit's own level. Keep it 0–7: in stages 0–4 a number outside is not corrected (only a mod stage clamps it to 0–7). Quest conditions such as `stage_cleared` use the same stage numbers. Mods can add stages of their own, numbered after these; refer to them by name ([27](#27-raid-stages-raidsjson)).

Encounter level `0` is special:

- For stages 0–3, GNX **skips** level-0 entries and logs `[GNX] raid_spawn skipped level=0 class=<id> stage=<stage>`. Mods cannot add enemies to the first level of these stages. It keeps its vanilla enemies ([13.3](#133-how-weight-works)): the Village always sends one level-0 Peasant, the Mountain, Forest and Castle pick from their pools.
- In the Tower (stage 4), level 0 is the normal tower and level 1 the endless tower; both are allowed.

### 13.2 raid_spawns fields

`raid_spawns` is a list; each entry adds the class to one pool (one stage + encounter level).

| Key | What it means | Type | Default |
|---|---|---|---|
| `stage` | Raid location: 0–4, or a name: `"vanilla.FOREST"`, a mod stage `"my_mod.CRYPT"` ([27.3](#273-naming-stages)) | number or text | required |
| `level` | Encounter level: 1–2 for stages 0–3, 0–1 for stage 4, any level of a mod stage (0 included) | number | required |
| `weight` | How often the class is picked compared to the rest of the pool | number | `10` |
| `min_lvl` | Lowest unit level of a spawned unit | number | `0` |
| `max_lvl` | Highest unit level. Keep both between 0 and 7, with `min_lvl` ≤ `max_lvl`. | number | `1` |
| `condition` | Spawn only while this is true. Quest condition format ([QUESTS_SCHEMA.md](QUESTS_SCHEMA.md)), checked in your mod's state when an encounter is built. To keep a class out of raids until a quest unlocks it, use `{"type": "class_unlocked", "class": "my_mod.NAME"}` with the quest side effect `unlock_class` (and `lock_class`, new in 1.5.6, to take it out again). | object | always |
| `max_per_encounter` | Most units of this class in one encounter | number | unlimited |
| `ap_override` | `[HP, AP]` the unit adds to the encounter instead of `fap_mul × level` and `bap_mul × level` ([6.4](#64-raid-strength-and-pregnancy)). Exactly 2 numbers, otherwise ignored. **Ignored in the Tower**, where enemy HP and AP are fixed. | list | class values |

### 13.3 How weight works

For every enemy slot GNX picks one class from the pool. Its chance is its weight divided by the total weight of all classes that may appear right now (condition true, `max_per_encounter` not reached).

The vanilla pools add up to about 100, with single weights between 12 and 65:

| Stage | Level 0 (no mod entries) | Level 1 | Level 2 |
|---|---|---|---|
| 0 Village | one level-0 Peasant, always (no pool) | Peasant 50, Nun 50 | Peasant 30, Nun 50, Knight 20 |
| 1 Mountain | Peasant 35, Shaman 65 | Knight 50, Shaman 50 | Shaman 30, Knight 30, Warrior 40 |
| 2 Forest | Cleric 50, Knight 50 | Ranger 65, Cleric 35 | Samurai 30, Ranger 30, Cleric 40 |
| 3 Castle | Peasant, Cleric, Knight, Ranger 25 each | Nun 50, Samurai 50 | Peasant, Cleric, Knight, Ranger 17 each; Nun, Samurai 16 each |
| 4 Tower | Peasant to Warrior, 12 each (mod entries allowed) | the same as level 0 | — |

Example: the Witch in Village level 1 with weight 10 makes the pool total 110, so each enemy slot is a Witch with chance 10 / 110, about 9%. With weight 100 it would be 100 / 200 = 50%, and she would make up half of the enemies.

> **When** `stage` or `level` has numbers outside [13.1](#131-stages-and-encounter-levels), the entry goes into a pool the game never uses. GNX writes no warning.

> **When** no entry of a pool can be picked (all blocked by `condition` or `max_per_encounter`), the enemy becomes a level-0 Peasant.

> **When** a condition reads a state key not declared in `save_state.fields`, it compares against "no value" and is false. Declare every key used in conditions.

### 13.4 Boss spawn example

A rare, strong Witch, one per encounter, who appears only until she has been captured. `witch_state` is declared in `manifest.json` under `save_state.fields` with the value `0` ([4.3](#43-save_state)).

```json
{
  "name": "Witch",
  "raid_spawns": [
    {
      "stage": 2,
      "level": 2,
      "weight": 15,
      "min_lvl": 5,
      "max_lvl": 5,
      "condition": { "type": "state_equals", "key": "witch_state", "value": 0 },
      "max_per_encounter": 1,
      "ap_override": [150, 150]
    }
  ]
}
```

- She is added to Forest encounter level 2, at unit level 5.
- `condition` keeps her in the pool only while `witch_state` is `0`. Once your mod changes it ([§15](#15-bosses-cage-escape-and-tower)), she stops spawning here.
- `max_per_encounter: 1` prevents two Witches in one fight.
- `ap_override` makes her add 150 enemy HP and 150 AP, instead of `fap_mul × 5` and `bap_mul × 5`.

### 13.5 trade_stage

During raids the trader sells units to the player and buys the player's captives (class key `sell_lvl`, [Classes: milk_lvl and selling](#classes-milk_lvl-and-selling)). `trade_stage` (a raid stage, 0–4) adds your class to the offer from that stage on; other numbers are silently ignored. It can also name a mod stage ([27.3](#273-naming-stages)): the class is then offered once that stage is discovered, three times like the others, and the stage adds no trader slot. Without `trade_stage` the class is not sold.

- The trader has one slot per unlocked stage, at most 3.
- Each unlocked stage adds the vanilla trade class of each of its unlocked levels: Village Peasant, Nun, Knight; Mountain Shaman, Knight, Warrior; Forest Cleric, Ranger, Samurai; Castle and Tower Samurai. A class already in the pool is not added again. Every modded class with that `trade_stage` goes in **3 times**, so it is three times as likely as a single vanilla class.
- Each slot picks a random pool entry: slot 1 sells a level-0 unit for 100, slot 2 a level-1 unit for 200, slot 3 a level-2 unit for 300. Your class is not guaranteed on every visit.
- With 2 or more slots, while Bastet has not been bought yet, there is a 5% chance that one random slot sells a level-5 Bastet for 1000 instead.

---

## 14. Pregnancy and birth

**In short:** these class keys set how often a unit can get pregnant, her children's species, the troop type they join and the birth animation. `birth_class`, `birth_classes` and `birth_spr` work only for classes with ID 14 or higher.

```json
{
  "name": "Witch",
  "preg_c_override": 6,
  "birth_class": { "goblin": 2, "hobgoblin": 1, "tentacle": 0, "ogre": 3 },
  "birth_spr": {
    "birth_1": { "goblin": "gnx:witch_birth_1_goblin", "hobgoblin": "gnx:witch_birth_1_hobgoblin" },
    "bind_1": "gnx:witch_bind_1"
  }
}
```

**What this example does:**

- `"preg_c_override": 6`: each Witch can give birth 6 times.
- `birth_class`: goblin children join goblin troop type 2, hobgoblin children type 1, tentacle children type 0, ogre children type 3.
- `birth_spr`: in BIRTH 1 she has her own animation for goblin and hobgoblin children (vanilla for the others), and in BIND 1 always `witch_bind_1`. Other birth cells stay vanilla.

### 14.1 Pregnancy: preg_c_override and preg_mon_type_override

Each unit has a pregnancy counter: the pregnancies she has left. Each birth lowers it by 1, and at 0 she cannot get pregnant any more; `-1` means unlimited and is never lowered. She can get pregnant whenever the counter is not 0, in a cell that allows pregnancy.

| Key | What it means | Type | Default |
|---|---|---|---|
| `preg_c_override` | Starting value of the counter. `-1` = unlimited births. | number | random by unit level: 4–5 at level 0 up to 8–9 at level 4; 4–5 again at levels 5–7 |
| `preg_mon_type_override` | Species of every child, whoever bred her: `0` goblin, `1` hobgoblin, `2` tentacle, `3` ogre, or the name of a custom monster type (`"wolf"`, [28](#28-custom-monster-types-monstersjson); GNX 1.5.3). Another number is a mod error and the key is left out (new in 1.5). A name no mod declares is kept, with a warning in the log, and takes effect once the type exists; until then the father's type is kept. | number or text | species of the first monster in the cell |

Both keys also work on vanilla classes through `override` ([6.2](#62-override-changing-an-existing-class)). With `scr_unit: 1` ([6.3](#63-core-fields)) the counter slowly refills to its starting value.

### 14.2 birth_class: which troop the child joins

Every monster species has four troop types, 0–3: separate groups on the raid screen, each with its own count, level and raid skill. `birth_class` picks the type per species (see the example above).

| Key | What it means | Type | Default |
|---|---|---|---|
| `birth_class.goblin`, `.hobgoblin`, `.tentacle`, `.ogre`, and `.<type name>` for a custom monster type (GNX 1.5.3) | Troop type of children of that species. Rounded down and limited to 0–3; a species left out gets type 0. A number written as text is read; another value is a mod error and 0 is used. A list of four numbers (goblin, hobgoblin, tentacle, ogre) works too. | number 0–3 | `0` |

What the types do, from the game's skill descriptions. The names are the labels of GNX's SPAWN menu ([17.3](#173-built-in-menus-spawn-and-gnx-debug)), the same for every species; they are not the captive classes Warrior, Ranger and Shaman.

| Type | SPAWN name | Goblin | Hobgoblin | Tentacle | Ogre |
|---|---|---|---|---|---|
| 0 | Warrior | more food from raids | more gold from raids | mood rises after winning a raid | more front-formation skill stacks |
| 1 | Ranger | chance for monsters not to die | higher capture chance | chance of milk after capturing | more back-formation skill stacks |
| 2 | Mage | front-formation AP increase | caravan speed increase | captured units may get one more star | more rare-star units spawn |
| 3 | Shaman | higher item chance | back-formation AP increase | more gold and food from raids | front- and back-formation AP increase |

In the game's words, a skill works only for troops in the formation, and every troop there adds to its *stack*: the higher the stack, the stronger the skill (a higher skill level adds more per troop). The *caravan* is the raid cart. A *star* is a unit's rank (1–5 stars, as in the RANK selector), so rare-star units are captives or enemies of a high rank.

For comparison, vanilla goblin children of a Peasant are type 0, those of a Knight type 2.

> **When** a class with ID ≥ 14 has **neither** `birth_class` nor `birth_classes`, its children join troop type 0 of their species, and the log says `[GNX-WARN] class <id> has no birth_class: newborns are monster class 0` (before 1.5 such a class produced no offspring at all). Give a modded class a `birth_class` to choose.

### 14.3 birth_classes (old format)

The older form is a list of four numbers in species order (goblin, hobgoblin, tentacle, ogre):

```json
{ "name": "Witch", "birth_classes": [2, 1, 0, 3] }
```

If both are present, `birth_class` wins. Prefer it. GNX makes `birth_classes` four entries long and turns every entry that is not a number from 0 to 3, such as a class name, into 0, with a warning like `[GNX-WARN] class <id> birth_classes: 3 entries instead of 4 (entries are monster classes 0-3); now <list>`. Before 1.5 such a list crashed the game at birth.

### 14.3.1 Breeding keys: always_preg, birth_class_by_father, birth_count, milk_by_father

New in 1.6.1. Four class keys for breeding rules. Monster types are written by name: `goblin`, `hobgoblin` (or `hob`), `tentacle`, `ogre`, or a custom type ([§28](#28-custom-monster-types-monstersjson)).

```json
{
  "name": "Bastet",
  "preg_mon_type_override": "goblin",
  "always_preg": true,
  "birth_class_by_father": { "goblin": 0, "hob": 1, "ogre": 2, "tentacle": 3 },
  "birth_count": { "min": 5, "max": 10, "chance": 25 },
  "milk_lvl": 1,
  "milk_by_father": { "hobgoblin": 1, "ogre": 2, "tentacle": -1 }
}
```

**What this example does:** every pregnancy succeeds; every child is a goblin, whose troop type follows the father (a hobgoblin father gives troop 1, an ogre father troop 2); each birth gives 5 children, then a 6th at 25 %, a 7th at 25 % and so on up to 10 (the first failed roll ends it); her milk is level 1, level 2 after a hobgoblin and level 3 after an ogre.

| Key | What it means | Type | Default |
|---|---|---|---|
| `always_preg` | `true`: every pregnancy roll succeeds, as the game's Morrigan. | true / false | `false` |
| `birth_class_by_father` | Monster type of the father -> troop type 0–3 of the child. Checked before `birth_class` ([14.2](#142-birth_class-which-troop-the-child-joins)), which still decides for a father the table does not list. The father is the monster that made her pregnant, kept even when `preg_mon_type_override` changes the child's type; in a tentacle or underground cell he is the tentacle. He is kept only for classes with `birth_class_by_father` or `milk_by_father`. | object | none |
| `birth_count` | Children per birth: a number, or `{ "min", "max", "chance" }`: `min` children, then each next one up to `max` with `chance` % (the first failed roll ends it). 1–20. How many births she has is still `preg_c_override` ([14.1](#141-pregnancy-preg_c_override-and-preg_mon_type_override)). The birth animation and the newborn's prop show once. | number or object | 1 |
| `milk_by_father` | Monster type of the father -> an offset (-4 to 4) added to her milk level (`milk_lvl`), kept in 0–4. The father of her current pregnancy, or of the last one once she has given birth; none before her first pregnancy. | object | none |

- These keys are for mod classes (class ID 14 and up). `birth_class_by_father`, like `birth_class`, is not read for the game's own classes.
- A save from before 1.6.1 has no father on a pregnancy already running: that child takes `birth_class`.
- Every captive, of any class, counts how often she got pregnant and how often she gave birth. Her hover window in a cell or the prison shows `BRED n  BIRTHS n` once one of them is above 0. The counts are saved with her (`gnx_bred`, `gnx_births` in her unit data); a captive from an older save starts at 0.

### 14.4 birth_spr: birth animations

At a birth the game draws a birth sprite over the cell (the newborn appearing). `birth_spr` replaces it for your class in these vanilla cells (example in [§14](#14-pregnancy-and-birth)); missing keys use the vanilla sprite.

| Key | Cell | Value | Frames per skin (× 3 for a normal class) |
|---|---|---|---|
| `birth_1` | BIRTH 1 (5) | object with `goblin`/`hobgoblin`/`tentacle`/`ogre` sprites, and a custom type's name (GNX 1.5.3) | 6 |
| `birth_2` | BIRTH 2 (12) | object like `birth_1` | 6 |
| `bind_1`, `bind_2` | BIND 1 (27), BIND 2 (28) | one sprite for all species | 5 |
| `t_wall_1`, `t_wall_2`, `t_wall_3` | T.WALL 1 (31), T.WALL 2 (32), T.WALL 3 (29) | one sprite | 6 |
| `giant` | GIANT (37) | one sprite | 6 in total, no skin blocks |

How the frames are used:

- One block per skin tone (a special class: one block); its first frames play during labour, the rest at the birth.
- **BIRTH 1** stops on frame 5 of the block until the player clicks the newborn, so its block has 6 frames.
- **BIRTH 2** adds the child the moment frame 5 is reached and never shows that frame, but the block is still 6 frames long, because the game moves to the next skin by 6 frames.
- **BIND 1/2** (5-frame blocks) and **T.WALL 1/2/3** (6-frame blocks) add the child at the end of the block. **GIANT** uses 6 frames without skin blocks.

Values are `gnx:` sprites or vanilla sprite names. `birth_1` and `birth_2` must be objects, the other keys single sprites.

> **When** the cell is not one of these eight vanilla cells, or the class ID is below 14, `birth_spr` has no effect.

---

## 15. Bosses: cage escape and tower

**In short:** two class keys make a class behave like a boss. `post_raid.cage_escape` gives captured units a chance to escape from your cage after each won raid, and `tower_boss_condition` lets the class appear as a Tower boss. Both are usually driven by a state key, so the story can move on.

A full boss setup for the Witch. The state keys in `manifest.json` (relevant part only):

```json
{
  "save_state": {
    "version": 1,
    "fields": { "witch_state": 0, "witch_escapes": 0 }
  }
}
```

The same Witch class entry in `classes.json`: add these keys to the object that already holds the `raid_spawns` of [13.4](#134-boss-spawn-example). A second entry named Witch without `override` would become a separate class.

```json
{
  "name": "Witch",
  "post_raid": {
    "cage_escape": {
      "condition": { "type": "state_equals", "key": "witch_state", "value": 0 },
      "base_chance": 0,
      "over_diff_scale": 300,
      "counter_key": "witch_escapes",
      "popup": "witch_escaped",
      "on_escape_event": "witch_hint",
      "escape_event_threshold": 2,
      "on_survive_state": { "key": "witch_state", "value": 1 },
      "on_survive_event": "witch_captured"
    }
  },
  "tower_boss_condition": { "type": "state_equals", "key": "witch_state", "value": 1 }
}
```

**What this example does:**

- While `witch_state` is `0`, the Witch spawns as a level-5 boss in the Forest ([13.4](#134-boss-spawn-example)), and after every won raid GNX checks each Witch in the cage for an escape.
- If she escapes: she leaves the cage, popup `witch_escaped` shows, `witch_escapes` rises by 1, and from the 2nd escape on the event `witch_hint` fires.
- If she stays, `witch_state` becomes `1` and the event `witch_captured` fires. That stops the raid spawn and the escape check and makes the tower condition true, so from then on she can appear as a Tower boss.
- The popup and events are defined in your `quests.json` (`popups`, `events`, [QUESTS_SCHEMA.md](QUESTS_SCHEMA.md)) and written **without** the folder name; GNX adds `my_mod.` itself.

### 15.1 cage_escape fields

All keys are inside `"post_raid": { "cage_escape": { ... } }`.

| Key | What it means | Type | Default |
|---|---|---|---|
| `condition` | The check runs only while this is true. Quest condition format ([QUESTS_SCHEMA.md](QUESTS_SCHEMA.md)), checked in your mod's state. | object | always |
| `base_chance` | Raises (negative: lowers) the escape chance ([15.2](#152-escape-chance)). | number | `0` |
| `over_diff_scale` | How strongly the player's raid power changes the chance ([15.2](#152-escape-chance)). | number | `300` |
| `counter_key` | State key raised by 1 on every escape | text | none |
| `popup` | Popup from your `quests.json` `popups`, shown on escape. A name that is not found is shown as text (with `my_mod.` in front). | text | none |
| `on_escape_event` | Event fired on every escape once the counter has reached the threshold. **Needs `counter_key` and `escape_event_threshold`.** | text | none |
| `escape_event_threshold` | Counter value from which `on_escape_event` fires | number | none |
| `on_escape_state` | `{ "key": ..., "value": ... }` set when she escapes | object | none |
| `on_survive_state` | `{ "key": ..., "value": ... }` set when she does not escape | object | none |
| `on_survive_event` | Event fired when she does not escape | text | none |

Every check logs a `[GNX-ESCAPE]` or `[GNX-SURVIVE]` line with the power ratio, the roll and the threshold.

**Prefix rules.** How to write the name of a popup or event from your `quests.json`:

| Where | Write it | Example |
|---|---|---|
| `cage_escape`: `popup`, `on_escape_event`, `on_survive_event` | without the folder name; GNX adds `my_mod.` | `"witch_hint"` |
| `tools.json`: the popup texts of [17.4](#174-buttons), the `popup` action, `fire_event` | with the folder name; GNX adds nothing | `"my_mod.witch_hint"` |

### 15.2 Escape chance

GNX compares the player's raid strength with the enemy strength of the stage level just played:

`power ratio = (player raid HP + AP) ÷ (enemy HP + AP)`

Then it rolls two numbers from 1 to 100, **R1** and **R2**. She escapes if:

`R1 ≤ base_chance + R2 − over_diff_scale + over_diff_scale × (power ratio − 1)`

With the defaults (`base_chance` 0, `over_diff_scale` 300) the chance is 50% when the player is exactly twice as strong as the enemies, and it changes quickly around that point:

| Power ratio | 1.0 | 1.5 | 1.7 | 1.8 | 1.9 | 2.0 | 2.1 | 2.2 | 2.3 or more |
|---|---|---|---|---|---|---|---|---|---|
| Defaults (0 / 300) | 0% | 0% | 0.6% | 8% | 25% | 50% | 76% | 92% | ~100% |
| `over_diff_scale: 100` | 0% | 13% | 25% | 32% | 40% | 50% | 60% | 68% | 75% |
| `base_chance: 20` | 0% | 0% | 5% | 18% | 41% | 68% | 88% | 98% | 100% |

- A lower `over_diff_scale` flattens the curve; at `0` the power ratio does not matter at all.
- `base_chance` shifts it: with `over_diff_scale: 0`, `0` gives about 50%, `50` about 88%, `100` always (handy for testing).

### 15.3 tower_boss_condition

```json
{ "name": "Witch", "tower_boss_condition": { "type": "state_equals", "key": "witch_state", "value": 1 } }
```

While this condition (quest format, checked in your mod's state) is true, the class is in the Tower's boss pool. Without it the class is never a Tower boss.

- Each of the 5 enemies of a Tower fight has a 5% chance (plus a skill bonus) to be a level-6 boss, picked at random from the pool; the same boss can appear twice.
- The vanilla pool holds Hathor (9), Lilith (8), Bastet (13), Morrigan (12), Nyx (10) and Selene (11), each once unlocked. Your class joins with the same chance as each.
- This works in both Tower pools (encounter level 0 and 1). Before Lilith has been beaten, Tower level 0 is a fixed fight against Lilith alone, with no other bosses.

> **When** the escape check runs, it covers **every** unit of the class in the cage after **every** won raid, while `condition` is true, not just the last one captured. An escaped unit is gone for good, and `on_survive_state`/`on_survive_event` repeat until the condition becomes false (as in the example). The condition is checked separately for each unit, so a state change by one unit applies to the next: once the first Witch survives and sets `witch_state` to 1, the others in the cage no longer pass the check.

> **When** an event or popup name is written with the folder prefix (`"my_mod.witch_hint"`), GNX adds it again and looks for `my_mod.my_mod.witch_hint`, so nothing happens. Only the mod's own popups and events can be used here.

> **When** the defaults are kept, escape is impossible while the player is less than about 1.7 times as strong as the enemies. Raise `base_chance` or lower `over_diff_scale` for escapes in close fights.

---

## 16. Special classes and monster sprite overrides

**In short:** three advanced class features. `is_special` turns a class into a "special" class like Lilith or Nyx (one skin tone, full-body sprite tables). `gb1_breast_d2` is an extra breast sprite for one G.BANG cell. `mon_spr_overrides` replaces the **monster** sprites that some vanilla cells draw for your class. Since 1.5.2 `monster_art` does that for every monster sprite, by address ([16.7](#167-monster_art-by-class-and-for-all-monsters)); the old keys of 16.4 to 16.6 and 16.11 keep working.

```json
{
  "name": "Queen",
  "is_special": true,
  "has_hair": false,
  "gb1_breast_d2": "gnx:q_gb_breast_d2",
  "clothing_standard": {
    "max_row": 4,
    "phase_1": {
      "spr_array": [-1, "gnx:q_idle_head", "gnx:q_idle_breast", "gnx:q_hand", "gnx:q_idle_leg", "gnx:q_idle_legp", -1],
      "spr_c_array": [-1, -1, "gnx:q_idle_breast_c", "gnx:q_hand_c", "gnx:q_idle_leg_c", "gnx:q_idle_legp_c", -1]
    },
    "phase_2": {
      "spr_array": [-1, "gnx:q_loop_head", "gnx:q_loop_breast", "gnx:q_hand", "gnx:q_loop_leg", "gnx:q_loop_legp", -1],
      "spr_c_array": [-1, -1, "gnx:q_loop_breast_c", "gnx:q_hand_c", "gnx:q_loop_leg_c", "gnx:q_loop_legp_c", -1]
    }
  },
  "mon_spr_overrides": { "patrol": "gnx:q_ogre_patrol", "goblin_giant_body_alpha": "gnx:q_gob_giant_alpha", "goblin_giant_body_line": "gnx:q_gob_giant_line" }
}
```

**What this example does:**

- `"is_special": true`: one skin tone and full-body tables ([7.7](#77-special-class-tables-spr_array-and-spr_c_array)).
- `"max_row": 4`: her standard tables are used only in the first four standard cells (WALL 1, WALL 2, T.FRAME 1, MILK 1) ([16.2](#162-clothing_standardmax_row)).
- `gb1_breast_d2`: her breast sprite in G.BANG 2 when a second monster joins ([16.3](#163-gb1_breast_d2)).
- `mon_spr_overrides`: another ogre walking sprite when it carries her (`patrol`), and her own goblin body and outline in the GIANT loop.

### 16.1 What is_special changes

| Area | Normal class | Special class |
|---|---|---|
| Skin tones | 3 (random per unit) | 1 |
| Body | shared base body + your clothes | your full body (`spr_array`) + clothes (`spr_c_array`) |
| Clothing format | leg-based maps (`start/idle/loop` in big cells) | tables per phase; big cells use `phase_0/1/2` |
| `naked_*`, `hand_color` | used | not used (the hand is slot `[3]`) |
| Frame counts | standard idle 90, loop 225; tent idle 42, loop 105, birth 42; hand 6 | a third: standard 30 / 75; tent 14 / 35 / 14; hand 2 |
| `clothing_standard.max_row` | ignored | available ([16.2](#162-clothing_standardmax_row)) |
| Ogre carry | head + base + hair sprites | `carry_head` is the whole body (8 frames); without it nothing is drawn |
| LILITH SHRINE | vanilla monster touch/enter overlays drawn | goblin/hobgoblin touch and enter and the ogre enter are **not** drawn without overrides |
| Spawn buttons in tools ([§17](#17-tools-toolsjson)) | unit level 0–4, or 6 (CLONE) ([`create_unit`](#176-action-reference)) | unit level 5, or 6 / 7 (CLONE / SPECIAL) when the RANK selector or `level` asks for them |
| GIANT without the needed `clothing_giant` phase | uses `clothing_standard` | no new sprites for that phase |

Big-cell frame counts follow the vanilla big-cell sprites ([5.6](#56-frame-counts)). `is_special` does **not** change drop pools, spawn limits or raid strength.

### 16.2 clothing_standard.max_row

A standard strip holds one block ("row") per standard cell, in `h_type` order. `max_row` lets a special class supply only the first rows: from row `max_row` on (that row included), GNX skips the class's tables. In vanilla cells the row is `h_type − 1`:

| Row | Cell | Row | Cell | Row | Cell |
|---|---|---|---|---|---|
| 0 | WALL 1 | 5 | BJ 1 | 10 | DRINK |
| 1 | WALL 2 | 6 | WALL 3 | 11 | BIRTH 2 |
| 2 | T.FRAME 1 | 7 | WALL 4 | 12 | PRONE 1 |
| 3 | MILK 1 | 8 | M.PRESS 1 | 13 | RIDE |
| 4 | BIRTH 1 | 9 | DISPLAY | 14 | FOREPLAY |

So `"max_row": 4` covers rows 0–3; BIRTH 1 and every later cell are skipped.

Skipped cells use the game's own code: for an override of a vanilla special class (8–13) they keep the vanilla sprites, but a **modded** class has none there, so keep it out (for example with `only_listed_cells`, [6.3](#63-core-fields)).

> **When** the cell is a custom cell, the row is its `character_row` ([§9](#9-the-physical-block-how-a-cell-behaves)), default 0, so it is skipped only when `character_row` is `max_row` or higher.

### 16.3 gb1_breast_d2

| Key | What it means | Type | Default |
|---|---|---|---|
| `gb1_breast_d2` | Breast sprite in the cell the game calls **G.BANG 2** (`h_type` 18) while its second monster position is occupied, drawn with the normal breast layer's frame number. | sprite | the class's normal breast sprite |

The "gb1" comes from the game's internal `gb_1` sprites of G.BANG 2. In vanilla, Hathor, Bastet, Morrigan, Nyx and Lilith have their own version. The key works for any class, and also replaces Lilith's (class 8) through an override.

### 16.4 mon_spr_overrides: how it works

Some vanilla cells pick monster sprites by captive class, for example a different goblin pose for Hathor. `mon_spr_overrides` lets your class do the same: an object of `"key": sprite` pairs, with `gnx:` sprites or vanilla sprite names.

- **Only classes with ID ≥ 14**; vanilla classes ignore it, even through `override`.
- **Only the vanilla cells listed below.** In your own cells use the cell's `monster_art` ([§10](#10-cell-sprites-human_spr-and-monster_art)) or the old `mon_spr`.
- **`-1` is dropped.** Keys with `-1` (or a sprite that cannot be found) are removed when the class loads, so the vanilla sprite is drawn. To hide a sprite, use a fully transparent one.
- **Give `_alpha` and `_line` keys as a pair.** Monsters are a fill (`alpha`, drawn with the player's monster-transparency setting) plus an outline (`line`). With only the alpha, GNX looks for the outline by name (`..._alpha` → `..._line`), which never works for mod sprites, so the monster has no outline. For the giant head and the G.BANG 2 extra goblin, a missing line keeps the **vanilla** outline over your fill. The dairy `_line` keys are read only with their `_alpha` key.
- **Match the vanilla frame layout**: each override uses the frame numbers of the vanilla sprite it replaces.

In key names, `pen` is the penis layer, `touch` the monster's hands on the captive, `enter` the penetration overlay; `hand` and `head` are separately drawn monster parts.

### 16.5 Override keys that work

In the tables, "body" means body fill (`_alpha`) and outline (`_line`); "loop" includes the ejaculation.

**LILITH SHRINE (`h_type` 39)**, a fixed-mode Lilith cell; patch its `required_class` to use it with your class ([§12](#12-patching-vanilla-cells-and-classes)).

| Key | Monster | Replaces |
|---|---|---|
| `goblin_shrine_start_body_alpha` / `goblin_shrine_start_body_line` | goblin | body, start |
| `goblin_shrine_start_hand_alpha` / `goblin_shrine_start_hand_line` | goblin | hand, start |
| `goblin_shrine_start_pen` | goblin | pen, start |
| `goblin_shrine_body_alpha` / `goblin_shrine_body_line` | goblin | body, loop |
| `goblin_shrine_touch`, `goblin_shrine_enter` | goblin | touch, enter, loop |
| `hobgoblin_shrine_start_body_alpha` / `hobgoblin_shrine_start_body_line` | hobgoblin | body, start |
| `hobgoblin_shrine_start_hand_alpha` / `hobgoblin_shrine_start_hand_line` | hobgoblin | hand, start |
| `hobgoblin_shrine_start_pen` | hobgoblin | pen, start |
| `hobgoblin_shrine_body_alpha` / `hobgoblin_shrine_body_line` | hobgoblin | body, loop |
| `hobgoblin_shrine_touch`, `hobgoblin_shrine_enter` | hobgoblin | touch, enter, loop |
| `ogre_shrine_start_alpha` / `ogre_shrine_start_line` | ogre | body, start |
| `ogre_shrine_start_pen` | ogre | pen, start |
| `ogre_shrine_loop_alpha` / `ogre_shrine_loop_line` | ogre | body, loop |
| `ogre_shrine_loop_enter` | ogre | enter, loop |
| `shrine_bg`, `shrine_dirt`, `shrine_sign` | cell | background (layer type 0), dirt (12), sign above the cell (1) |

Two more keys exist only for this cell:

- `shrine_loop_hand`: the class's loop hands, drawn in the breast layer (type 6) **under** the breast sprite while a monster is in the cell and the loop runs. Vanilla does this only for Lilith; without the key a modded class's arms vanish during the loop.
- `shrine_loop_hand_c` (optional): used instead while that layer shows its clothed variant; otherwise `shrine_loop_hand` is used.

```json
{
  "name": "Witch",
  "mon_spr_overrides": { "shrine_loop_hand": "gnx:shrine_loop_hand", "shrine_loop_hand_c": "gnx:shrine_loop_hand_c" }
}
```

Declare both in the class's `sprites` as full-canvas strips with the canvas size, frame count and origin of the breast strip the class uses in the shrine loop.

**GIANT (`h_type` 37)**

| Key | Monster | Replaces |
|---|---|---|
| `goblin_giant_start_body_alpha` / `goblin_giant_start_body_line` | goblin | body, start |
| `goblin_giant_start_pen` | goblin | pen, start |
| `goblin_giant_body_alpha` / `goblin_giant_body_line` | goblin | body, loop |
| `goblin_giant_pen`, `goblin_giant_touch`, `goblin_giant_enter` | goblin | pen, touch, enter, loop |
| `goblin_giant_head_alpha` / `goblin_giant_head_line` | goblin | head that the GIANT cell draws itself, later in the act |
| `hobgoblin_giant_start_body_alpha` / `hobgoblin_giant_start_body_line` | hobgoblin | body, start |
| `hobgoblin_giant_start_pen` | hobgoblin | pen, start |
| `hobgoblin_giant_body_alpha` / `hobgoblin_giant_body_line` | hobgoblin | body, loop |
| `hobgoblin_giant_pen`, `hobgoblin_giant_touch`, `hobgoblin_giant_enter` | hobgoblin | pen, touch, enter, loop |
| `hobgoblin_giant_head_alpha` / `hobgoblin_giant_head_line` | hobgoblin | head drawn by the cell |
| `ogre_giant_start_alpha` / `ogre_giant_start_line` | ogre | body, start |
| `ogre_giant_start_pen` | ogre | pen, start |
| `ogre_giant_loop_alpha` / `ogre_giant_loop_line` | ogre | body, loop |
| `ogre_giant_loop_pen`, `ogre_giant_loop_touch` | ogre | pen, touch, loop |
| `giant_cloth` | cell | cloth overlay drawn over the captive (vanilla only for Selene) |

**DAIRY (`h_type` 36)**, a fixed-mode Hathor cell; patch it to use it with your class.

| Key | Monster | Replaces |
|---|---|---|
| `goblin_dairy_body_alpha` / `goblin_dairy_body_line` | goblin | body |
| `goblin_dairy_touch` | goblin | touch |
| `hobgoblin_dairy_body_alpha` / `hobgoblin_dairy_body_line` | hobgoblin | body |
| `hobgoblin_dairy_touch` | hobgoblin | touch |
| `dairy_blink` | cell | eye-blink sprite (1 frame); vanilla has one only for Hathor, so other classes do not blink without it |

**DRINK (`h_type` 11)**

| Key | Monster | Replaces |
|---|---|---|
| `goblin_drink_touch` | goblin | touch |
| `goblin_drink_draw` | goblin | the drinking goblin the cell draws on the breast layer |

**G.BANG 2 (`h_type` 18; the keys say "gb1")**

| Key | Monster | Replaces |
|---|---|---|
| `ogre_touch` | goblin | touch overlay; despite the name, used while goblins are in the cell |
| `goblin_gb1_draw_body_b` / `goblin_gb1_draw_body_l` | goblin | body fill / outline of the extra goblin drawn while the second position is occupied |

**CHAINS (`h_type` 38)**, a fixed-mode Morrigan cell; patch it to use it with your class.

| Key | Monster | Replaces |
|---|---|---|
| `ogre_chain_body` | ogre | body, once per occupied position (one frame row per position) |
| `ogre_chain_extra` | ogre | extra layer while the second position is occupied |

**Ogre carry (DISPLAY_B, `h_type` 24):** `patrol` replaces the ogre's walking sprite while it carries a unit of this class ([6.5](#65-ogre-carry-sprites)).

### 16.6 Override keys that GNX reads but does not apply

GNX gives every vanilla cell a built-in monster sprite table for modded classes, with the game's default sprites. The keys below are checked only when that table has not picked a monster body, which in vanilla cells never happens, so **they have no visible effect**:

| Cell | Keys |
|---|---|
| G.BANG 2 (18) | `goblin_gb1_body`, `hobgoblin_gb1_body` |
| G.BANG 1 (19) | `goblin_gb2_body`, `goblin_gb2_enter` |
| G.BANG 3 (23) | `goblin_gb3_hand`, `goblin_gb3_enter`, `hobgoblin_gb3_hand`, `hobgoblin_gb3_enter` |
| Standard cells, goblin | `goblin_wall_touch_start`, `goblin_wall_touch_loop`, `goblin_wall_enter_loop`, `goblin_wall_touch_ej`, `goblin_wall_enter_ej` |
| WALL 1–4 in anal mode, goblin | `goblin_wall_touch_anal_start`, `goblin_wall_touch_anal_loop`, `goblin_wall_enter_anal_loop`, `goblin_wall_touch_anal_ej`, `goblin_wall_enter_anal_ej` |
| Standard cells, hobgoblin | `hobgoblin_wall_body_start`, `hobgoblin_wall_hand_start`, `hobgoblin_wall_touch_loop`, `hobgoblin_wall_enter_loop`, `hobgoblin_wall_touch_ej`, `hobgoblin_wall_enter_ej`, `hobgoblin_wall_touch_anal_loop`, `hobgoblin_wall_enter_anal_loop` |
| Cells without their own ogre sprites | `ogre_wall_body_start`, `ogre_wall_body_loop` |

To change monster sprites there, patch the cell's `mon_spr`, `mon_spr_hob` or `mon_spr_ogr` ([§12](#12-patching-vanilla-cells-and-classes), format in [Appendix C](#appendix-c-old-monster-keys)). That affects **every** modded class in the cell. This stays true for the old keys. For the monster sprites that these cells draw, `monster_art` has addresses ([16.7](#167-monster_art-by-class-and-for-all-monsters)), such as `goblin.standard.loop.touch`, and a cell's own `monster_art` works in the cells of [10.10](#1010-anal-scenes-places-vanilla-cells-and-where-art-is-not-drawn) that draw it.

> **When** G.BANG keys are chosen, mind the numbers: `gb1` keys belong to `h_type` 18, shown as **G.BANG 2**; `gb2` keys to `h_type` 19, shown as **G.BANG 1**.

> **When** a key is misspelled, or its `gnx:` sprite is missing from `sprites`, the override is silently ignored and the vanilla sprite is drawn. Check the sprite load lines in `gnx_debug.txt`.

> **When** DAIRY, CHAINS or LILITH SHRINE get overrides, they matter only if the class can enter: in vanilla these cells accept only Hathor, Morrigan and Lilith, so patch `required_class` first ([§12](#12-patching-vanilla-cells-and-classes)).


### 16.7 monster_art by class and for all monsters

`monster_art` (new in 1.5.2) replaces vanilla monster sprites by an address instead of by sprite name. In a class it applies to the captives of that class; in the manifest (**global** scope) it applies to every captive. Cells have their own form of the key ([10.8](#108-monster_art-monster-sprites-in-a-cell)).

> **Custom monster types** ([28](#28-custom-monster-types-monstersjson)) have no address here. Naming one (`"wolf"`) in class or manifest `monster_art` is a mod error, `monster_art: unknown monster 'wolf'`: only a cell's `monster_art` takes the name. A wolf that is `like` a goblin draws goblin art wherever it has no block of its own, so `goblin.*` here re-skins it too.

> **A swap changes a sprite everywhere it is drawn.** An address names the vanilla sprites it swaps, and the game draws many of them in more than one place. A `loop` address also changes the ejaculation (`ej`), the intermissions and the pose a monster has when it reaches the cell, wherever those phases draw the same sprite. For example `goblin.standard.loop.body.leg_1` swaps `spr_h_goblin_body_loop_v1_alpha`, and the game also draws that sprite in `ej`, `ej_end`, `loop_ej` and `start_loop`; `spr_h_goblin_pen_loop` is drawn in `loop` and `ej`; `leg_0` and `leg_1` of a goblin share one sprite, so they share one address. A few addresses are drawn by another monster: `spr_h_ogre_touch_loop` is drawn by goblins in G.BANG only, so its address is `goblin.gbang_1.loop.touch.any`. The address list ([16.9](#169-address-list)) names, for every address, the other phases and monsters that draw its sprites. Art for a sprite shared this way must fit every place it is drawn.

```json
{
  "name": "Witch",
  "sprites": {
    "witch_gob": { "strip": "strips/witch_gob.png", "frames": 75 },
    "witch_gob_l": { "strip": "strips/witch_gob_l.png", "frames": 75 }
  },
  "monster_art": {
    "goblin": {
      "standard": {
        "loop": {
          "body": { "leg_1": { "fill": "gnx:witch_gob", "line": "gnx:witch_gob_l" } },
          "pen": "none"
        }
      }
    }
  }
}
```

**What this example does:** on a Witch, the goblin's standard loop body for leg pose 1 uses the mod's strips (the fill and its outline as one pair, 75 frames like the vanilla strip), and the goblin's pen is not drawn. Because `spr_h_goblin_body_loop_v1_alpha` and the pen `spr_h_goblin_pen_loop` are also drawn in the ejaculation and the intermissions, the Witch's goblin has the new body and no pen there too.

**Global scope** is written in the manifest, as the object itself or as the name of a JSON file, like `sprite_replace` ([5.9](#59-replacing-game-sprites-sprite_replace)). It has its own `sprites`:

```json
{
  "name": "Goblin Re-skin",
  "version": "1.0.0",
  "compatible_game_versions": ["1.40"],
  "min_gnx_version": "1.5.2",
  "monster_art": "monster_art.json"
}
```

`monster_art.json`:

```json
{
  "sprites": { "gob_loop": { "strip": "strips/gob_loop.png", "frames": 75 } },
  "goblin": {
    "standard": { "loop": { "body": { "any": "gnx:gob_loop" } } },
    "world": {
      "idle": "world/gob_idle.png",
      "walk": { "strip": "world/gob_walk.png", "frames": 10, "xorig": 32, "yorig": 60 }
    }
  }
}
```

**What this example does:** every goblin's standard loop body (all leg variants) uses `gob_loop`, whoever the captive is. The `world` block changes how goblins stand and walk ([16.8](#168-world-art-how-monsters-stand-walk-and-carry)).

**The address.** A path of keys, from the monster down to the part:

```
monster . family . [anal .] phase . part [. variant]
```

| Level | Keys |
|---|---|
| monster | `goblin`, `hobgoblin`, `ogre` |
| family | `standard`, `giant`, `shrine`, `dairy`, `drink`, `gbang_1`, `gbang_2`, `gbang_3` (not every monster has every family; the list in [16.9](#169-address-list) is the truth) |
| phase | `start`, `loop`, `ej`; the others have no address of their own, their sprites are the ones the `loop` addresses swap |
| part | `body`, `hand`, `head`, `pen`, `touch`, `enter` |
| variant | `leg_0`, `leg_1`, `leg_2`, `any`, `cow` (Hathor), `lilith`, `nyx`, `morrigan`, `cat` (Bastet) |

- **Families name the vanilla art, not a cell.** `standard` is the art of the ordinary cells; `giant`, `shrine`, `dairy` and `drink` are the art of GIANT, LILITH SHRINE, DAIRY and DRINK; `gbang_1`, `gbang_2` and `gbang_3` follow the game's sprite names `gb_1`, `gb_2` and `gb_3`, where, as in [16.6](#166-override-keys-that-gnx-reads-but-does-not-apply), `gb_1` is the cell shown as G.BANG 2 (h_type 18), `gb_2` G.BANG 1 (19) and `gb_3` G.BANG 3 (23). A cell that draws another sprite is not affected.
- **`anal`** goes inside the family: `goblin.standard.anal.loop.body.any`. Only the families and phases that have anal sprites in the list accept it.
- **`any` means the leg sprites only.** It never changes class-shaped art (`cow`, `lilith`, `nyx`, `morrigan`, `cat`), so a global re-skin does not put a normal body on the Cow. Class-shaped addresses are written explicitly. They are valid in global scope and in the matching vanilla class's `override` ([6.2](#62-override-changing-an-existing-class)); on any other class they are a mod error, because they would never fire.
- **Parts with no variants end at the part:** `pen`, and `head`, for instance `goblin.standard.loop.pen`. A plain sprite, a pair or a list for a part that has variants means `any`.
- **`goblin.standard` has no `leg_0`:** leg 0 and leg 1 share one vanilla sprite, so write `leg_1`. `leg_0` there is a mod error (`no address ...`). Hobgoblin and ogre bodies, and the two `gbang` bodies that have one, have their own `leg_0`.
- **An address that is not in the list is a mod error** (`no address goblin.standard.loop.body.leg_0`). The list holds only the addresses this release implements, so a part that is not hooked yet cannot be accepted and ignored.
- **The values** are the sprites, pairs, lists, variant objects and `"none"` of [10.9](#109-monster_art-reference), with these differences: `body` may be `"none"`; a pair is `fill` and `line`; `hand_xscale` and `placement` do not exist (a monster has no places here); `prop` has no address in this release, so props such as the crate use `sprite_replace`.
- **`birth`** is not available in this release (`monster_art.birth: not available in this version`).

**How a swap is compiled**

- **Fill and line are one pair.** Each address names fill sprites. The outline is found by name (`..._alpha` becomes `..._line`, when that sprite exists); the explicit pairs are the props. Your `line` replaces it. A fill with no `line` replaces the outline with nothing: it never keeps the vanilla outline by accident. A plain game sprite keeps its own automatic outline.
- **`"none"`** swaps the fill and the line for an empty sprite. (`-1` would leave the slot's previous touch or enter in place, so it is not used.)
- **A line needs a line sprite.** On an address whose sprites have no outline, `line` is a mod error (`a line is given, but ogre.standard.loop.body.any has no line sprite`). Most ogre art has none; the ogre GIANT and LILITH SHRINE art has.
- **Frame count:** your sprite must have the frame count of the sprite it replaces; otherwise it is a mod error naming both counts. **Size and origin are not checked**: the art is drawn where the replaced sprite was, so it must have the same layout, rows included.
- **Skin rows:** when the replaced sprite is one of the game's overlays with three skin rows (touch and enter), your art is drawn with the same three rows, so it needs them too.
- **Two addresses that give one sprite different art in one block** are a mod error. A specific variant overrides `any` in the same part, whatever the order in the JSON.
- **Lists:** a swap with a list picks one entry for each monster, at random, once for each monster and scene ([10.9](#109-monster_art-reference)); fill and line come from the same entry. The heads that GIANT draws, the DRINK goblin and the second G.BANG goblin have no monster of their own at that point: they read the pick of the cell's monster at place 0, else use the first entry.

**Which art wins**

- A class's art beats the global art, and between mods the last one loaded wins, per sprite name.
- In a class, `monster_art` entries win over `mon_sprite_swap` entries ([16.11](#1611-mon_sprite_swap-replacing-monster-sprites-by-name-old-key)) for the same sprite, and the log says so.
- **A class with `mon_spr_overrides` and `monster_art`:** for a sprite that both change, the old key wins, because the swap only sees vanilla names. The log names both: `[GNX] class 'Witch': mon_spr_overrides 'goblin_shrine_body_alpha' wins over monster_art for ...`. The old override sprites are not vanilla names either, so a class's old override keeps beating a global re-skin.
- **Special classes in the shrine:** `*.shrine.loop.touch` and `*.shrine.loop.enter` never fire for an `is_special` captive (the shrine draws no touch or enter for her), so they are a mod error on such a class. The old key stays the way to do it: `goblin_shrine_touch`, `goblin_shrine_enter` and `hobgoblin_shrine_touch` ([16.5](#165-override-keys-that-work)).
- **Cells:** a cell's own `monster_art` sprites beat all of this, because swaps only match vanilla names. A game sprite that a cell uses is swapped like any other.
- **`override`:** an `override` entry whose `monster_art` gives swaps replaces all the swaps the base class had (the whole map, not entry by entry); with no swaps, the base's stay. `birth` aside, the other keys of `override` work as in [6.2](#62-override-changing-an-existing-class).
- **Several mods:** two global files that swap the same sprite: the last one loaded wins.

**The carrying ogre.** One address has no phase: `ogre.carry.walk`, the sprite of an ogre on patrol that carries a captive (`spr_ogre_walk_carry`, 8 frames). It takes one sprite, not a pair or a list:

```json
{ "monster_art": { "ogre": { "carry": { "walk": "gnx:witch_ogre_carry_walk" } } } }
```

In a class it applies when the ogre carries a captive of that class; in global scope for every captive. It replaces the old `patrol` override and a `mon_sprite_swap` of `spr_ogre_walk_carry`. The carried captive herself is drawn from the class's carry sprites ([6.5](#65-ogre-carry-sprites)). A `carry.walk` swap is drawn over a `world.walk_carry` file ([16.8](#168-world-art-how-monsters-stand-walk-and-carry)); the `world` art still sets the collision box.

### 16.8 World art: how monsters stand, walk and carry

`world` (global scope only) replaces the sprites the monsters walk, stand and carry with, which have no phases or captives. It sits inside a monster block of the manifest's `monster_art` ([16.7](#167-monster_art-by-class-and-for-all-monsters)). A class or a cell with a `world` block is a mod error.

| Monster | Part | Game sprite | Frames |
|---|---|---|---|
| goblin | `idle` | `spr_goblin_idle` | free |
| goblin | `walk` | `spr_goblin_walk` | free |
| goblin | `walk_back` | `spr_goblin_b_walk` | free |
| goblin | `milk_walk_empty` | `spr_goblin_milk_walk_e` | free |
| goblin | `milk_walk_full` | `spr_goblin_milk_walk_f` | free |
| hobgoblin | `idle` | `spr_hobgoblin_idle` | free |
| hobgoblin | `walk` | `spr_hobgoblin_walk` | free |
| hobgoblin | `walk_back` | `spr_hobgoblin_b_walk` | free |
| hobgoblin | `carry` | `spr_hobgoblin_carry` | the game's (8) |
| hobgoblin | `log` | `spr_hobgoblin_log` | the game's; only the first frame is drawn |
| ogre | `idle` | `spr_ogre_idle` | free |
| ogre | `walk` | `spr_ogre_walk` (also its back walk) | free |
| ogre | `walk_carry` | `spr_ogre_walk_carry` | the game's (8) |

- **Values** have the forms of `sprite_replace` ([5.9](#59-replacing-game-sprites-sprite_replace)): a folder, a `.png` strip with the game sprite's frame count, or a sprite entry object (`strip` and `frames`, `folder`, a `frames` list). A `gnx:` key, a game sprite name and a list are mod errors. The files are read from the mod folder, so they may live in any folder.
- **Another size is allowed** (the art does not have to match the game sprite), but then `xorig` and `yorig` are **required**, both: without them it is a mod error and the game sprite stays (`... at another size xorig and yorig are required`). At the game's size the origin defaults to the game sprite's.
- **Another frame count** is allowed for the parts marked free, and logged (`has 10 frames, the game sprite 8 (the game plays the frames it counts)`). The animation keeps the game sprite's playback speed, so more frames make a longer cycle. The parts marked "the game's" must keep the count: another count is a mod error naming both.
- **The collision box stays the game's.** The runtime derives masks from the sprite, and the game uses them for patrol speed and for sending monsters into transfer cells, so GNX puts the original box back, shifted by the difference in origin, as a rectangle. Gameplay does not depend on the art you ship.
- **`walk_carry` is a swap, not a replacement:** the game sprite keeps its collision box, which is far wider than its picture (470 px on a 115 px image) and which the runtime cuts to the picture if the sprite itself is replaced. So the art is stored as a global swap of `spr_ogre_walk_carry` and drawn instead of the game sprite. A class `ogre.carry.walk` swap is drawn over it, and the last global file loaded wins.
- **Old and new together.** A `sprite_replace` of `spr_ogre_walk_carry` still replaces the sprite and cuts its box to the art, so fewer monsters are slowed by it, as before; its art is not drawn while a `walk_carry` or `carry.walk` swap exists.
- **Order:** in one mod `sprite_replace` loads first and `world` second, so `world` wins for the same sprite. Between mods the last loaded wins.
- **Atlas:** if a `world` file has the same base name as an entry of the mod's atlas ([§20](#20-atlas-packing)), GNX draws the atlas entry instead of your file (unless their frame counts differ). `check_mod.py` warns about this. Give the file another name.
- **Where it shows:** the travel screen plays the walk sprite through all its frames, so a walk with another frame count animates correctly there. The mood bubble above a monster and the goblin's pack on the travel screen stay at fixed offsets: art of another size can sit wrong there.
- **`active_dates`** ([5.9](#59-replacing-game-sprites-sprite_replace)) switches the whole global file off outside its dates, `world` included. Class and cell art is not gated.
- **The frame limit** ([5.8](#58-packing-tool-and-atlas)) counts a replaced sprite three times: the frames of your art, the copy in the game's sprite and the frames of a backup of the game's own art, which GNX keeps so the original comes back when the mod is turned off. The `walk_carry` swap is not a replacement and is counted once.

### 16.9 Address list

Every address of this release, with the game sprites it swaps. The last column lists where else the game draws those sprites: other phases (`contact` is the pose a monster has when it reaches the cell) and other monsters. A swap changes them too. The list was made from a dump of every monster sprite the game picks, and a test checks that each sprite exists. The note about `leg_0` and `any` of [16.7](#167-monster_art-by-class-and-for-all-monsters) applies.

| Address | Game sprites | Also drawn in |
|---|---|---|
| `goblin.dairy.loop.body.any` | `spr_h_goblin_dairy_loop_alpha` | phases `contact`, `start`, `ej`; also drawn by ogres |
| `goblin.dairy.loop.touch.any` | `spr_h_goblin_dairy_loop_touch` | phases `contact`, `start`, `ej` |
| `goblin.drink.loop.body.any` | `spr_h_goblin_drink_base`, `spr_h_goblin_drink_loop_alpha` | phases `contact`, `start`, `ej` |
| `goblin.drink.loop.body.cat` | `spr_h_goblin_drink_cat` |  |
| `goblin.drink.loop.body.cow` | `spr_h_goblin_drink_cow` |  |
| `goblin.drink.loop.body.lilith` | `spr_h_goblin_drink_lilith` |  |
| `goblin.drink.loop.body.morrigan` | `spr_h_goblin_drink_morrigan` |  |
| `goblin.drink.loop.body.nyx` | `spr_h_goblin_drink_nyx` |  |
| `goblin.drink.loop.touch.any` | `spr_h_goblin_drink_loop_touch` | phases `contact`, `start`, `ej` |
| `goblin.drink.loop.touch.cat` | `spr_h_goblin_drink_loop_touch_cat` | phases `contact`, `start`, `ej` |
| `goblin.drink.loop.touch.lilith` | `spr_h_goblin_drink_loop_touch_lilith` | phases `contact`, `start`, `ej` |
| `goblin.drink.loop.touch.morrigan` | `spr_h_goblin_drink_loop_touch_morrigan` | phases `contact`, `start`, `ej` |
| `goblin.drink.loop.touch.nyx` | `spr_h_goblin_drink_loop_touch_nyx` | phases `contact`, `start`, `ej` |
| `goblin.gbang_1.loop.body.any` | `spr_h_goblin_gb_1_loop_alpha`, `spr_h_goblin_gb_1_v3_loop_alpha` | phases `contact`, `start`, `ej` |
| `goblin.gbang_1.loop.body.cow` | `spr_h_goblin_gb_1_cow_loop_alpha` | phases `contact`, `start`, `ej` |
| `goblin.gbang_1.loop.body.leg_0` | `spr_h_goblin_gb_1_v3_loop_alpha` | phases `contact`, `start`, `ej` |
| `goblin.gbang_1.loop.body.lilith` | `spr_h_goblin_gb_1_lilith_loop_alpha` | phases `contact`, `start`, `ej` |
| `goblin.gbang_1.loop.touch.any` | `spr_h_ogre_touch_loop` | phases `contact`, `start`, `ej` |
| `goblin.gbang_1.loop.touch.cat` | `spr_h_ogre_touch_loop_cat` | phases `contact`, `start`, `ej` |
| `goblin.gbang_1.loop.touch.cow` | `spr_h_ogre_touch_loop_cow` | phases `contact`, `start`, `ej` |
| `goblin.gbang_1.loop.touch.lilith` | `spr_h_ogre_touch_loop_lilith` | phases `contact`, `start`, `ej` |
| `goblin.gbang_1.loop.touch.morrigan` | `spr_h_ogre_touch_loop_morrigan` | phases `contact`, `start`, `ej` |
| `goblin.gbang_1.loop.touch.nyx` | `spr_h_ogre_touch_loop_nyx` | phases `contact`, `start`, `ej` |
| `goblin.gbang_2.loop.body.any` | `spr_h_goblin_gb_2_loop_alpha`, `spr_h_goblin_gb_2_v3_loop_alpha` | phases `contact`, `start`, `ej` |
| `goblin.gbang_2.loop.body.cow` | `spr_h_goblin_gb_2_cow_loop_alpha` | phases `contact`, `start`, `ej` |
| `goblin.gbang_2.loop.body.leg_0` | `spr_h_goblin_gb_2_v3_loop_alpha` | phases `contact`, `start`, `ej` |
| `goblin.gbang_2.loop.enter.any` | `spr_h_goblin_gb_2_loop_enter` | phases `contact`, `start`, `ej` |
| `goblin.gbang_2.loop.enter.cat` | `spr_h_goblin_gb_2_loop_enter_cat` | phases `contact`, `start`, `ej` |
| `goblin.gbang_2.loop.enter.cow` | `spr_h_goblin_gb_2_loop_enter_cow` | phases `contact`, `start`, `ej` |
| `goblin.gbang_2.loop.enter.lilith` | `spr_h_goblin_gb_2_loop_enter_lilith` | phases `contact`, `start`, `ej` |
| `goblin.gbang_2.loop.enter.morrigan` | `spr_h_goblin_gb_2_loop_enter_morrigan` | phases `contact`, `start`, `ej` |
| `goblin.gbang_2.loop.enter.nyx` | `spr_h_goblin_gb_2_loop_enter_nyx` | phases `contact`, `start`, `ej` |
| `goblin.gbang_3.loop.body.any` | `spr_h_goblin_gb_3_loop_body_alpha` | phases `contact`, `start`, `ej` |
| `goblin.gbang_3.loop.enter.any` | `spr_h_goblin_gb_3_loop_enter` | phases `contact`, `start`, `ej` |
| `goblin.gbang_3.loop.enter.cat` | `spr_h_goblin_gb_3_cat_loop_enter` | phases `contact`, `start`, `ej` |
| `goblin.gbang_3.loop.enter.cow` | `spr_h_goblin_gb_3_cow_loop_enter` | phases `contact`, `start`, `ej` |
| `goblin.gbang_3.loop.enter.lilith` | `spr_h_goblin_gb_3_lilith_loop_enter` | phases `contact`, `start`, `ej` |
| `goblin.gbang_3.loop.enter.morrigan` | `spr_h_goblin_gb_3_morrigan_loop_enter` | phases `contact`, `start`, `ej` |
| `goblin.gbang_3.loop.enter.nyx` | `spr_h_goblin_gb_3_nyx_loop_enter` | phases `contact`, `start`, `ej` |
| `goblin.gbang_3.loop.hand.any` | `spr_h_goblin_gb_3_loop_hand_alpha` | phases `contact`, `start`, `ej` |
| `goblin.gbang_3.loop.hand.cow` | `spr_h_goblin_gb_3_cow_loop_hand_alpha` | phases `contact`, `start`, `ej` |
| `goblin.gbang_3.loop.hand.lilith` | `spr_h_goblin_gb_3_lilith_loop_hand_alpha` | phases `contact`, `start`, `ej` |
| `goblin.giant.loop.body.any` | `spr_h_goblin_body_alpha_giant` | phases `contact`, `ej` |
| `goblin.giant.loop.enter.any` | `spr_h_goblin_enter_giant` | phases `contact`, `ej` |
| `goblin.giant.loop.head` | `spr_h_goblin_head_alpha_giant` |  |
| `goblin.giant.loop.pen` | `spr_h_goblin_pen_giant` | phases `contact`, `ej` |
| `goblin.giant.loop.touch.any` | `spr_h_goblin_touch_giant` | phases `contact`, `ej` |
| `goblin.giant.start.body.any` | `spr_h_goblin_body_start_alpha_giant` |  |
| `goblin.giant.start.pen` | `spr_h_goblin_body_start_pen_giant` |  |
| `goblin.shrine.loop.body.any` | `spr_h_goblin_shrine_alpha` | phases `ej` |
| `goblin.shrine.loop.enter.any` | `spr_h_goblin_shrine_enter` | phases `ej` |
| `goblin.shrine.loop.touch.any` | `spr_h_goblin_shrine_touch` | phases `ej` |
| `goblin.shrine.start.body.any` | `spr_h_goblin_shrine_start_body_alpha` |  |
| `goblin.shrine.start.hand.any` | `spr_h_goblin_shrine_start_hand_alpha` |  |
| `goblin.shrine.start.pen` | `spr_h_goblin_shrine_start_pen` |  |
| `goblin.standard.anal.ej.body.any` | `spr_h_goblin_body_ej_alpha_anal` |  |
| `goblin.standard.anal.ej.body.cow` | `spr_h_goblin_body_ej_alpha_anal_cow` |  |
| `goblin.standard.anal.ej.body.lilith` | `spr_h_goblin_body_ej_alpha_anal_lilith` |  |
| `goblin.standard.anal.loop.body.any` | `spr_h_goblin_body_loop_alpha_anal` | phases `ej` |
| `goblin.standard.anal.loop.body.cow` | `spr_h_goblin_body_loop_alpha_anal_cow` | phases `ej` |
| `goblin.standard.anal.loop.body.lilith` | `spr_h_goblin_body_loop_alpha_anal_lilith` | phases `ej` |
| `goblin.standard.anal.loop.enter.any` | `spr_h_goblin_enter_loop_anal` | phases `ej`; also drawn by hobgoblins |
| `goblin.standard.anal.loop.enter.cat` | `spr_h_goblin_enter_loop_anal_cat` | phases `ej` |
| `goblin.standard.anal.loop.enter.cow` | `spr_h_goblin_enter_loop_anal_cow` | phases `ej` |
| `goblin.standard.anal.loop.enter.lilith` | `spr_h_goblin_enter_loop_anal_lilith` | phases `ej` |
| `goblin.standard.anal.loop.enter.morrigan` | `spr_h_goblin_enter_loop_anal_morrigan` | phases `ej` |
| `goblin.standard.anal.loop.enter.nyx` | `spr_h_goblin_enter_loop_anal_nyx` | phases `ej` |
| `goblin.standard.anal.loop.hand.any` | `spr_h_goblin_hand_loop_alpha_anal` | phases `ej` |
| `goblin.standard.anal.loop.head` | `spr_h_goblin_head_loop_alpha_anal` | phases `ej` |
| `goblin.standard.anal.loop.pen` | `spr_h_goblin_pen_loop_anal` | phases `ej` |
| `goblin.standard.anal.loop.touch.any` | `spr_h_goblin_touch_loop_anal` | phases `ej` |
| `goblin.standard.anal.loop.touch.cat` | `spr_h_goblin_touch_loop_anal_cat` | phases `ej` |
| `goblin.standard.anal.loop.touch.cow` | `spr_h_goblin_touch_loop_anal_cow` | phases `ej` |
| `goblin.standard.anal.loop.touch.lilith` | `spr_h_goblin_touch_loop_anal_lilith` | phases `ej` |
| `goblin.standard.anal.loop.touch.morrigan` | `spr_h_goblin_touch_loop_anal_morrigan` | phases `ej` |
| `goblin.standard.anal.loop.touch.nyx` | `spr_h_goblin_touch_loop_anal_nyx` | phases `ej` |
| `goblin.standard.anal.start.body.any` | `spr_h_goblin_body_start_alpha_anal` |  |
| `goblin.standard.anal.start.body.cow` | `spr_h_goblin_body_start_alpha_anal_cow` |  |
| `goblin.standard.anal.start.body.lilith` | `spr_h_goblin_body_start_alpha_anal_lilith` |  |
| `goblin.standard.anal.start.hand.any` | `spr_h_goblin_hand_start_alpha_anal` |  |
| `goblin.standard.anal.start.pen` | `spr_h_goblin_pen_start_anal` |  |
| `goblin.standard.anal.start.touch.any` | `spr_h_goblin_touch_start_anal_v1`, `spr_h_goblin_touch_start_anal_v2` |  |
| `goblin.standard.anal.start.touch.cat` | `spr_h_goblin_touch_start_anal_cat` |  |
| `goblin.standard.anal.start.touch.cow` | `spr_h_goblin_touch_start_anal_cow` |  |
| `goblin.standard.anal.start.touch.leg_1` | `spr_h_goblin_touch_start_anal_v1` |  |
| `goblin.standard.anal.start.touch.leg_2` | `spr_h_goblin_touch_start_anal_v2` |  |
| `goblin.standard.anal.start.touch.lilith` | `spr_h_goblin_touch_start_anal_lilith` |  |
| `goblin.standard.anal.start.touch.morrigan` | `spr_h_goblin_touch_start_anal_morrigan` |  |
| `goblin.standard.anal.start.touch.nyx` | `spr_h_goblin_touch_start_anal_nyx` |  |
| `goblin.standard.ej.body.any` | `spr_h_goblin_body_ej_alpha` |  |
| `goblin.standard.ej.body.cow` | `spr_h_goblin_body_ej_cow_alpha` |  |
| `goblin.standard.ej.touch.any` | `spr_h_goblin_touch_ej` |  |
| `goblin.standard.ej.touch.cat` | `spr_h_goblin_touch_ej_cat` |  |
| `goblin.standard.ej.touch.cow` | `spr_h_goblin_touch_ej_cow` |  |
| `goblin.standard.ej.touch.lilith` | `spr_h_goblin_touch_ej_lilith` |  |
| `goblin.standard.ej.touch.morrigan` | `spr_h_goblin_touch_ej_morrigan` |  |
| `goblin.standard.ej.touch.nyx` | `spr_h_goblin_touch_ej_nyx` |  |
| `goblin.standard.loop.body.any` | `spr_h_goblin_body_loop_v1_alpha`, `spr_h_goblin_body_loop_v2_alpha` | phases `contact`, `start_loop`, `loop_ej`, `ej`, `ej_end` |
| `goblin.standard.loop.body.cow` | `spr_h_goblin_body_loop_cow_alpha` | phases `start_loop`, `loop_ej`, `ej`, `ej_end` |
| `goblin.standard.loop.body.leg_1` | `spr_h_goblin_body_loop_v1_alpha` | phases `contact`, `start_loop`, `loop_ej`, `ej`, `ej_end` |
| `goblin.standard.loop.body.leg_2` | `spr_h_goblin_body_loop_v2_alpha` | phases `contact`, `start_loop`, `loop_ej`, `ej`, `ej_end` |
| `goblin.standard.loop.enter.any` | `spr_h_goblin_enter_loop` | phases `contact`, `start_loop`, `loop_ej`, `ej`, `ej_end` |
| `goblin.standard.loop.enter.cat` | `spr_h_goblin_enter_loop_cat` | phases `start_loop`, `loop_ej`, `ej`, `ej_end` |
| `goblin.standard.loop.enter.cow` | `spr_h_goblin_enter_loop_cow` | phases `start_loop`, `loop_ej`, `ej`, `ej_end` |
| `goblin.standard.loop.enter.lilith` | `spr_h_goblin_enter_loop_lilith` | phases `start_loop`, `loop_ej`, `ej`, `ej_end` |
| `goblin.standard.loop.enter.morrigan` | `spr_h_goblin_enter_loop_morrigan` | phases `start_loop`, `loop_ej`, `ej`, `ej_end` |
| `goblin.standard.loop.enter.nyx` | `spr_h_goblin_enter_loop_nyx` | phases `start_loop`, `loop_ej`, `ej`, `ej_end` |
| `goblin.standard.loop.hand.any` | `spr_h_goblin_hand_loop_v1_alpha`, `spr_h_goblin_hand_loop_v2_alpha` | phases `contact`, `start_loop`, `loop_ej`, `ej`, `ej_end` |
| `goblin.standard.loop.hand.cow` | `spr_h_goblin_hand_loop_cow_alpha` | phases `start_loop`, `loop_ej`, `ej`, `ej_end` |
| `goblin.standard.loop.hand.leg_1` | `spr_h_goblin_hand_loop_v1_alpha` | phases `contact`, `start_loop`, `loop_ej`, `ej`, `ej_end` |
| `goblin.standard.loop.hand.leg_2` | `spr_h_goblin_hand_loop_v2_alpha` | phases `contact`, `start_loop`, `loop_ej`, `ej`, `ej_end` |
| `goblin.standard.loop.head` | `spr_h_goblin_head_loop_d1_alpha`, `spr_h_goblin_head_loop_d2_alpha` | phases `contact`, `start_loop`, `loop_ej`, `ej`, `ej_end` |
| `goblin.standard.loop.pen` | `spr_h_goblin_pen_loop` | phases `contact`, `start_loop`, `loop_ej`, `ej`, `ej_end` |
| `goblin.standard.loop.touch.any` | `spr_h_goblin_touch_loop_v1`, `spr_h_goblin_touch_loop_v2` | phases `contact`, `start_loop`, `loop_ej`, `ej`, `ej_end` |
| `goblin.standard.loop.touch.cat` | `spr_h_goblin_touch_loop_cat` | phases `start_loop`, `loop_ej`, `ej`, `ej_end` |
| `goblin.standard.loop.touch.cow` | `spr_h_goblin_touch_loop_cow` | phases `start_loop`, `loop_ej`, `ej`, `ej_end` |
| `goblin.standard.loop.touch.leg_1` | `spr_h_goblin_touch_loop_v1` | phases `contact`, `start_loop`, `loop_ej`, `ej`, `ej_end` |
| `goblin.standard.loop.touch.leg_2` | `spr_h_goblin_touch_loop_v2` | phases `contact`, `start_loop`, `loop_ej`, `ej`, `ej_end` |
| `goblin.standard.loop.touch.lilith` | `spr_h_goblin_touch_loop_lilith` | phases `start_loop`, `loop_ej`, `ej`, `ej_end` |
| `goblin.standard.loop.touch.morrigan` | `spr_h_goblin_touch_loop_morrigan` | phases `start_loop`, `loop_ej`, `ej`, `ej_end` |
| `goblin.standard.loop.touch.nyx` | `spr_h_goblin_touch_loop_nyx` | phases `start_loop`, `loop_ej`, `ej`, `ej_end` |
| `goblin.standard.start.body.any` | `spr_h_goblin_body_start_v1_alpha`, `spr_h_goblin_body_start_v2_alpha` | phases `idle_start` |
| `goblin.standard.start.body.cow` | `spr_h_goblin_body_start_cow_alpha` | phases `idle_start` |
| `goblin.standard.start.body.leg_1` | `spr_h_goblin_body_start_v1_alpha` | phases `idle_start` |
| `goblin.standard.start.body.leg_2` | `spr_h_goblin_body_start_v2_alpha` | phases `idle_start` |
| `goblin.standard.start.hand.any` | `spr_h_goblin_hand_start_alpha` | phases `idle_start` |
| `goblin.standard.start.pen` | `spr_h_goblin_pen_start` | phases `idle_start` |
| `goblin.standard.start.touch.any` | `spr_h_goblin_touch_start` | phases `idle_start` |
| `goblin.standard.start.touch.cat` | `spr_h_goblin_touch_start_cat` | phases `idle_start` |
| `goblin.standard.start.touch.cow` | `spr_h_goblin_touch_start_cow` | phases `idle_start` |
| `goblin.standard.start.touch.lilith` | `spr_h_goblin_touch_start_lilith` | phases `idle_start` |
| `goblin.standard.start.touch.morrigan` | `spr_h_goblin_touch_start_morrigan` | phases `idle_start` |
| `goblin.standard.start.touch.nyx` | `spr_h_goblin_touch_start_nyx` | phases `idle_start` |
| `hobgoblin.dairy.loop.body.any` | `spr_h_hobgoblin_dairy_loop_alpha` | phases `contact`, `start`, `ej` |
| `hobgoblin.dairy.loop.touch.any` | `spr_h_hobgoblin_dairy_loop_touch` | phases `contact`, `start`, `ej` |
| `hobgoblin.gbang_1.loop.body.any` | `spr_h_hobgoblin_gb_1_loop_alpha`, `spr_h_hobgoblin_gb_1_v3_loop_alpha` | phases `contact`, `start`, `ej` |
| `hobgoblin.gbang_1.loop.body.leg_0` | `spr_h_hobgoblin_gb_1_v3_loop_alpha` | phases `contact`, `start`, `ej` |
| `hobgoblin.gbang_1.loop.body.lilith` | `spr_h_hobgoblin_gb_1_lilith_loop_alpha` | phases `contact`, `start`, `ej` |
| `hobgoblin.gbang_3.loop.body.any` | `spr_h_hobgoblin_gb_3_loop_body_alpha` | phases `contact`, `start`, `ej` |
| `hobgoblin.gbang_3.loop.enter.any` | `spr_h_hobgoblin_gb_3_loop_enter` | phases `contact`, `start`, `ej` |
| `hobgoblin.gbang_3.loop.enter.cat` | `spr_h_hobgoblin_gb_3_cat_loop_enter` | phases `contact`, `start`, `ej` |
| `hobgoblin.gbang_3.loop.enter.cow` | `spr_h_hobgoblin_gb_3_cow_loop_enter` | phases `contact`, `start`, `ej` |
| `hobgoblin.gbang_3.loop.enter.lilith` | `spr_h_hobgoblin_gb_3_lilith_loop_enter` | phases `contact`, `start`, `ej` |
| `hobgoblin.gbang_3.loop.enter.morrigan` | `spr_h_hobgoblin_gb_3_morrigan_loop_enter` | phases `contact`, `start`, `ej` |
| `hobgoblin.gbang_3.loop.enter.nyx` | `spr_h_hobgoblin_gb_3_nyx_loop_enter` | phases `contact`, `start`, `ej` |
| `hobgoblin.gbang_3.loop.hand.any` | `spr_h_hobgoblin_gb_3_loop_hand_alpha` | phases `contact`, `start`, `ej` |
| `hobgoblin.gbang_3.loop.hand.cow` | `spr_h_hobgoblin_gb_3_cow_loop_hand_alpha` | phases `contact`, `start`, `ej` |
| `hobgoblin.gbang_3.loop.hand.lilith` | `spr_h_hobgoblin_gb_3_lilith_loop_hand_alpha` | phases `contact`, `start`, `ej` |
| `hobgoblin.giant.loop.body.any` | `spr_h_hobgoblin_body_alpha_giant` | phases `contact`, `ej` |
| `hobgoblin.giant.loop.enter.any` | `spr_h_hobgoblin_enter_giant` | phases `contact`, `ej` |
| `hobgoblin.giant.loop.head` | `spr_h_hobgoblin_head_alpha_giant` |  |
| `hobgoblin.giant.loop.pen` | `spr_h_hobgoblin_pen_giant` | phases `contact`, `ej` |
| `hobgoblin.giant.loop.touch.any` | `spr_h_hobgoblin_touch_giant` | phases `contact`, `ej` |
| `hobgoblin.giant.start.body.any` | `spr_h_hobgoblin_body_start_alpha_giant` |  |
| `hobgoblin.giant.start.pen` | `spr_h_hobgoblin_body_start_pen_giant` |  |
| `hobgoblin.shrine.loop.body.any` | `spr_h_hobgoblin_shrine_alpha` | phases `ej` |
| `hobgoblin.shrine.loop.enter.any` | `spr_h_hobgoblin_shrine_enter` | phases `ej` |
| `hobgoblin.shrine.loop.touch.any` | `spr_h_hobgoblin_shrine_touch` | phases `ej` |
| `hobgoblin.shrine.start.body.any` | `spr_hobgoblin_shrine_start_body_alpha` |  |
| `hobgoblin.shrine.start.hand.any` | `spr_hobgoblin_shrine_start_hand_alpha` |  |
| `hobgoblin.shrine.start.pen` | `spr_hobgoblin_shrine_start_pen` |  |
| `hobgoblin.standard.anal.loop.body.any` | `spr_h_hobgoblin_body_loop_alpha_anal` | phases `ej` |
| `hobgoblin.standard.anal.loop.enter.cat` | `spr_h_hobgoblin_enter_loop_anal_cat` |  |
| `hobgoblin.standard.anal.loop.enter.cow` | `spr_h_hobgoblin_enter_loop_anal_cow` |  |
| `hobgoblin.standard.anal.loop.enter.lilith` | `spr_h_hobgoblin_enter_loop_anal_lilith` |  |
| `hobgoblin.standard.anal.loop.enter.morrigan` | `spr_h_hobgoblin_enter_loop_anal_morrigan` |  |
| `hobgoblin.standard.anal.loop.enter.nyx` | `spr_h_hobgoblin_enter_loop_anal_nyx` |  |
| `hobgoblin.standard.anal.loop.hand.any` | `spr_h_hobgoblin_hand_loop_alpha_anal` | phases `ej` |
| `hobgoblin.standard.anal.loop.head` | `spr_h_hobgoblin_head_loop_alpha_anal` | phases `ej` |
| `hobgoblin.standard.anal.loop.pen` | `spr_h_hobgoblin_pen_loop_anal` | phases `ej` |
| `hobgoblin.standard.anal.loop.touch.any` | `spr_h_hobgoblin_touch_loop_anal` | phases `ej` |
| `hobgoblin.standard.anal.loop.touch.cat` | `spr_h_hobgoblin_touch_loop_anal_cat` |  |
| `hobgoblin.standard.anal.loop.touch.cow` | `spr_h_hobgoblin_touch_loop_anal_cow` |  |
| `hobgoblin.standard.anal.loop.touch.morrigan` | `spr_h_hobgoblin_touch_loop_anal_morrigan` |  |
| `hobgoblin.standard.anal.loop.touch.nyx` | `spr_h_hobgoblin_touch_loop_anal_nyx` |  |
| `hobgoblin.standard.anal.start.body.any` | `spr_h_hobgoblin_body_start_alpha_anal` |  |
| `hobgoblin.standard.anal.start.hand.any` | `spr_h_hobgoblin_hand_start_alpha_anal` |  |
| `hobgoblin.standard.anal.start.pen` | `spr_h_hobgoblin_pen_start_anal` |  |
| `hobgoblin.standard.ej.body.any` | `spr_h_hobgoblin_body_ej_alpha` |  |
| `hobgoblin.standard.ej.hand.any` | `spr_h_hobgoblin_hand_ej_alpha` |  |
| `hobgoblin.standard.loop.body.any` | `spr_h_hobgoblin_body_loop_v1_alpha`, `spr_h_hobgoblin_body_loop_v2_alpha`, `spr_h_hobgoblin_body_loop_v3_alpha` | phases `contact`, `start_loop`, `loop_ej`, `ej`, `ej_end` |
| `hobgoblin.standard.loop.body.cow` | `spr_h_hobgoblin_body_loop_cow_alpha` | phases `start_loop`, `loop_ej`, `ej`, `ej_end` |
| `hobgoblin.standard.loop.body.leg_0` | `spr_h_hobgoblin_body_loop_v3_alpha` | phases `contact`, `start_loop`, `ej` |
| `hobgoblin.standard.loop.body.leg_1` | `spr_h_hobgoblin_body_loop_v1_alpha` | phases `contact`, `start_loop`, `loop_ej`, `ej`, `ej_end` |
| `hobgoblin.standard.loop.body.leg_2` | `spr_h_hobgoblin_body_loop_v2_alpha` | phases `contact`, `start_loop`, `loop_ej`, `ej`, `ej_end` |
| `hobgoblin.standard.loop.enter.any` | `spr_h_hobgoblin_enter_loop` | phases `contact`, `start_loop`, `loop_ej`, `ej`, `ej_end` |
| `hobgoblin.standard.loop.enter.cat` | `spr_h_hobgoblin_enter_loop_cat` | phases `start_loop`, `loop_ej`, `ej`, `ej_end` |
| `hobgoblin.standard.loop.enter.cow` | `spr_h_hobgoblin_enter_loop_cow` | phases `start_loop`, `loop_ej`, `ej`, `ej_end` |
| `hobgoblin.standard.loop.enter.lilith` | `spr_h_hobgoblin_enter_loop_lilith` | phases `start_loop`, `loop_ej`, `ej`, `ej_end` |
| `hobgoblin.standard.loop.enter.morrigan` | `spr_h_hobgoblin_enter_loop_morrigan` | phases `start_loop`, `loop_ej`, `ej`, `ej_end` |
| `hobgoblin.standard.loop.enter.nyx` | `spr_h_hobgoblin_enter_loop_nyx` | phases `start_loop`, `loop_ej`, `ej`, `ej_end` |
| `hobgoblin.standard.loop.hand.any` | `spr_h_hobgoblin_hand_loop_v1_alpha`, `spr_h_hobgoblin_hand_loop_v1_d1_alpha`, `spr_h_hobgoblin_hand_loop_v2_alpha` | phases `contact`, `start_loop`, `loop_ej`, `ej`, `ej_end` |
| `hobgoblin.standard.loop.hand.leg_1` | `spr_h_hobgoblin_hand_loop_v1_alpha`, `spr_h_hobgoblin_hand_loop_v1_d1_alpha` | phases `contact`, `start_loop`, `loop_ej`, `ej`, `ej_end` |
| `hobgoblin.standard.loop.hand.leg_2` | `spr_h_hobgoblin_hand_loop_v2_alpha` | phases `contact`, `start_loop`, `loop_ej`, `ej`, `ej_end` |
| `hobgoblin.standard.loop.head` | `spr_h_hobgoblin_head_loop_alpha` | phases `contact`, `start_loop`, `loop_ej`, `ej`, `ej_end` |
| `hobgoblin.standard.loop.pen` | `spr_h_hobgoblin_pen_loop` | phases `contact`, `start_loop`, `loop_ej`, `ej`, `ej_end` |
| `hobgoblin.standard.loop.touch.any` | `spr_h_hobgoblin_touch_loop` | phases `contact`, `start_loop`, `loop_ej`, `ej`, `ej_end` |
| `hobgoblin.standard.loop.touch.cat` | `spr_h_hobgoblin_touch_loop_cat` | phases `start_loop`, `loop_ej`, `ej`, `ej_end` |
| `hobgoblin.standard.loop.touch.cow` | `spr_h_hobgoblin_touch_loop_cow` | phases `start_loop`, `loop_ej`, `ej`, `ej_end` |
| `hobgoblin.standard.loop.touch.lilith` | `spr_h_hobgoblin_touch_loop_lilith` | phases `loop_ej`, `ej`, `ej_end` |
| `hobgoblin.standard.loop.touch.morrigan` | `spr_h_hobgoblin_touch_loop_morrigan` | phases `start_loop`, `loop_ej`, `ej`, `ej_end` |
| `hobgoblin.standard.loop.touch.nyx` | `spr_h_hobgoblin_touch_loop_nyx` | phases `start_loop`, `loop_ej`, `ej`, `ej_end` |
| `hobgoblin.standard.start.body.any` | `spr_h_hobgoblin_body_start_v1_alpha`, `spr_h_hobgoblin_body_start_v2_alpha`, `spr_h_hobgoblin_body_start_v3_alpha` | phases `idle_start` |
| `hobgoblin.standard.start.body.cow` | `spr_h_hobgoblin_body_start_cow_alpha` | phases `idle_start` |
| `hobgoblin.standard.start.body.leg_0` | `spr_h_hobgoblin_body_start_v3_alpha` | phases `idle_start` |
| `hobgoblin.standard.start.body.leg_1` | `spr_h_hobgoblin_body_start_v1_alpha` | phases `idle_start` |
| `hobgoblin.standard.start.body.leg_2` | `spr_h_hobgoblin_body_start_v2_alpha` | phases `idle_start` |
| `hobgoblin.standard.start.hand.any` | `spr_h_hobgoblin_hand_start_d1_alpha`, `spr_h_hobgoblin_hand_start_d2_alpha` | phases `idle_start` |
| `hobgoblin.standard.start.hand.cow` | `spr_h_hobgoblin_hand_start_cow_alpha` | phases `idle_start` |
| `hobgoblin.standard.start.pen` | `spr_h_hobgoblin_pen_start` | phases `idle_start` |
| `ogre.carry.walk` | `spr_ogre_walk_carry` | the walk of an ogre that carries a captive (see 16.7) |
| `ogre.giant.loop.body.any` | `spr_h_ogre_giant_loop_alpha` | phases `contact`, `ej` |
| `ogre.giant.loop.pen` | `spr_h_ogre_giant_loop_pen` | phases `contact`, `ej` |
| `ogre.giant.loop.touch.any` | `spr_h_ogre_giant_loop_touch` | phases `contact`, `ej` |
| `ogre.giant.start.body.any` | `spr_h_ogre_giant_start_alpha` |  |
| `ogre.giant.start.pen` | `spr_h_ogre_giant_start_pen` |  |
| `ogre.shrine.loop.body.any` | `spr_h_ogre_shrine_loop_alpha` | phases `ej` |
| `ogre.shrine.loop.enter.any` | `spr_h_ogre_shrine_loop_enter` | phases `ej` |
| `ogre.shrine.start.body.any` | `spr_h_ogre_shrine_start_alpha` |  |
| `ogre.shrine.start.pen` | `spr_h_ogre_shrine_start_enter` |  |
| `ogre.standard.loop.body.any` | `spr_h_ogre_body_loop`, `spr_h_ogre_body_loop_v3` | phases `contact`, `start_loop`, `loop_ej`, `ej`, `ej_birth`, `ej_end` |
| `ogre.standard.loop.body.cow` | `spr_h_ogre_body_loop_cow` | phases `contact`, `start_loop`, `loop_ej`, `ej`, `ej_birth`, `ej_end` |
| `ogre.standard.loop.body.leg_0` | `spr_h_ogre_body_loop_v3` | phases `contact`, `start_loop`, `loop_ej`, `ej`, `ej_birth`, `ej_end` |
| `ogre.standard.loop.body.lilith` | `spr_h_ogre_body_loop_lilith` | phases `contact`, `start_loop`, `loop_ej`, `ej`, `ej_birth`, `ej_end` |
| `ogre.standard.start.body.any` | `spr_h_ogre_body_start`, `spr_h_ogre_body_start_v3` | phases `idle_start` |
| `ogre.standard.start.body.cow` | `spr_h_ogre_body_start_cow` | phases `idle_start` |
| `ogre.standard.start.body.leg_0` | `spr_h_ogre_body_start_v3` | phases `idle_start` |
Not in the list, on purpose: props (`spr_crate`, `spr_fence` and the like, which no one monster owns), the background, dirt and sign sprites of the shrine, the cloth of GIANT and the blink of DAIRY (all these stay with `sprite_replace` and the old keys), the shared sheets `spr_mon_icon`, `spr_mon_icon_head` (one sheet for every monster, also an item icon) and `spr_infant_ui_head`. The milk goblin, the chains of CHAINS, the hobgoblin that carries a captive and the birth sprites have no address in this release.

### 16.10 Limits of monster_art

- **A swap changes a sprite everywhere it is drawn** ([16.7](#167-monster_art-by-class-and-for-all-monsters)). In a cell, use the cell's own `monster_art` ([10.8](#108-monster_art-monster-sprites-in-a-cell)); art for one class in one custom cell is not possible with swaps.
- **Cells where art is not drawn:** the cells of [10.10](#1010-anal-scenes-places-vanilla-cells-and-where-art-is-not-drawn) refuse cell art for the monsters and parts they would not draw. Class and global art still reaches them.
- **Vanilla cells take one row per phase** (2 frames for `start`, 5 for the others) in cell art ([10.10](#1010-anal-scenes-places-vanilla-cells-and-where-art-is-not-drawn)).
- **World art:** another size needs `xorig` and `yorig`; the mood bubble and the pack on the travel screen stay at fixed offsets; hobgoblin `carry` and ogre `walk_carry` keep the game's 8 frames; a hobgoblin that carries a captive cannot be changed by class in this release.
- **Ogre lines:** `line` on an ogre address only where the list has a line sprite (GIANT and LILITH SHRINE art).
- **Anal scenes in cells with several monsters:** `anal` is rolled again at every arrival, so a monster can change art set at its next phase ([10.10](#1010-anal-scenes-places-vanilla-cells-and-where-art-is-not-drawn)).
- **Shared sheets and props use `sprite_replace`** ([5.9](#59-replacing-game-sprites-sprite_replace)).
- **Old GNX versions:** GNX 1.5.0 and older ignore `min_gnx_version` and load the mod without the art: a mod cell with only `monster_art` shows vanilla monsters there. GNX 1.5.1 reads `min_gnx_version` and refuses the mod ([4.2](#42-the-version-check)); set it to `1.5.2`.
- **The frame limit:** the runtime stops showing sprites past about 32,700 frames from mods. The MODS page shows the count. Atlases help for scene art; `world` art and replaced sprites count frame by frame, and a replaced game sprite counts three times, with its copy and its backup ([5.8](#58-packing-tool-and-atlas)).
- **Tools:** `build_mod.py` copies the files that the manifest's `sprite_replace` and global `monster_art` name, from any folder. The strips of a cell's or a class's `sprites` must stay in `strips/` (or the folders the tool lists), as for every other sprite.

### 16.11 mon_sprite_swap: replacing monster sprites by name (old key)

`mon_sprite_swap` replaces vanilla monster sprites **by their game name**, wherever the game would draw them on a captive of your class: every cell, every phase, goblins, hobgoblins and ogres. This is how vanilla fits the monsters to the Cow's body (`spr_h_hobgoblin_body_loop_cow_alpha` instead of `spr_h_hobgoblin_body_loop_v1_alpha`); with it, a class with another body shape can get monsters that fit it.

```json
{
  "name": "Witch",
  "mon_sprite_swap": {
    "spr_h_hobgoblin_body_loop_v1_alpha": "gnx:witch_hob_body_loop",
    "spr_h_hobgoblin_body_loop_v1_line": "gnx:witch_hob_body_loop_l",
    "spr_h_hobgoblin_hand_loop_v1_d1_alpha": "gnx:witch_hob_hand_loop"
  }
}
```

- The key is the exact name of the game sprite to replace; the value a `gnx:` sprite or another game sprite.
- The replacement uses the **frame layout of the sprite it replaces** (same frame count and rows), so start from that sprite's strip.
- Replace the fill (`_alpha`) and the outline (`_line`) as a pair; the outline is a separate sprite with its own name.
- The game often picks among variants (`_v1`, `_v2`, `_v3`, a `_d1` hand...) at random or by leg pose: list every variant you want replaced.
- It works for every class, vanilla classes through `override` included, and also on top of `mon_spr_overrides` and a cell's `mon_spr`: whatever sprite those pick, if its name is listed, it is swapped.
- It covers every monster sprite drawn on the captive: body, hand, head, pen, prop, their outlines, touch and enter, the ones some cells pick themselves (the GIANT monster heads, the DRINK goblin, the second G.BANG goblin), and the ogre carrying the captive (its walk `spr_ogre_walk_carry` and its carry parts).

> **When** a key is not a game sprite, or its replacement does not load, that entry is dropped and the log says `[GNX-WARN] class 'Witch' mon_sprite_swap: dropped (...)` with the names.

---

## 17. Tools (tools.json)

**In short:** `tools.json` adds buttons to the in-game **TOOLS** menu and keyboard shortcuts (keybinds). Each button or key runs a list of *actions*, such as "add 1000 gold" or "unlock a cell": cheat menus, debug helpers and test shortcuts without any GML code. The file is loaded only when `manifest.json` has `"tools": "tools.json"` ([4.4](#44-data-file-keys)).

```json
{
  "categories": [
    {
      "label": "WITCH TOOLS",
      "buttons": [
        {
          "label": "+1000 GOLD",
          "actions": [
            { "type": "add_gold", "amount": 1000 }
          ],
          "popup": "Added 1000 gold"
        }
      ]
    }
  ]
}
```

`categories` are the entries of the TOOLS menu, here one, `WITCH TOOLS`. `label` is the text the player sees, `buttons` the clickable buttons inside the category, and `actions` what a button does, in order: here `add_gold` with `amount` 1000. `popup` is a short message box shown after all actions.

### 17.1 Opening the tool menu

In the options window, click the button next to **DEBUG** to open the **TOOLS** menu. GNX always adds it, even when no mod has a `tools.json`. It lists:

1. **CAPTIVES**, the captive guide, and **DIALOGUE**, the dialogue log (once a dialogue was seen), which GNX builds itself ([§17.3](#173-built-in-menus-spawn-and-gnx-debug));
2. the top-level categories of every mod's `tools.json`, in mod load order ([§3](#3-mod-folder-and-loading));
3. **SPAWN** and 4. **GNX DEBUG**, which GNX builds itself ([§17.3](#173-built-in-menus-spawn-and-gnx-debug)).

Every list shows at most 10 entries per page in two columns, with arrow buttons and a page number (such as `1/2`) when there are more. A label too long for its button is cut and ends in `..`. **BACK** goes one level up.

> **When** two mods use the same category label, two identical entries appear: GNX merges all categories into one list without mod names. Use labels that show the mod (`WITCH TOOLS`, not `CHEATS`).

### 17.2 Structure of tools.json

The file is one object with two optional lists: `categories` (top-level TOOLS entries) and `keybinds` ([§17.8](#178-keybinds)). Each category is an object:

| Key | What it means | Type | Default |
|---|---|---|---|
| `label` | Text of the entry. | text | required |
| `buttons` | Buttons shown when the category is opened. | list | none |
| `categories` | Sub-menus with the same keys, nested as deep as you like. | list | none |

```json
{
  "categories": [
    {
      "label": "WITCH SPAWNS",
      "categories": [
        {
          "label": "GOBLINS",
          "buttons": [
            {
              "label": "WARRIOR",
              "actions": [
                { "type": "spawn_mon", "species": 0, "class": 0, "amount": 1 }
              ]
            },
            {
              "label": "RANGER",
              "actions": [
                { "type": "spawn_mon", "species": 0, "class": 1, "amount": 1 }
              ]
            }
          ]
        }
      ]
    }
  ]
}
```

The TOOLS menu shows `WITCH SPAWNS`; it opens a sub-menu `GOBLINS` with two buttons that add one goblin (`species` 0) to troop type 0, Warrior (`class` 0), or 1, Ranger (`class` 1) ([14.2](#142-birth_class-which-troop-the-child-joins)). BACK returns one level at a time.

> **When** a category has both `categories` and `buttons`, only the sub-categories show. A category with neither shows only BACK.

> **When** a category or button has no `label`, the game hits a GameMaker error ("... not set before reading it").

### 17.3 Built-in menus: SPAWN and GNX DEBUG

GNX builds both after all mods have loaded.

**CAPTIVES** is a guide to every captive class, not a cheat. Its first page lists **GAME** (the 14 classes of the base game, with any mod's override of them) and then every loaded mod that adds classes, by the `name` in its manifest. Each opens the list of its classes (a mod's by name). A class's page shows:

- her head (a mod class's `icon`, [6](#6-classes-classesjson); none without one), her whole name when the title cuts it, and her `lore` text from `classes.json`, if she has one;
- **BIRTHS**: one monster head per monster type, the troop type a child of her and that monster joins ([14.2](#142-birth_class-which-troop-the-child-joins)). A birth that has not happened yet in this save shows `?`, like the hover tips in the raid window; the tool action `unlock_breeds` reveals them all. The special classes (Cow, Nyx, Lilith, Cat, Morrigan, Princess) always show theirs;
- **CELLS**: the cells made for her, that is the cells whose `required_class` names her ([9](#9-the-physical-block-how-a-cell-behaves)).

**DIALOGUE** lists the dialogues seen in this save, newest first, as day and first speaker (`D12 LILITH`): the game's story, tutorial and boss scenes and the dialogs of mod events ([QUESTS_SCHEMA.md](QUESTS_SCHEMA.md)). A scene seen again moves to the top; the save keeps the last 100. Clicking one plays it again in the dialogue box, in the current language. A replay changes nothing: it removes no notification, fires no `next_event` and no side effects. A mod event whose mod is no longer installed shows `(gone)` and does not open. The guide's pages are not logged, and dialogues seen before this GNX version are not in the log.

**SPAWN** has three sub-menus:

- **MONSTERS**: one entry per species (Goblin, Hobgoblin, Tentacle, Ogre, then every custom monster type by its `name`, [28](#28-custom-monster-types-monstersjson)), each with `Warrior x1`, `Ranger x1`, `Mage x1` and `Shaman x1`, one per troop type 0–3 ([14.2](#142-birth_class-which-troop-the-child-joins)).
- **UNITS**: a `VANILLA` group with classes 0–13, then one group per mod (folder name in capitals) with its classes. Each button creates one captive in the prison.
- **CELLS**: a `VANILLA` group with the vanilla cells of the build menus, then one group per mod with **every** cell it registered. Each button unlocks that cell in the build menu, with a popup such as `ALTAR unlocked!`.

A button list whose buttons include one starting with `create_unit` (also in your own categories) gets a **RANK** selector on the left: `1`–`5` (stars), `MAX`, `CLONE`, `SPECIAL` (internally 0–7). `create_unit` uses it when it has no `level` ([§17.6](#176-action-reference)).

**GNX DEBUG** holds ten test switches and two buttons, RELOAD MODS and NEW VOICES; the switches' ON/OFF state is never saved.

| Button | What it turns on (its ON popup) |
|---|---|
| PERF LOG | `Perf logging ON (gnx_debug.txt)`: a performance line every 120 frames (about 2 seconds). |
| VERBOSE | `Verbose debug logging ON`: many extra trace lines; use it when a cell or class draws wrong. |
| EVENTS | `Event logging ON (gnx_debug.txt)`: one `[GNX-EVENT] <name> from <source> listeners=<N>` line per event GNX emits (`core:mon_enter`, `core:scene_start` ...), then its payload and the source cell's `slot_data` / `unit_data`. Use it to see which events fire and what a trigger on them can read. |
| RELOAD MODS | A button, not a switch. Saves the game to the autosave slot, reads every mod's files again (JSON, sprites, sounds) and loads the autosave back, without the menu: edit a mod, press it, see the change. Refused while a raid is out or during a trip. The autosave it replaces is kept as `save_file_a.json.bak_reload`. The previous load's images and sounds stay in memory (a cell loaded back mid-scene can still show one until its next phase), so restart the game after many reloads. |
| NEW VOICES | A button, not a switch. Gives every captive (prison, cage, cells) a new moan voice, picked as when she first got one: her class's `voice_map` / `voice_bank` when it has one, otherwise a random voice; bosses always random. Use it after installing or updating a moan mod: captives keep the voice they got, so new voices are otherwise heard only from new captives. A captive whose voice belongs to a removed mod gets a new one by herself. Needs at least one sound mod. |
| FREE COPY | `Floor copies are free`: COPY DOWN in a floor's FLOOR menu (on its starting pillar) costs nothing. |
| SELL ANY | `The trader buys every captive`: every captive can be sold one by one, whatever her class's `sell_lvl` or `is_special` says (the prison's and cage's SELL ALL keep their own rules). For a player stuck with captives no rule lets him sell (a full cage, a full prison). Off by default, and off again at each start. New in 1.6.1. |
| CAPT100 | `Raid capture rate forced to 100%`: every capture roll succeeds (except in `no_capture` encounters, [21.2](#212-map_info)). |
| RAID ROUTES | `Mod raid routes shown on the raid map`: draws every mod stage's cart route, path points and button area on the raid map ([27.4](#274-cart-routes)). |
| TRACE | `Entity lifecycle tracing ON (gnx_debug.txt)` |
| OVERLAY | `GameMaker debug overlay ON (FPS, memory, textures)` |
| PERF HUD | `GNX perf HUD ON (FPS, sprites, VRAM)` |
| RUN ALL | `Off-screen cells now RUN (step culling OFF)` |
| ECON | `Economy probe ON - report every game day in gnx_debug.txt` |

All switches except OVERLAY also log `[GNX-TOOL] set_var <key> = <value>` when clicked, a quick check that the tool menu reacts at all. RELOAD MODS logs `[GNX] RELOAD MODS: mods read again, loading the autosave`.

### 17.4 Buttons

```json
{
  "label": "REFILL MOOD",
  "actions": [
    { "type": "set_val", "key": "mood", "value": 100 }
  ],
  "popup": "Mood refilled"
}
```

This button sets the game value `mood` to 100 and shows `Mood refilled`.

| Key | What it means | Type | Default |
|---|---|---|---|
| `label` | Text on the button. | text | required |
| `actions` | Actions run on click, in order ([§17.6](#176-action-reference)). | list | empty list |
| `popup` | Message shown after the actions. | text | none |
| `toggle` | Makes it an ON/OFF button; names the save-state key that stores ON or OFF ([§17.5](#175-toggle-buttons)). | text | none |
| `undo_actions` | Actions run when a toggle is switched OFF. | list | empty list |
| `undo_popup` | Message shown when a toggle is switched OFF. | text | none |
| `guard` | One condition that must be true before anything runs ([§17.7](#177-guards)). | object | none |
| `guard_fail_popup` | Message shown when the guard is false. | text | none |

Every popup text (`popup`, `undo_popup`, `guard_fail_popup`, keybind popups and the `popup` action) can also be a popup key from your `quests.json`, written in full with your folder name (`"my_mod.witch_hint"`). Any other text is shown as written. Cage escapes write these names without it ([prefix rules](#151-cage_escape-fields)).

### 17.5 Toggle buttons

A button with `toggle` switches between ON and OFF, and GNX adds ` [ON]` or ` [OFF]` to its label.

```json
{
  "label": "LOCK MOOD",
  "toggle": "mood_locked",
  "actions": [
    { "type": "set_continuous", "key": "mood_lock", "value": true }
  ],
  "undo_actions": [
    { "type": "set_continuous", "key": "mood_lock", "value": false }
  ],
  "popup": "Mood locked at 100",
  "undo_popup": "Mood unlocked"
}
```

- The save-state key `mood_locked` stores 1 (ON) or 0 (OFF).
- While it is 0 (or not set), a click runs `actions`, sets it to 1 and shows `popup`; here that starts the "mood lock" effect ([§17.9](#179-continuous-effects)).
- With any other value, a click runs `undo_actions`, sets it to 0 and shows `undo_popup`.
- The label shows `[ON]` only when the key is exactly 1.

Declare the key in the manifest's `save_state.fields` ([§4](#4-manifestjson)), for example `"fields": { "mood_locked": 0 }`.

> **When** a toggle key is not declared, it still works, but the boot test reports `[GNX-TEST] FAIL  T39 missing toggle keys: ...`.

> **When** a save is loaded, every toggle saved ON runs its `set_continuous` actions again, so its effect is back ([§17.9](#179-continuous-effects)). Its other actions are not run again: what they changed is already in the save.

### 17.6 Action reference

An action is an object with a `type` and the fields it needs. GNX knows **41** action types.

- Fields marked *required* have no default; a missing one can cause a GameMaker error ("... not set before reading it") or make the action fail. Numbers must be JSON numbers (`1000`, not `"1000"`).
- A **class or cell reference** (`class_id` of `create_unit` and `create_unit_cage`, `h_type` of `give_blueprint` and `unlock_cell`) can be a number or text: `"my_mod.Witch"`, `"my_mod.ALTAR"`, or a bare name such as `"Witch"` for your own mod. An unknown reference shows `Unknown class (...). Contact modder.` (or `Unknown cell`) and logs `[GNX-WARN] tool class ref '...' not found (mod=my_mod)` (or `tool cell ref`).
- An unknown `type` does nothing and logs `[GNX-TOOL] unknown action type: <type>`. `"type": "gml"` also does nothing and fails the boot test (`[GNX-TEST] FAIL  T37 invalid tool actions: ...`).

**Resources (7)**

| Type | Fields | What it does |
|---|---|---|
| `add_gold` | `amount` (required) | Adds gold; negative values subtract. Never below 0. |
| `add_food` | `amount` (required) | Adds food. Never below 0. |
| `add_milk` | `rarity` (default -1), `amount` (default 1) | Adds milk of rarity 0–4; `-1` adds `amount` of every rarity. |
| `add_orbs` | `amount` (required) | Adds orbs (the vanilla orb counter). Never below 0. |
| `give_item` | `item` (a mod item, [§25](#25-items-and-raid-loot-itemsjson)) and `amount` (default 1); or `item_type`, `data`, `level` (all required) | Gives mod items; or, with `item_type`, creates one inventory item from the game's internal item data (advanced; the actions below are easier). |
| `give_blueprint` | `h_type` (cell reference, required), `fragment` (default false), `lvl` (default 1) | Gives a complete blueprint, or with `"fragment": true` a fragment of level `lvl` (a complete blueprint is level 3). |
| `give_prop` | `prop_id` (required) | Unlocks a prop in the edit-mode menu with the vanilla popup. `prop_id` is the prop's name (`"my_mod.iron_candle"`, or `"iron_candle"` for your own mod; new in 1.5) or its number ([§19.5](#195-prop-ids)). Same as `unlock_prop`. |

**Monsters (5)**

`species`: 0 goblin, 1 hobgoblin, 2 tentacle, 3 ogre. `class`: the troop type 0–3 ([14.2](#142-birth_class-which-troop-the-child-joins)), named 0 Warrior, 1 Ranger, 2 Mage, 3 Shaman in the SPAWN menu.

| Type | Fields | What it does |
|---|---|---|
| `spawn_mon` | `species`, `amount` (required), `class` (optional) | Adds `amount` monsters to that troop type, or without `class` to **each** of the four. A `species` that names no type (an unknown name, or a number outside the type table) does nothing. Use the type's name for a custom type: its number depends on the load order. |
| `set_troop_level` | `species`, `class`, `value` (all required) | Sets the level of that troop type. |
| `add_troop_exp` | `species`, `class`, `amount` (all required) | Adds experience through the normal level-up logic. |
| `set_skill_level` | `species`, `class`, `value` (all required) | Sets the skill level of that troop type. |
| `set_troop_size` | `value` (required, 0–7) | Sets the maximum troop size: 0 = 10, 1 = 25, 2 = 50, 3 = 90, 4 = 150, 5 = 220, 6 = 320, 7 = unlimited. Clamped to 0–7. |

**Captives (2)**

| Type | Fields | What it does |
|---|---|---|
| `create_unit` | `class_id` (class reference, required), `level` (optional) | Puts a new captive in the first free prison slot and shows `<Name> added!`, or `Prison is full!`. Without `level` (or with 0 or less) it uses the RANK selector ([§17.3](#173-built-in-menus-spawn-and-gnx-debug)), so a button cannot force level 0: leave `level` out and pick rank 1. A normal class keeps 0–4 or 6 (CLONE), 5 and 7 become 4; a special class keeps 6 or 7, anything else becomes 5 (MAX). |
| `create_unit_cage` | `class_id` (class reference, required), `level` (default 1) | Adds a **new** cage slot holding a new captive (it does not fill an empty slot), so the cage grows each time. No popup, no capacity check. |

**Unlocks (7)**

| Type | Fields | What it does |
|---|---|---|
| `unlock_boss` | `index` (required, 0–4) | Starts the vanilla intro event of a still-locked boss: 0 Hathor (class 9, the cow), 1 Nyx (10), 2 Selene (11, the goddess), 3 Morrigan (12), 4 Lilith (8). Bastet (13) has no intro event. |
| `unlock_stage_next` | `stage` (required: 0–3, or a stage name, [27.3](#273-naming-stages)) | Discovers raid stage 0 Village, 1 Mountain, 2 Forest or 3 Castle (with the vanilla event for 1–3), or a mod stage, or, if already discovered, raises its highest level by one. The Tower (4, `vanilla.TOWER`) is not accepted: nothing happens. |
| `unlock_breeds` | none | Unlocks all breeding tips, mod classes included. |
| `unlock_cell` | `h_type` (cell reference, required) | Adds the cell to its build menu tab and shows `<NAME> unlocked!`; a cell without a build category shows `Cell has no build category. Contact modder.` |
| `unlock_prop` | `prop_id` (required) | Same as `give_prop`. |
| `unlock_raid` | none | Enables the raid button; it shows at once. |
| `unlock_all_cells` | none | Unlocks every cell in the small, big, tentacle, XL and underground build lists. |

> **When** `unlock_cell`, `give_prop` or `unlock_prop` runs again, it adds a second entry: nothing checks whether it is already unlocked. Protect one-time buttons with a guard and a state key ([§17.10](#1710-full-example)).

**World and time (3):** `add_floor` (no fields) adds a cave floor; `set_day` (`value`, required) sets the day counter, at least 1; `add_day_time` (`amount`, required) adds to the day timer.

**Speed and display (3)**

| Type | Fields | What it does |
|---|---|---|
| `set_speed` | `target` (text), `value` (number), both required | `"world"`: game speed 0–10 (0 pauses); `"cart"`: raid cart speed 0–10; `"range"`: extra cell range 0–20, the total reach on top of each cell's own (it never goes below the CELL RANGE+ upgrades the player bought, and leaves them as they are, so the shop's late FLOOR+ / PRISON SIZE+ offers stay). Clamped; any other `target` does nothing. |
| `swap_mouse` | none | Swaps the mouse buttons for moving the camera and selecting. |
| `show_debug_overlay` | `enable` (default true) | Shows or hides GameMaker's debug overlay. |

**Value setters (2):** `set_val` and `set_var`, each with `key` (text) and `value`, both required, set one game value or global setting. Only the keys below work; any other does nothing and logs `[GNX-TOOL] unknown set_val key: <key>` (or `set_var`).

| `set_val` key | Meaning | Allowed range |
|---|---|---|
| `mood` | Mood | 0–100 |
| `food`, `money`, `orb_num`, `day_timer` | Food, gold, orbs, time of the current day | 0 or more |
| `day` | Day counter | 1 or more |
| `cart_spd` | Raid cart speed | 0–10 |
| `add_range` | Extra cell range, as `set_speed` `"range"` (the shop's upgrades are kept) | 0–20 |
| `sfx_vol`, `bgm_vol` | Sound effect and music volume | 0–1 |
| `alpha_type`, `crate_alpha_type` | Monster (MON TYPE) and prop (PROP TYPE) transparency mode | 0–2 |
| `mon_alpha`, `crate_alpha` | Monster and prop opacity | 0–1 |
| `show_head`, `ui_place` | Vanilla head-display and UI placement options | not clamped |

| `set_var` key | Meaning |
|---|---|
| `w_spd` | Game speed, clamped to 0–10 |
| `gnx_perf_enabled`, `gnx_debug_verbose`, `gnx_debug_events`, `gnx_force_capture_100`, `gnx_free_floor_copy`, `gnx_raid_routes`, `gnx_trace_entities`, `gnx_perf_hud`, `gnx_cull_step_off`, `gnx_econ_on` | The GNX DEBUG switches ([§17.3](#173-built-in-menus-spawn-and-gnx-debug)): `0` = off, any other number = on. |

**Raid screen (3):** `reroll_shop`, `reroll_trade` and `reroll_encounters` (no fields) re-roll the raid shop stock, the trade stock, or the encounters of the open stage. They work only while the raid screen is open, whichever page (map, shop or trade) shows.

**State and messages (6)**

| Type | Fields | What it does |
|---|---|---|
| `set_state` | `key` (text), `value`, both required | Sets a key in your mod's save state ([§4](#4-manifestjson)). |
| `set_continuous` | `key` (text), `value` (true/false), both required | Starts or stops a continuous effect ([§17.9](#179-continuous-effects)). The field is `value`, not `enable`. |
| `fire_event` | `event_id` (text or number, required) | Text: fires a quest event, written with your folder name (`"my_mod.witch_intro"`; GNX adds no prefix here); an unknown ID does nothing. Number: fires that vanilla game event. |
| `fire_trigger` | `hook` (text, required) | Runs the quest triggers of that hook now, from **all** mods. Hooks: [QUESTS_SCHEMA.md](QUESTS_SCHEMA.md). |
| `popup` | `text` (required) | Shows a popup; can be a popup key (`"my_mod.<key>"`). |
| `play_sfx` | `sfx_type` (number, required; not `type`) | Plays a vanilla sound: 0 click, 1 failed click, 2 random click, 3 mail, 4 building, 5 coins, 6 get coin, 7 upgrade, 14 demolish, 16 raid, 21 save, 23 shop, 24 trade. |

**Travel (1):** `travel_map` (`target`, required; `label`, default `target`) opens the travel selector for the map `target` ([§21](#21-multi-map-travel)). It is refused, with a message, while a raid is out, a window is open or the player holds something.

**Debug (2):** `reroll_voices` (no fields) does what the GNX DEBUG button NEW VOICES does: every captive gets a new moan voice. `reload_mods` (no fields) does what the GNX DEBUG button RELOAD MODS does ([§17.3](#173-built-in-menus-spawn-and-gnx-debug)): it saves to the autosave slot, reads every mod's files again and loads the autosave back. While a raid is out or during a trip it is refused with `Reload refused: wait for the raid or the trip to end`.

### 17.7 Guards

A guard is one condition object checked before a button does anything. If it is false, GNX shows `guard_fail_popup` (if set) and stops.

```json
{
  "label": "UNLOCK COW BOSS",
  "actions": [
    { "type": "unlock_boss", "index": 0 }
  ],
  "guard": { "type": "boss_locked", "index": 0 },
  "guard_fail_popup": "Already unlocked"
}
```

The button runs `unlock_boss` only while boss 0 is locked; afterwards a click shows `Already unlocked`.

| Guard `type` | Fields | True when |
|---|---|---|
| `boss_locked`, `boss_unlocked` | `index` | That boss is still locked / is unlocked (numbers as in `unlock_boss`, plus 5 Bastet, unlocked once she is bought from the trader). |
| `stage_undiscovered` | `stage` | That raid stage is not discovered yet (a number or a stage name, [27.3](#273-naming-stages)). |
| `has_unit_slot` | none | The prison has a free slot. |
| `on_screen` | (`screen` is ignored) | The raid screen is open, whatever `screen` says. |
| any quest condition | see [QUESTS_SCHEMA.md](QUESTS_SCHEMA.md) | For example `state_equals`, `state_gte`, `gold_gte`, `floor_gte`, `tower_floor_gte`; state keys come from your own mod. |

> **When** a guard has an unknown type (for example `has_cage_space`, which does not exist), it is false and **always fails**.

> **When** a toggle is switched OFF, its guard is checked too: a false guard keeps the toggle ON.

> **When** a guard uses a text reference (`"my_mod.ALTAR"`), it never matches, because guards do not translate references. `cell_built`, `boss_captured` and similar need numeric IDs here.

### 17.8 Keybinds

A keybind runs actions when the player presses a key; GNX checks them every frame.

```json
{
  "keybinds": [
    {
      "key": "F9",
      "modifier": "ctrl",
      "actions": [
        { "type": "add_food", "amount": 100 }
      ],
      "popup": "+100 food"
    },
    {
      "key": "0-9",
      "modifier": "alt",
      "action_per_key": { "type": "set_speed", "target": "world", "value": 0 },
      "popup_template": "World speed = {key}"
    }
  ]
}
```

- **Ctrl+F9** adds 100 food and shows `+100 food`.
- The second keybind covers the ten number keys with **Alt** held. `action_per_key` is one action (an object, not a list). On Alt+7, GNX copies it and replaces `value` with 7, so the game speed becomes 7; the `0` in the file is only a placeholder. `popup_template` then shows `World speed = 7`.

| Key | What it means | Type | Default |
|---|---|---|---|
| `key` | `"F1"`–`"F12"`, `"A"`–`"Z"` (capitals only), `"0"`–`"9"` (number row, not numpad), `"space"`, `"tab"`, `"escape"`, or the range `"0-9"` (the only range form). | text | required |
| `modifier` | `"none"`: only with Shift, Ctrl and Alt all released. `"shift"`, `"ctrl"`, `"alt"`: that key must be held (others are not checked). Any other value: no check. | text | `"none"` |
| `actions` | Actions for a single key. | list | empty list |
| `action_per_key` | One action for `"0-9"`; its `value` field is replaced with the pressed digit. | object | none |
| `popup` | Message after a single key, or for a range without `popup_template`. | text | none |
| `popup_template` | Message for `"0-9"`; the first `{key}` becomes the digit. Ignored for single keys. | text | none |

Keybinds are blocked while the game locks input (for example during screen transitions), but **not** while a dialog textbox is open.

> **When** `{key}` is written in an action field other than `value`, it stays literal text: only `value` receives the digit.

> **When** a key name is unknown (for example lowercase `"f9"` or `"a"`), the keybind never fires, and the boot test shows `[GNX-TEST] FAIL  T38 invalid keybinds: my_mod(no_vk_code)`.

### 17.9 Continuous effects

A continuous effect runs every frame while active; `set_continuous` starts and stops it. GNX has exactly one: `mood_lock`, which sets mood to 100 every frame. Each mod has its own list of active effects. The list itself is not saved: on load GNX rebuilds it from the toggles saved ON (their `set_continuous` actions). An effect started by a button without a toggle is gone after a load. An unknown effect key is accepted but does nothing.

### 17.10 Full example

With `altar_unlocked` and `mood_locked` declared in the manifest's `save_state.fields` (both `0`), `tools.json`:

```json
{
  "categories": [
    {
      "label": "WITCH TOOLS",
      "buttons": [
        {
          "label": "ADD WITCH",
          "actions": [
            { "type": "create_unit", "class_id": "my_mod.Witch" }
          ],
          "guard": { "type": "has_unit_slot" },
          "guard_fail_popup": "No free prison slot"
        },
        {
          "label": "UNLOCK ALTAR",
          "actions": [
            { "type": "unlock_cell", "h_type": "my_mod.ALTAR" },
            { "type": "set_state", "key": "altar_unlocked", "value": 1 }
          ],
          "guard": { "type": "state_equals", "key": "altar_unlocked", "value": 0 },
          "guard_fail_popup": "ALTAR is already unlocked"
        },
        {
          "label": "LOCK MOOD",
          "toggle": "mood_locked",
          "actions": [
            { "type": "set_continuous", "key": "mood_lock", "value": true }
          ],
          "undo_actions": [
            { "type": "set_continuous", "key": "mood_lock", "value": false }
          ],
          "popup": "Mood locked at 100",
          "undo_popup": "Mood unlocked"
        }
      ]
    }
  ],
  "keybinds": [
    {
      "key": "0-9",
      "modifier": "alt",
      "action_per_key": { "type": "set_speed", "target": "world", "value": 0 },
      "popup_template": "World speed = {key}"
    }
  ]
}
```

- `ADD WITCH` creates a Witch captive unless the prison is full (guard `has_unit_slot`). Because of this `create_unit` button, the category gets the RANK selector, which sets her rank.
- `UNLOCK ALTAR` unlocks the ALTAR and sets `altar_unlocked` to 1; its guard lets it run only while `altar_unlocked` is 0, so the cell is unlocked once.
- `LOCK MOOD` toggles the `mood_lock` effect, and Alt+0 … Alt+9 set the game speed (Alt+0 pauses).

---

## 18. Sounds (sounds.json)

**In short:** `sounds.json` adds moan voices for captives, extra sex-scene sound effects, optional ambience voices for goblins, hobgoblins and ogres, and music. The audio files (OGG Vorbis only) go into the `sounds/` folder, and GNX adds a sound settings page to the options window.

```
my_mod/
  manifest.json      "sounds": "sounds.json"
  sounds.json
  sounds/
    soft_1.ogg
    soft_2.ogg
    orgasm_1.ogg
```

Minimal `sounds.json`:

```json
{
  "voice_banks": {
    "soft": {
      "clips": ["soft_1.ogg", "soft_2.ogg"]
    }
  },
  "sfx": {
    "orgasm": ["orgasm_1.ogg"]
  }
}
```

`voice_banks` defines one bank of moan clips, `soft`; each captive gets one bank as her voice ([§18.3](#183-which-voice-a-captive-gets)). `clips` are file names **inside** `sounds/` (`"soft_1.ogg"`, not `"sounds/soft_1.ogg"`). `sfx` adds a clip to the shared `orgasm` pool ([§18.4](#184-sfx-pools-and-when-sounds-play)).

| Key | What it means | Type | Default |
|---|---|---|---|
| `voice_banks` | Named moan banks: `{ "<bank name>": { "clips": [ ... ] } }`. | object | none |
| `sfx` | File lists for the five effect pools `orgasm`, `bj_slurp`, `bj_gag`, `bj_moan`, `bj_breathe`. | object | none |
| `voice_map` | Fixed voice per class ID ([§18.3](#183-which-voice-a-captive-gets)). | object | none |
| `settings_defaults` | Starting values of the sound sliders ([§18.6](#186-the-sound-settings-page-and-settings_defaults)). | object | built-in values |
| `ambience` | Monster ambience voices ([§18.7](#187-ambience-monster-voices)). | object | none |
| `music` | Gameplay music tracks ([§18.9](#189-music)). | object | none |

### 18.1 Audio files

GNX loads each clip as an audio stream when the mod loads, which works only with **OGG Vorbis** (`.ogg`). Other formats such as `.wav` fail: the log shows `[GNX-SOUND] loaded <file> idx=-1` and the clip is skipped. Convert first, for example with `ffmpeg -i in.wav -c:a libvorbis -q:a 5 out.ogg`. A missing file logs `[GNX-SOUND] file not found: <path>`.

> **When** no clip of a voice bank loads, the bank is not created at all, as `[GNX-SOUND] bank 'my_mod.soft' clips=0` shows.

### 18.2 voice_banks

A voice bank is a named list of moan clips. GNX adds your folder name to the bank name, so `soft` in `my_mod` becomes `my_mod.soft`, and two mods can both have a `soft` bank. When a captive with that voice moans, a random clip of her bank plays.

A bank can also have its own climax clips:

```json
{
  "voice_banks": {
    "soft": { "clips": ["soft_1.ogg"], "orgasm": ["soft_climax_1.ogg"] }
  }
}
```

When a captive with this bank climaxes in a normal cell, one of its `orgasm` clips plays; a bank without `orgasm` uses the shared `sfx.orgasm` pool ([18.4](#184-sfx-pools-and-when-sounds-play)). `clips` is still required.

### 18.3 Which voice a captive gets

GNX picks a voice (a bank plus a pitch) once per captive and stores it on her; it picks again only if she has none. The order:

1. `voice_map` in a `sounds.json`, by class ID;
2. the class's `voice` in `classes.json`;
3. otherwise a random bank from all loaded mods.

Captives of level 6 or 7 (CLONE and SPECIAL in the RANK selector) always get a random bank. The pitch (1.0 = unchanged) comes from the same place as the bank, otherwise it is random between 0.9 and 1.15.

**`voice_map`** gives a class a fixed voice without changing the class, useful for vanilla characters:

```json
{
  "voice_map": {
    "8": { "bank": "soft", "pitch": 0.91 },
    "13": { "bank": "loud", "pitch": 1.1 }
  }
}
```

Class 8 always gets `my_mod.soft` at pitch 0.91, class 13 `my_mod.loud` at 1.1.

Each key is a class ID as text (read as a number, so a mod class's numeric ID works too); `bank` (required) is a bank of **this** `sounds.json` without the folder prefix, and `pitch` is optional.

**`voice` in classes.json** does the same from the class side: `"voice": { "bank": "soft", "pitch": 1.0 }` gives every Witch `my_mod.soft` at pitch 1.0, unless `voice_map` has an entry for her class ID.

> **When** `voice_map` or a class `voice` names a bank, GNX always adds **its own** mod's folder name, so only banks from the same mod's `sounds.json` can be used.

> **When** two mods put the same class ID in `voice_map`, the later-loading mod wins.

> **When** `voice_map` changes later, captives that already have a voice keep it.

**Voice by monster type.** A captive can sound different depending on the monster in her cell, with `by_mon_type` in a class's `voice` or a `voice_map` entry:

```json
{
  "voice": {
    "bank": "soft",
    "pitch": 1.0,
    "by_mon_type": {
      "hobgoblin": "rough",
      "ogre": { "bank": "deep", "pitch": 0.9 }
    }
  }
}
```

With a hobgoblin she uses `my_mod.rough` at her own pitch, with an ogre `my_mod.deep` at 0.9, with goblins or tentacles her normal `soft` voice. A custom monster type ([28](#28-custom-monster-types-monstersjson)) is a key of its own name, next to those (`"wolf": "growl"`); a name no mod declares is ignored with a warning.

- Keys: `goblin`, `hobgoblin`, `tentacle`, `ogre`; a value is a bank name or `{ "bank": …, "pitch": … }`, with your folder prefix added.
- It is checked on every moan. The first monster in the cell decides, and tentacle cells count as `tentacle`. An unlisted type or an unloaded bank uses her normal voice.
- A `voice_map` entry may have only `by_mon_type`: the class keeps its normal voice except for the listed types. `voice_map` wins over the class's `voice` here too.
- Climaxes use the chosen bank's `orgasm` clips if it has some. Nothing is stored in saves.

### 18.4 sfx pools and when sounds play

The `sfx` pools are shared: every sound mod adds its clips to the same five pools.

```json
{
  "sfx": {
    "orgasm": ["orgasm_1.ogg", "orgasm_2.ogg"],
    "bj_slurp": ["slurp_1.ogg"],
    "bj_gag": ["gag_1.ogg"],
    "bj_moan": ["bj_moan_1.ogg"],
    "bj_breathe": ["breathe_1.ogg"]
  }
}
```

When each sound plays (a "thrust" is the moment the vanilla slap sound plays):

| Moment | Normal cell | Oral cell ([§18.5](#185-cell-sound-types-sfx_type)) |
|---|---|---|
| Each thrust | With a chance of MOAN FRQ %, a random clip of the captive's voice bank, at MOAN VOL. | With a chance of MOAN FRQ % (at most 10 %), a `bj_moan` clip at MOAN VOL; otherwise a random `bj_slurp` or `bj_gag` clip at BJ VOL. |
| Ejaculation | With a chance of ORGASM FRQ %, an `orgasm` clip at MOAN VOL, pitch = voice pitch + 0.05. | With a chance of ORGASM FRQ %, a `bj_breathe` clip at MOAN VOL, pitch kept within 0.95–1.05. |

While any mod has voice or sfx clips loaded, the vanilla slap sounds use PLAP VOL and the vanilla ejaculation sound EJ VOL instead of the normal SFX volume.

> **When** no voice bank is loaded anywhere, captives have no voice and no thrust sounds play (moans and all `bj_*` thrust sounds), even if `sfx` clips are loaded.

### 18.5 Cell sound types (sfx_type)

A cell's `cells.json` entry (new cell or patch of a vanilla cell) picks how the captive sounds in it with `sfx_type`:

| `sfx_type` | Each thrust | Ejaculation | Slap |
|---|---|---|---|
| not set | her voice ([§18.4](#184-sfx-pools-and-when-sounds-play)) | her orgasm clip | the game's slap sounds |
| `"bj"` | the oral `bj_*` pools ([§18.4](#184-sfx-pools-and-when-sounds-play)) | `bj_breathe` | the game's slap sounds |
| `"none"` | nothing | nothing | the game's slap sounds |
| the name of a set in `sfx_sets` | a `thrust` clip of the set | a `finish` clip of the set | a `slap` clip of the set |

Vanilla cell 6 and vanilla cell 18 while its third monster slot is in use are oral without the key. Adding `"sfx_type": "bj"` to the ALTAR entry of [8.1](#81-minimal-example-the-altar-cell) makes it oral too.

A set is declared in `sounds.json` and can be used by any mod's cells:

```json
{
  "sfx_sets": {
    "laugh": {
      "thrust": ["laugh_1.ogg", "laugh_2.ogg"],
      "finish": ["laugh_big.ogg"],
      "slap": ["whip_1.ogg"]
    }
  }
}
```

- `thrust` plays with the MOAN FRQ chance at MOAN VOL, `finish` with the ORGASM FRQ chance at MOAN VOL, both at her voice pitch. `slap` replaces the game's slap clips at PLAP VOL.
- A moment the set has no clips for keeps the normal sound: a set with only `thrust` still plays her orgasm clip and the game's slap.
- Sets of the same name from several mods add their clips together. `bj` and `none` cannot be set names.

> **When** a cell's `sfx_type` is not `"bj"`, `"none"` or a set some loaded mod declares, the mod error dialog says `Mod 'my_mod': cell 9301 has sfx_type 'laugh', which is not "bj", "none" or a sounds.json sfx_sets name; it plays the normal sounds`, and the cell plays the normal sounds.

### 18.6 The sound settings page and settings_defaults

When any mod loads voice banks, `sfx` clips or ambience clips, the options window gets a button for a sound page:

| Control | Shown when | Range |
|---|---|---|
| MOAN VOL, PLAP VOL, EJ VOL, BJ VOL | voice or sfx clips are loaded | 0–500 % (steps of 10 %) |
| MOAN FRQ, ORGASM FRQ | voice or sfx clips are loaded | 0–100 % (steps of 1; wraps around) |
| GOB VOL | ambience clips are loaded | 0–200 % |
| AMB GOB | ambience clips are loaded | OFF and the allowed ambience modes ([§18.7](#187-ambience-monster-voices)) |

The values are stored in the save file. `settings_defaults` sets the starting values of the MOAN, PLAP, EJ and BJ controls; GOB VOL and AMB GOB have no key there:

```json
{
  "settings_defaults": { "moan_vol": 0.5, "moan_frq": 15, "orgasm_frq": 5, "plap_vol": 0.5, "ej_vol": 0.5, "bj_vol": 0.5 }
}
```

| Key | What it means | Type | Default |
|---|---|---|---|
| `moan_vol`, `plap_vol`, `ej_vol`, `bj_vol` | MOAN VOL, PLAP VOL, EJ VOL, BJ VOL; 1.0 is shown as 100 %. | number (0–5) | 0.5 |
| `moan_frq` | MOAN FRQ in percent. | number (0–100) | 15 |
| `orgasm_frq` | ORGASM FRQ in percent. | number (0–100) | 5 |

Only the first mod in load order that brings voice or sfx clips sets these values; without `settings_defaults` there, and in a save without stored values, the table defaults apply.

> **When** `settings_defaults` is written, give all six keys: GNX sets only the keys listed.

> **When** a mod has only `ambience` clips, its `settings_defaults` is never applied.

### 18.7 Ambience: monster voices

The `ambience` block adds short voice lines that goblins, hobgoblins and ogres say while on screen, plus one line at the end of a raid. Tentacles have no ambience. A custom monster type ([28](#28-custom-monster-types-monstersjson)) speaks as its own name: the species is the type's name, and a type that no mod gives clips is silent (the others keep playing).

```json
{
  "ambience": {
    "variants": ["balanced", "individual"],
    "species": {
      "goblin": {
        "ambient": ["gob_idle_1.ogg", "gob_idle_2.ogg"],
        "breeding": ["gob_breed_1.ogg"],
        "victory": ["gob_win_1.ogg"],
        "defeat": ["gob_lose_1.ogg"]
      },
      "ogre": {
        "ambient": ["ogre_idle_1.ogg"]
      }
    }
  }
}
```

The player may choose `balanced` or `individual`; goblins get all four clip lists, ogres only `ambient`, hobgoblins stay silent.

| Key | What it means | Type | Default |
|---|---|---|---|
| `variants` | Allowed modes: any of `"balanced"`, `"three_lane"`, `"individual"`; other names are ignored. The modes of all mods are combined. | list | all three |
| `species` | Object with the keys `goblin`, `hobgoblin`, `ogre`, and the name of a custom monster type (GNX 1.5.3). A name no installed mod declares is ignored with a warning. Custom types get victory and defeat lines like the game's. | object | none |
| `ambient` | Normal lines of that species. | list | none |
| `breeding` | Second pool: each time a monster speaks, it is picked with a 45 % chance (if it has clips), otherwise `ambient`. Whether the monster is actually breeding is not checked. | list | none |
| `victory`, `defeat` | Line played once when a raid is won / lost. | list | none |

The clip pools are shared by all mods, like the `sfx` pools. The player picks the mode with **AMB GOB** on the sound page; it starts **OFF**, so nothing plays until it is turned on.

| Mode (label) | Behaviour |
|---|---|
| `balanced` (BAL) | One random on-screen monster per species speaks: goblins every 3–7 s, hobgoblins every 4.5–9 s, ogres every 6.5–12 s. |
| `three_lane` (3-LN) | Three independent voices, each every 3–7 s, each picking a random on-screen monster. |
| `individual` (IND) | Every on-screen monster speaks on its own every 3–6 s. |

- Only monsters on screen (with an 80-pixel margin) whose species has `ambient` or `breeding` clips speak. Nothing plays while the game is paused (speed 0) or the camera is locked (for example during a dialog box).
- Volume is the SFX volume × GOB VOL, also changed by the camera zoom. Pitch varies a little per species (goblin 0.98–1.05, hobgoblin 0.98–1.03, ogre 0.97–1.02).
- At the end of a raid one `victory` or `defeat` clip plays (only with AMB GOB not OFF). The species is picked at random, weighted by the goblins, hobgoblins and ogres in the raid party; only species with clips in that pool count.

### 18.8 Full example

```json
{
  "voice_banks": {
    "soft": {
      "clips": ["soft_1.ogg", "soft_2.ogg"]
    },
    "loud": {
      "clips": ["loud_1.ogg"]
    }
  },
  "voice_map": {
    "13": { "bank": "loud", "pitch": 1.1 }
  },
  "sfx": {
    "orgasm": ["orgasm_1.ogg"],
    "bj_slurp": ["slurp_1.ogg"],
    "bj_moan": ["bj_moan_1.ogg"]
  },
  "settings_defaults": { "moan_vol": 0.6, "moan_frq": 20, "orgasm_frq": 5, "plap_vol": 0.5, "ej_vol": 0.5, "bj_vol": 0.5 },
  "ambience": {
    "variants": ["balanced"],
    "species": {
      "goblin": {
        "ambient": ["gob_idle_1.ogg"]
      }
    }
  }
}
```

Class 13 always gets `my_mod.loud` at pitch 1.1, others their class `voice` or a random bank. `bj_gag` and `bj_breathe` stay empty unless another mod fills them. As the first sound mod in load order, it starts moans a bit louder and more often, and goblins on screen say `gob_idle_1.ogg` once AMB GOB is set to BAL.

### 18.9 Music

`music` adds tracks to the music that plays during the game. The game plays its own 3 tracks in random order, each 2 or 3 times in a row; your tracks join that rotation.

```json
{
  "music": {
    "tracks": ["night_theme.ogg", "drums.ogg"],
    "replace": true
  }
}
```

| Key | What it means | Type | Default |
|---|---|---|---|
| `tracks` | File names inside `sounds/`. | list | required |
| `replace` | `true`: only the mods' tracks play, not the game's own. | true / false | `false` |
| `drop_vanilla` | Game tracks left out of the rotation, by number 1–3: `[1, 3]` keeps only track 2. With `drop_vanilla`, `tracks` is optional. New in 1.6.1. | list | none |

- In a map mod ([§21](#21-multi-map-travel)) the tracks play on that map only, so a map can have its own music: with `replace`, the game's tracks stop on arrival and come back on the return trip.
- `drop_vanilla` works like `replace` but per track: in a map mod, those game tracks stop on that map only. When every game track is dropped and no mod adds a track, the game's 3 tracks play anyway. A number other than 1–3 is a mod error and skipped.
- The tracks use the game's music volume (BGM in the options). The title screen keeps the game's music.
- A quest dialog can have its own music: the event key `music` in quests.json plays an OGG from `sounds/` while that dialog is open, then the gameplay track goes on (new in 1.5.3, [QUESTS_SCHEMA](QUESTS_SCHEMA.md)). It needs no sounds.json.
- New in 1.5.1. Set `"min_gnx_version": "1.5.1"` in the manifest ([4.2](#42-the-version-check)).

> **When** a track file is missing, the `Mod loading problem(s)` box says so (`[GNX] ERROR: Mod 'my_mod': music track 'drums.ogg' not found in sounds/`) and the other tracks still play.

---

## 19. Props (props.json)

**In short:** `props.json` adds decorations (props) such as candles, banners or barrels to the edit-mode prop menu. Each prop has a sprite, a menu group (top, middle or bottom) and a few placement options. A prop can also animate, move and glow, react to the cell next to it and show a counter ([19.7](#197-animation) to [19.11](#1911-counter), new in 1.5). The file is loaded when `manifest.json` has `"props": "props.json"`.

```json
{
  "props": [
    { "id": "iron_candle", "display_name_key": "Iron Candle", "position": "top", "sprite": "gnx:iron_candle", "anchor": "center", "x_random_range": 4, "xscale_random": true }
  ],
  "sprites": {
    "iron_candle": { "strip": "strips/prop_iron_candle.png", "frames": 1, "xorig": 8, "yorig": 16 }
  }
}
```

**What this example does:**

- `props` is the list of props, here one. Its `id` becomes `my_mod.iron_candle`, which GNX turns into a number ([§19.5](#195-prop-ids)).
- `display_name_key` is the button text in edit mode; `position` puts the prop in the **top** menu group with the top default height.
- `sprite` points to the entry `iron_candle` of the `sprites` block, which loads the PNG as a one-frame sprite with its [origin](#2-glossary) at 8, 16, the middle of the bottom edge of a 16×16 image.
- `"anchor": "center"` counts the prop's x from the middle of its passage, as vanilla props do ([19.4](#194-menu-placement-and-drawing)), so the candle is centred on it.
- Each placed candle is shifted sideways by a random −4 to +4 pixels (`x_random_range`) and mirrored at random (`xscale_random`).

Props stand on [passages](#2-glossary), the narrow slots between cells. A passage holds at most one prop per menu group.

### 19.1 File layout

`props.json` is an object `{ "props": [...], "sprites": {...} }` or just the list of props, which then has no custom sprites. Other top-level keys (such as `schema_version`) are ignored. Errors go to `gnx_debug.txt`, for example `[GNX] ERROR: Mod 'my_mod': props file 'props.json' not found` or `[GNX] ERROR: Mod 'my_mod': props must be an array or { props: [...] }`. An entry of the list that is not an object is skipped with `[GNX] ERROR: Mod 'my_mod': props[<n>] must be an object like { "id": "lamp", ... }; skipped`. At the end, `[GNX] registered <n> prop(s)` counts the props that were really registered, followed by `, <k> skipped (see the mod errors)` when some were not.

### 19.2 Prop fields

| Key | What it means | Type | Default |
|---|---|---|---|
| `id` | Prop name in your mod; the prop's name `<folder>.<id>` and its number are made from it ([19.5](#195-prop-ids)). A prop without `id`, or with an `id` used twice in the mod, is skipped with a mod error. | text | required |
| `display_name_key` | Button text in edit mode, shown as written in every language. Anything but text is a mod error, and the `id` is shown. | text | the `id` |
| `code_text` | Stored, but nothing draws it for props. | text | `"?"` |
| `position` | Menu group and default height: `"top"`, `"mid"` or `"bot"`. Any other text is a mod error, and `"bot"` is used. | text | `"bot"` |
| `category` | The group the prop is listed under when a menu row has props of several groups ([19.4](#194-menu-placement-and-drawing)), for example `"Plushies"`; shown in capitals, and the same text in two mods makes one group. Not text: a mod error, and the mod's name is used. | text | the mod's name |
| `sprite` | `"gnx:<key>"` or `"<key>"` from the `sprites` block. Without a usable sprite the prop draws nothing and the log has a mod error. | text | none |
| `anchor` | Where the prop's x is counted from: `"center"` = the middle of the passage, as vanilla props; `"left"` = its left edge ([19.4](#194-menu-placement-and-drawing)). New in 1.5. | text | `"left"` |
| `speed` | Frames per second of the prop's own animation, 0–60; `0` = frame 0 only ([19.7](#197-animation)). New in 1.5. | number | 8 for a sprite with 2 or more frames |
| `random_frame` | `true` = each placed prop starts on a random frame. New in 1.5. | true/false | false |
| `price` | Price stored on the prop's unlock item (an orange print, for example from a quest `prop` reward), **not** a cost for placing it. −1 to 99 999 999. | number | -1 |
| `y_offset` | Vertical shift in pixels from the prop spot, −200 to 200; negative moves up. | number | top -30, mid -10, bot 0 |
| `x_random_range` | Random sideways shift per placed prop, −range to +range pixels; range 0–64. | number | 0 |
| `xscale_random` | `true` = each placed prop is mirrored at random. | true/false | false |
| `locked` | `true` = not in the menu at the start until unlocked ([§19.6](#196-locked-props)). | true/false | false |
| `fx` | Visual effects: pulse, float, rotation, colour and glows ([19.8](#198-visual-effects-fx), [19.9](#199-glows)). New in 1.5. | object | none |
| `react` | Reactions to the cell next to the prop ([19.10](#1910-reactions-to-a-cell-react)). New in 1.5. | object | none |
| `counter` | A number drawn on the prop ([19.11](#1911-counter)). New in 1.5. | object | none |

**Mod errors.** Prop values are checked when the file loads (new in 1.5): numbers and their ranges, true/false, the allowed words, sprites, the display name, and the keys inside `fx`, `react` and `counter`. A value out of range, of the wrong kind or not one of the allowed words gives a line that names the prop and says what GNX used instead, for example:

```
[GNX] ERROR: Prop 'my_mod.iron_candle': speed must be 0-60 (90); 60 is used
```

The prop still loads. These lines also appear in the `Mod loading problem(s)` box after loading. An unknown key inside `fx`, `react` or `counter` is reported the same way, so a typo does not silently do nothing. Not checked: unknown keys directly in a prop entry (a misspelled `"spede"` is simply not used) and `code_text`, which nothing reads.

### 19.3 Sprites block

Same format as in `classes.json` and `cells.json` ([§5](#5-sprites)), with atlas support ([§20](#20-atlas-packing)); the packer reads frame counts from `props.json` too ([20.2](#202-running-the-packer)). Glow masks ([19.9](#199-glows)) and counter digits ([19.11](#1911-counter)) are sprites of this block too.

- A sprite with 2 or more frames animates by itself ([19.7](#197-animation)). Before 1.5 props did not animate: only frame 0 was drawn.
- `"xorig": "center", "yorig": "bottom"` puts the origin in the middle of the bottom edge without typing the image size ([5.3](#53-the-origin)). With `"anchor": "center"` and `"y_offset": 0` such a prop stands on the floor in the middle of its passage, whatever the size of its PNG.
- Scale, rotation, glows at a point and the counter are placed from the origin ([19.8](#198-visual-effects-fx)): for a hanging lamp put the origin at its hook, for a spinning crystal in its middle.

### 19.4 Menu placement and drawing

| `position` | Edit-mode menu group | Default `y_offset` | Drawn |
|---|---|---|---|
| `"top"` | top group | -30 | behind bottom props |
| `"mid"` | middle group | -10 | behind bottom props |
| `"bot"` | bottom group | 0 | in front of top and middle props |

**Where on the passage.** `"anchor": "center"` counts the prop's x from the middle of the passage, as vanilla props do; the default `"left"` counts from the passage's left edge, as in GNX 1.4.8 (new in 1.5). For a new prop use `"center"` with the origin in the middle of the sprite. `x_random_range` and `y_offset` are added to that spot.

**Groups.** When a row (top, middle or bottom) holds props of two groups or more, its button first lists the groups and each group opens only its props. VANILLA comes first, then the groups in the order their props were unlocked. A prop's group is its `category`, else its mod's name (from `manifest.json`); a name too long for the button ends in `..`. Group names are shown as written in every language, like `display_name_key`. A group's prop list has a back arrow to the groups. A group shows the "new" dot while one of its props has not been seen yet (unlocked by a quest or a tool action, for example), like the TOP / MIDDLE / BOTTOM buttons; opening the group clears it. A row with props of one group only opens the prop list directly, as before.

With the mouse over a cell, its props get the same yellow highlight as vanilla props. With the mouse over a passage, every cell a reacting prop of that passage listens to gets a yellow outline ([19.10](#1910-reactions-to-a-cell-react)).

### 19.5 Prop IDs

The game saves props as numbers. GNX makes the number as a [hash](#2-glossary) of `<folder>.<id>`, from 100 to 9999. Every prop has a line in `gnx_debug.txt`:

```
[GNX] prop 'my_mod.iron_candle' -> id=2734 pos=top name="Iron Candle"
```

If two props collide, the later one moves to the next free number, so in that rare case its number depends on the load order. The log says so:

```
[GNX-WARN] prop 'my_mod.iron_candle': number 2734 is taken by 'other_mod.lamp', it gets 2735 (depends on the mod load order; refer to it by name)
```

**Names instead of numbers** (new in 1.5). `give_prop`, `unlock_prop` ([§17.6](#176-action-reference)) and the quest `prop` reward ([QUESTS_SCHEMA.md](QUESTS_SCHEMA.md)) take the prop's name, `"my_mod.iron_candle"`, or just `"iron_candle"` for a prop of the same mod. A name stays right whatever the load order. Numbers still work, also written as text (`"2734"`). A name that no loaded mod has does nothing, and the log says `[GNX] ERROR: prop 'my_mod.iron_candel' is not a prop of any loaded mod (props.json "id", named "Mod.id")`.

> **When** the mod folder or a prop's `id` is renamed, or the mod is removed, placed props of the old name are no longer drawn. Since 1.5 they are not deleted: they are kept aside in the save and come back when a prop of that name is loaded again ([19.12](#1912-props-in-saves)).

### 19.6 Locked props

A prop with `"locked": true` is not in the edit-mode menu at the start; a tool action or quest reward with its name or number unlocks it.

```json
{
  "props": [
    { "id": "witch_banner", "display_name_key": "Witch Banner", "position": "mid", "sprite": "gnx:witch_banner", "locked": true }
  ],
  "sprites": {
    "witch_banner": { "strip": "strips/prop_witch_banner.png", "frames": 1, "xorig": 8, "yorig": 0 }
  }
}
```

A matching tool button:

```json
{
  "label": "UNLOCK BANNER",
  "actions": [
    { "type": "unlock_prop", "prop_id": "my_mod.witch_banner" }
  ]
}
```

Clicking it adds the banner to the middle menu group with the vanilla unlock popup; the unlock is stored in the save. The number from the log (`"prop_id": 3012`) works too.

> **When** `give_prop` or `unlock_prop` runs on an already unlocked prop, it adds it again. Use them only once per locked prop (with a guard and a state key).

### 19.7 Animation

New in 1.5. A prop sprite with 2 or more frames loops through all of them, at 8 frames per second unless `speed` says otherwise:

```json
{ "id": "crystal_lamp", "display_name_key": "Crystal Lamp", "position": "top", "anchor": "center", "sprite": "gnx:crystal_lamp", "speed": 6, "random_frame": true }
```

- `speed` is 0–60 frames per second; `"speed": 0` keeps frame 0, as every prop did before 1.5.
- `random_frame: true` starts each placed lamp on another frame, so neighbours do not flicker in step.
- The animation runs in game time: it stops while the game is paused and follows the game speed. It also runs while the prop is off screen, so it never jumps.
- A prop whose frames move on events (`react`, [19.10](#1910-reactions-to-a-cell-react)) does not loop by itself; a `speed` above 0 next to such a `react` is a mod error. `react.speed` sets how fast its frames play.

> **When** an older mod has a multi-frame prop strip that was meant as one still picture (before 1.5 only frame 0 was drawn), the prop now animates. Add `"speed": 0`.

### 19.8 Visual effects (fx)

New in 1.5. `fx` makes a prop move or change colour. Every part is optional; the parts combine with each other and with the animation.

```json
{
  "id": "spirit_orb", "display_name_key": "Spirit Orb", "position": "mid", "anchor": "center", "sprite": "gnx:spirit_orb", "y_offset": -8,
  "fx": {
    "float": { "height": 3, "period": 3 },
    "rotate": { "speed": 30 },
    "color": { "colors": ["#B0D8FF", "#B48CFF", "#FFB0E0"], "period": 6 },
    "random_phase": true
  }
}
```

**What this example does:** the orb bobs 3 px up and back every 3 seconds, turns 30° per second, and is tinted pale blue, violet, pink and back every 6 seconds. With `random_phase` each placed orb starts at another point of these cycles, so neighbours do not move together. Its origin should be in the middle of the sprite, so it spins in place.

| Part | Keys (range, default) | What it does |
|---|---|---|
| `pulse` | `scale` (0–1, 0.05), `alpha` (0–1, 0), `period` (0.1–60 s, 2) | Grows and shrinks by `scale` (0.05 = ±5 %); `alpha` fades it by up to that much at its smallest. |
| `float` | `height` (0–64 px, 2), `period` (0.1–60 s, 3) | Bobs up from its place and back in whole pixels, never below it. |
| `rotate` | `speed` (−720–720 °/s, 0), `swing` (0–180 °, 0), `period` (0.1–60 s, 4) | Turns at `speed` degrees per second, and/or swings ±`swing` once per `period`. Needs one of the two. |
| `color` | `colors` (2–8 colours), `period` (0.1–60 s, 4) | Tints the sprite through the colours in a circle, once per `period`. White = the sprite's own colours. |
| `glow` | one glow, or a list of up to 8 | Light round the outline, on a marked part of the sprite, or at a point ([19.9](#199-glows)). |
| `random_phase` | true/false (false) | Each placed prop starts at another point of its cycles. |

- **Colours** are written `"#RRGGBB"` (or `"RRGGBB"`), or `[r, g, b]` with 0–255.
- **Times** are seconds of game time: the effects stop while the game is paused and run on while the prop is off screen.
- **Origin:** scale and rotation turn around the sprite's origin (`xorig` / `yorig`). A lamp with its origin on the hook swings like a hanging lamp; a crystal with its origin in the middle spins in place.
- Effects are only drawn: the prop's click area stays where the prop was placed.

### 19.9 Glows

New in 1.5. A glow is light drawn with the prop. `fx.glow` is one glow object or a list of up to 8, so a staff can have a shining gem and a torch a flame light.

```json
{
  "id": "wall_torch", "display_name_key": "Wall Torch", "position": "mid", "anchor": "center", "sprite": "gnx:wall_torch", "random_frame": true,
  "fx": {
    "glow": { "at": [0, -14], "colors": ["#C02008", "#FF7A18", "#FFE24A"], "radius": [5, 9], "alpha": [0.35, 0.75], "period": 1.6, "flicker": 0.4 },
    "random_phase": true
  }
}
```

**What this example does:** a round light sits 14 px above the torch's origin, on the flame. Every 1.6 seconds it goes from small, dim and red through orange to big, bright and yellow, and back. `flicker` makes the change uneven, like a flame, and `random_phase` keeps two torches out of step.

**Where a glow shines**

| Kind | How you write it | What is drawn |
|---|---|---|
| Outline | no `mask`, no `at` | A halo round the whole sprite, behind it. |
| Marked part | `"mask": "gnx:<sprite>"` | Only the pixels painted in the mask light up, with a halo round them, in front of the sprite. |
| Point light | `"at": [x, y]` | A round light at that point, in pixels from the prop's origin (x and y −128 to 128), in front of the sprite. |

**A mask** is a sprite of the props file with the same size and `xorig` / `yorig` as the prop's sprite. Copy the prop's PNG, paint only what should shine (the gem of a staff; the colour does not matter) and make the rest transparent. Give it 1 frame, or as many frames as the prop when the shining part moves.

| Key | What it means | Type | Default |
|---|---|---|---|
| `color`, `colors` | One colour, or a list of 1–8 colours; `colors` wins. The light is added to what is under it, so black adds nothing. | colour or list | white |
| `rings` | Pixel-art rings in exactly these colours, inside first, drawn as they are instead of added light (see below). | list of 1–8 colours | none |
| `alpha` | Brightness 0–1: a number, or `[low, high]`. | number or list | 0.4 |
| `size` | Width of the halo in px, outline and mask glows: a number or `[low, high]`, 0–4 (0–16 with `rings`). | number or list | 1 |
| `radius` | Radius of a point light in px: a number or `[low, high]`, 1–64 (1–16 with `rings`). | number or list | 6 |
| `period` | Seconds of one wave, low → high → low, 0.1–60. | number | 2 |
| `mode` | `"pingpong"`: the colours follow the wave, the first at its low end, the last at its high end. `"loop"`: the colours go round the list once per period, apart from the wave. | text | `"pingpong"` |
| `flicker` | 0–1: an uneven wobble on the wave, like a flame. | number | 0 |
| `offset` | 0–1: moves the glow in its cycle, so two glows are out of step. | number | 0 |
| `style` | Point lights only: `"soft"` fades out to its edge, `"bands"` draws three hard rings (pixel art). | text | `"soft"` |
| `layer` | `"front"` or `"behind"` the sprite. | text | outline behind, mask and point in front |
| `corners` | With `rings`: `true` adds the diagonal corners, so the rings look rounder and fuller. | true/false | false |
| `pulse` | Older key: how far a single `alpha` dips at the low end of the wave, 0–1. Not together with an `alpha` pair. | number | 0 |

A `[low, high]` pair changes with the wave; a single number stays the same. Mask glows and point lights move, turn and mirror with the prop's `fx`, so a gem on a swinging staff keeps shining on the gem.

**Rings.** `rings` draws an aura in fixed colours from the inside out, as a pixel artist would:

```json
{
  "fx": {
    "glow": { "mask": "gnx:staff_gem", "rings": ["#4A0402", "#C21F24", "#FF9192"], "size": [3, 7], "alpha": [0.35, 1], "period": 4, "flicker": 0.15 }
  }
}
```

- At size 3 each of the three colours is a 1 px ring round the gem; as the glow grows to 7 px the rings stretch (3 + 2 + 2 px) and it brightens, then it shrinks and dims again every 4 seconds.
- GNX draws the rings once while loading, one picture for each whole size from low to high, and in play draws one picture per frame, so rings cost almost nothing while playing.
- Loading has limits: at most 128 pictures and 8 MB per glow, and 64 MB for the ring glows of all mods together. A glow over a limit is left out with a mod error. One line at the end of loading sums them up: `[GNX-PERF] ring glows: <n> baked, ~<KB> KB estimated RGBA, <ms> ms, <n> left out over budget`. To stay small, use fewer sizes, or a mask with 1 frame.
- `color` and `colors` are not used next to `rings` (mod error).

> **When** a glow does not look as expected, check the mod errors:
> - a halo wider than 4 px without `rings` falls apart into separate copies, so it is limited to 4 px;
> - a mask of another size or origin than the sprite puts the shine in the wrong place;
> - `size` belongs to outline and mask glows, `radius` and `style` to point lights; `mask` and `at` together use the mask.

### 19.10 Reactions to a cell (react)

New in 1.5. A prop stands on a passage between two slots. With `react` it listens to the cell on one side and changes its frame, flashes or counts when something happens in that cell.

```json
{
  "id": "exit_wheel", "display_name_key": "Exit Wheel", "position": "bot", "anchor": "center", "sprite": "gnx:exit_wheel",
  "react": {
    "side": "right",
    "on": {
      "mon_exit": { "step": 1 },
      "birth": { "flash": { "time": 0.6, "color": "#FFE080", "alpha": 0.7 } }
    }
  }
}
```

**What this example does:** the wheel (an 8-frame strip) moves one frame further each time a monster leaves the cell on the right of its passage; after frame 7 comes frame 0. When a newborn of that cell joins the nest, the wheel flashes yellow for 0.6 s.

| Key | What it means | Type | Default |
|---|---|---|---|
| `side` | Which cell it listens to: `"left"`, `"right"`, `"both"`, or `"facing"` (right; left while `xscale_random` mirrors the prop, so draw the PNG facing right). | text | `"both"` |
| `on` | The events and what to do on each: `{ "<event>": { <actions> } }`. | object | required |
| `speed` | Frames per second of `play`, 0.1–60. | number | 8 |
| `at_end` | Past the last frame: `"loop"` goes on at frame 0; `"hold"` stays on the last (and a step back below frame 0 stays on 0). | text | `"loop"` |
| `stops` | Frames where `"play": "next_stop"` stops: a list such as `[3, 6, 9]`, or `{ "every": 3, "until": 60 }` for 3, 6 … 60. | list or object | none |

**Events**

| Event | When the cell sends it |
|---|---|
| `mon_exit` | A monster that was inside the cell leaves it; once per monster. |
| `scene_start`, `scene_end` | The scene starts; the cell is back to idle. |
| `phase_idle`, `phase_start`, `phase_loop`, `phase_ej`, `phase_birth` | The captive's pictures change to that [phase](#2-glossary). |
| `phase_idle_start`, `phase_start_loop`, `phase_loop_ej`, `phase_ej_birth` | The same for the intermissions ([§23](#23-intermissions)). |
| `birth` | A newborn of the cell joins the nest; only when a child was really given. |
| `milk` | The cell gives a milk item. |

**Actions.** All are optional; several in one event add up, in this order.

| Key | What it does | Type |
|---|---|---|
| `frame` | Jump to this frame (0 = the first); also drops a `play` still running. | number |
| `step` | Move this many frames at once, −64 to 64. | number |
| `play` | Run this many frames forward at `speed`, 1–999; or `"next_stop"`: run up to the next of `stops` (after the last stop: to the end of the strip and on to frame 0, or with `"hold"` to the last frame). Plays from more events queue up. | number or text |
| `flash` | Seconds (0.05–10) of a flash of the sprite's shape that fades out, or `{ "time": …, "color": …, "alpha": … }` (0.4 s, white, 0.6). | number or object |
| `count_set` | Set the prop's counter ([19.11](#1911-counter)), 0–999 999 999. | number |
| `count` | Add to the counter (after `count_set`), −999 999 to 999 999. | number |
| `chance` | How likely the reaction is each time, 0–1. | number |

**Stops: a frame-by-frame story.** A 70-frame strip with

```json
{
  "react": {
    "side": "right",
    "stops": { "every": 3, "until": 60 },
    "on": {
      "mon_exit": { "play": "next_stop" }
    }
  }
}
```

plays 3 frames per monster at 8 frames per second (frames 1–3, 4–6 … 58–60). The 21st monster plays frames 61–69 and lands on frame 0, and the story starts again.

- The cell is looked up when the event happens: a cell built, sold or swapped next to the prop counts at once. The end of a floor, the entrance and an empty slot send nothing.
- A `play` that starts from rest shows its first new frame at once.
- A prop that only flashes or counts keeps its own animation ([19.7](#197-animation)).
- The frame a prop reached, a `play` still running and the counter are saved ([19.12](#1912-props-in-saves)).
- Moving frames on a 1-frame sprite does nothing (mod error); `flash` still works.

> **When** an event never comes:
> - `phase_start` needs a start with its own pictures: vanilla `scr_slot_h_base_start` keeps the idle pictures, so a cell using it sends no `phase_start`. Some vanilla gang and chain scenes draw their ejaculation with the loop pictures and send no `phase_ej`. `scene_start` and `mon_exit` work in all of them.
> - TRANSFER (17) and the tentacle cells (27–34) let their monsters go another way and send no `mon_exit`.
> - A monster that was called but had not reached the cell when the scene ended does not count ([11.4](#114-how-a-scene-runs-with-several-monsters)).
> - Utility rooms send events too: a carry room starting work sends `scene_start`.

### 19.11 Counter

New in 1.5. `counter` draws a number on the prop. The `count` and `count_set` actions of its `react` change it ([19.10](#1910-reactions-to-a-cell-react)), for example to show how many monsters have left the cell next to it.

```json
{
  "id": "tally_sign", "display_name_key": "Tally Sign", "position": "bot", "anchor": "center", "sprite": "gnx:tally_sign",
  "react": {
    "side": "right",
    "on": {
      "mon_exit": { "count": 1 }
    }
  },
  "counter": { "x": 1, "y": -6, "valign": "middle", "color": "#FFFFFF", "outline": "#000000", "max": 9999, "at_max": "loop" }
}
```

**What this example does:** each monster that leaves the cell on the right adds 1. The number is white with a black outline, centred on the point 1 px right of and 6 px above the sign's origin, and after 9999 it starts at 0 again.

| Key | What it means | Type | Default |
|---|---|---|---|
| `x`, `y` | The number's anchor, in pixels from the sprite's origin: x −64 to 64, y −128 to 64. | number | x 0, y 2 px above the sprite |
| `align` | `"center"`, `"left"` or `"right"`: which way the number grows from the anchor. | text | `"center"` |
| `valign` | `"bottom"`, `"middle"` or `"top"`: whether the anchor is the number's bottom edge, middle or top edge. | text | `"bottom"` |
| `angle` | Tilt in degrees, −180 to 180, counter-clockwise, around the anchor. | number | 0 |
| `follow_fx` | `true` = the number moves, grows and turns with the prop's `fx`. | true/false | true |
| `turn_digits` | Own digits only: `false` keeps each digit upright on whole pixels and only steps the digits along the tilt. | true/false | true |
| `color` | Tint of the text or of the digit sprites. | colour | white |
| `scale` | Size, 0.5–4. | number | 1 |
| `max` | Highest number, 1–999 999 999. | number | 9999 |
| `at_max` | Past `max`: `"hold"` stays on `max`, `"loop"` starts at 0. Below 0 it is 0 with `hold` and `max` with `loop`. | text | `"hold"` |
| `pad` | At least this many digits, with leading zeros (`3` shows `007`), 0–9. | number | 0 |
| `show` | `"always"`, or `"hover"`: only with the mouse over the passage. | text | `"always"` |
| `prefix`, `suffix` | Text before and after the number; game font only. | text | none |
| `outline` | Colour of a 1 px outline round the number (times `scale`). | colour | none |
| `digits` | Own digits: a sprite of the props file whose frames 0–9 are the digits 0–9. | sprite | the game font |
| `spacing` | Pixels between own digits, 0–16. | number | 1 |

**Game font.** Without `digits` the number uses the font of the game's `+3` pop-ups over the cells, in the player's language. The first such counter writes the font's size to the log once, so you can size a sign: `[GNX] counter font: line height <N> px, digit width <M> px (scale 1)`.

**Own digits.** `digits` points to a strip of 10 frames with the digits 0 to 9 in that order. The strip is cut into equal frames like any strip ([5.2](#52-where-gnx-takes-the-image-from)), so it needs no padding: 4 × 6 px digits make a 40 × 6 px strip. Every digit takes the width of the widest frame, so the number does not jump when it changes. Fewer than 10 frames, or a missing sprite, is a mod error, and the game font is used.

**On a sign or a plaque.** The anchor is a point of the sprite, so it moves like the sprite's pixels: it is mirrored with the prop (`x` and `angle` change sign, the number stays readable), grows with `pulse` and turns with `rotate`. To place it, find the pixel in the PNG (column and row, counted from 0) and subtract the origin: `x` = column − `xorig`, `y` = row − `yorig`. A plaque drawn tilted 6° clockwise in the PNG takes `"angle": -6`. Pixel art turned by a free angle loses its sharp edges; for sharp slanted numbers draw the digits already slanted and use `"turn_digits": false`.

- The counter is saved with the prop. Each placed prop counts on its own from 0; taking it away and placing it again starts at 0.
- A `counter` whose `react` has no `count` or `count_set` is a mod error: it would always show 0. So are `prefix` or `suffix` together with `digits`.

### 19.12 Props in saves

- **Names.** Placed props are saved with their name (`my_mod.iron_candle`) next to their number (new in 1.5). A save is loaded by name, so a number that changed with the load order does not turn one prop into another; the log says `[GNX] load: prop 'my_mod.iron_candle' was number 2734, is now 2735`.
- **Older saves** have numbers only. GNX gives such a prop its name only when the number is that name's own hash and no other prop name gives the same number. Only a collision at saving time can have pushed another prop onto that number; the prop shown is then wrong with or without the name, as it was with numbers before 1.5. It logs `[GNX] load: prop 2734 from an older save is 'my_mod.iron_candle' (its own number); saved with its name from now on`. When you save over that same save file, GNX first keeps a copy of it, named `<save file>.before_gnx_names` (once; an existing copy is never overwritten). Saving to another slot or the autosave does not use this up, and a copy that cannot be written gives a `[GNX-WARN] save: ...` line instead. If two names give that number, the prop stays saved by number and a `[GNX-WARN] load: prop 2734 from an older save ...` line asks you to check it.
- **A missing mod.** Props whose mod is not loaded are kept aside in the save instead of being deleted, and come back when the mod is loaded again. They are tried again each time a save is loaded: if another prop holds their group on that passage, they wait and come back at the first load after the group is free. Freeing the group during play does not bring them back at once; save and load again. They are gone only when the passage is sold. The log counts them: `[GNX-WARN] load: prop type <N> ('<name>') is not registered (mod missing?); kept aside with the save, back when its mod is` and `[GNX] load: props kept aside on a passage of floor <N>: <n> of missing mods, <n> whose row holds another prop`.
- **What is saved** of a prop: the frame a reacting prop reached, a `play` still running and the counter. Animation loops and `fx` cycles are not saved; after loading they start at another point. A flash is not saved.

### 19.13 Testing

The boot test checks every prop: `[GNX-TEST] PASS  T59 prop_registry valid`, or `[GNX-TEST] FAIL  T59 prop_registry invalid: ...` with the prop number and the problem (`bad_spr`, `no_name`, `bad_pos`, `not_in_order`). Mistakes in prop values are mod errors ([19.2](#192-prop-fields)): search the log for `Prop '`.

---

## 20. Atlas packing

> **Pack again if you packed before 1.5.2.** The packer lost a strip's `frames` when the JSON and the file name differed in capitals (`spr_h_Damona_x.png` in the JSON, `spr_h_damona_x.png` on disk) and guessed the count: a 30-frame strip of 45 x 90 became 15 frames of 90 x 90, so the animation played wrong. Since 1.5.2 the packer matches names without regard to capitals and prints a `[WARN]` for every count it has to guess. GNX compares the atlas with your JSON: if they differ it uses the strip when the mod still ships it, and otherwise shows a mod error asking you to pack again.

**In short:** an atlas is a few large PNG images (*pages*) that hold all sprite frames of a mod, plus `atlas/uv.json`, which says where each frame sits. GNX then loads one texture per page instead of one per [strip](#2-glossary), so booting is faster and uses fewer textures. It is optional: a mod works the same without `atlas/`.

Minimal `atlas/uv.json`:

```json
{
  "atlas_files": ["atlas_0.png"],
  "entries": {
    "spr_unit_icon_witch_head": {
      "frames": [
        { "atlas": 0, "x": 0, "y": 0, "w": 21, "h": 26 },
        { "atlas": 0, "x": 23, "y": 0, "w": 21, "h": 26 },
        { "atlas": 0, "x": 46, "y": 0, "w": 21, "h": 26 }
      ],
      "xo": 10,
      "yo": 13
    }
  }
}
```

and the matching sprite entry in `classes.json`:

```json
{
  "icon_head": { "strip": "strips/spr_unit_icon_witch_head.png", "frames": 3, "xorig": 10, "yorig": 13 }
}
```

- `atlas_files` lists the page images inside `atlas/`, here one.
- `entries` has one entry per strip, named after the strip's file name without folder and `.png`.
- `frames` gives each frame's place: `atlas` is the page number (0 = first file), `x`/`y` the top-left corner, `w`/`h` the size. `xo`/`yo` are the [origin](#2-glossary).
- The `classes.json` entry finds `spr_unit_icon_witch_head` by name and draws its three frames from `atlas_0.png`; the strip PNG itself is not loaded.

### 20.1 Folder structure

```
my_mod/
  manifest.json
  classes.json
  strips/          original strips (keep them; the packer reads them)
  atlas/           written by the packer
    atlas_0.png
    atlas_1.png
    uv.json
```

### 20.2 Running the packer

The packer is a separate Python tool: `python gnx_atlas_pack.py <mod_folder_path>`, with Python 3 and Pillow (a standalone `.exe` is in `tools/gnx_atlas_pack/`). It reads the PNGs in `strips/`, packs their frames into pages of up to 4096×4096 and writes `<mod>/atlas/`. Since 1.5.3 frame counts and origins come from every data file the manifest names (`classes`, `cells`, `items`, `props`, `raids`, `quests`, `tools`, `sounds`), from `classes.json` and `cells.json`, and from the manifest's `monster_art`. A strip named in none of them gets a guessed count and a `[WARN] <strip>.png: no "frames" for it ..., guessed <n>. Check it.` line: give it a sprite entry with `frames`. Extra keys in its `uv.json` (`atlas_version`, `atlas_size`, `padding`) are not read by GNX.

Measured on one two-mod setup (results depend on the mods and the computer):

| Metric | Without atlas | With atlas |
|---|---|---|
| Texture pages | 373 | 7 |
| Estimated VRAM | ~576 MB | ~320 MB |
| Boot time | 94 s | 1.8 s |

### 20.3 uv.json format

| Key | What it means | Type | Default |
|---|---|---|---|
| `atlas_files` | Page file names inside `atlas/`, in order. | list | required |
| `entries` | One object per strip, named after the strip's file name without folder and extension. | object | required |
| `frames` | Per frame: `atlas` (page number), `x`, `y`, `w`, `h` (pixel rectangle). A frame with `w` or `h` 0 is empty and skipped. | list | required |
| `xo`, `yo` | Origin of the sprite. | number | 0 |
| `ox`, `oy` | In a frame, new in 1.5.4: where the rectangle sits in the whole frame, for frames trimmed of their transparent border. | number | 0 |
| `w`, `h` | In an entry, new in 1.5.4: the size of the whole frame. Needed with trimmed frames. | number | each frame's own |

### 20.4 How GNX uses the atlas

1. At the start of your mod's loading, before classes, cells and props, GNX loads `atlas/uv.json` and starts loading every page, if the file exists. Pages finish in the background within moments of the game starting, and an atlas sprite draws nothing until its page is ready.
2. For each sprite in a `sprites` block, GNX takes the file name of its `strip` (or `path`, or the first file of a `frames` list) without folder and extension, and looks for that entry in **your own** `uv.json`, ignoring case (`strips/spr_h_Witch_x.png` finds `spr_h_witch_x`). A `"folder"` sprite is looked up by the folder name.
3. Found: the sprite comes from the atlas and the PNG is not loaded. Not found: the PNG loads normally. Both can be mixed.
4. The frame count comes from `uv.json`. When your entry's `frames` gives another number, the log says `[GNX-WARN] my_mod: <sprite> has <n> frames in the atlas, the JSON says <m>`. If the mod still ships the strip, GNX loads the strip instead (the line ends in `: using the strip`). Otherwise the atlas frames are used and a mod error asks you to pack again: `Mod 'my_mod': its atlas has other frame counts than its JSON (first: <sprite>; ...). Pack the atlas again with a current gnx_atlas_pack.`
5. The origin is `xo`/`yo` from `uv.json`, unless your entry sets `origin_from` or a non-zero `xorig`/`yorig`: then that wins for this sprite only.

Atlas sprites work everywhere strips do: birth sprites, `carry_base_spr`, naked layers, class icons and the infant in BIRTH cells. `from_game` sprites, quest portraits and the multi-map `map_sprite` never use the atlas.

Useful log lines:

- `[GNX-PERF] mod "my_mod" atlas mode: 1 texture pages (~64.0 MB), 120 sprite refs, 0 page(s) failed to load, 0 entr(y/ies) left out, 2 strip(s) loaded outside the atlas`: the atlas was loaded. The size is the video memory of the pages; every strip loaded outside the atlas is one more texture.
- `[GNX-ATLAS] ERROR: malformed uv.json for my_mod`: invalid JSON; the mod loads its strips normally.
- `[GNX-ATLAS] ERROR: my_mod: failed to load atlas_3.png`: one page is missing or damaged (each page's PNG checksums are checked before it loads). Since 1.5 the entries on it are left out, and those sprites load from their strip PNGs instead when the mod still has them; the other pages work.
- `Mod 'my_mod': atlas page atlas_3.png has not loaded yet, its sprites stay invisible until it does.`: a mod error when a page is still loading after 2 minutes.
- `[GNX-ATLAS] INVALID: mod=my_mod entry=<name>: <reason>; not used`: an entry has a frame on a page that did not load, or outside its page, or a value that is no number (the first 20 are listed, then a count). That sprite loads from its strip PNG instead (new in 1.5). A frame with `w` or `h` 0 is an empty frame, not an error.
- `[GNX-ATLAS] ERROR: my_mod: uv.json needs atlas_files (a list of PNGs) and entries; atlas not used, the mod's strips load one by one`

### 20.5 Known limits

> **When** the packer trims transparent borders, the frames jump around: every frame is drawn at the entry's `xo`/`yo`. Give each frame its `ox`/`oy` and the entry its `w`/`h` (new in 1.5.4), or leave the frames **untrimmed**, as `gnx_atlas_pack` does.

> **When** a sprite uses a `frames` **list of files**, treat it as not using the atlas: GNX looks up only the first file's name, and a matching entry would replace the whole list.

> **When** two strips in different folders have the same file name, they share one atlas entry, because only the file name is looked up.

> **When** a strip is added or changed, re-run the packer: GNX draws what is in the pages, not in `strips/`. This includes `folder` sprites.

> **When** a mod ships with an atlas, keep its `strips/` too: an atlas entry that cannot be used falls back to its strip PNG.

---

## 21. Multi-map travel

**In short:** a mod can add its own map: a second nest with its own floors, cells, prison and raids. The player travels between the village and the mod maps.

```json
{
  "name": "Outpost",
  "version": "1.0.0",
  "compatible_game_versions": ["1.40"],
  "map": "outpost",
  "map_info": {
    "label": "Outpost",
    "map_sprite": "outpost_map.png",
    "return_label": "Village",
    "travel": "advanced",
    "travel_cost": { "gold": 50, "food": 10, "days": 1 },
    "unlock": { "type": "stage_cleared", "stage": 1, "min_level": 2 }
  },
  "map_start": {
    "floors": 1,
    "money": 400,
    "food": 60,
    "goblins": 5,
    "troops": [{ "type": "hobgoblin", "kind": 0, "num": 2 }],
    "cells": [
      { "h_type": 1, "slot_type": 0, "floor": 1 }
    ]
  }
}
```

**What this example does:**

- `"map": "outpost"`: everything else the mod adds (classes, cells, quests, tools, sounds, props, raid encounters) loads only on its own map `outpost`.
- `map_info`: the travel menu entry, available once Mountain (stage 1) has its lvl 3 open: `min_level` counts levels from 0, so 2 is lvl 3, which opens after enough wins at lvl 2. Each trip to or from the Outpost costs 50 gold and 10 food and takes a day.
- `map_start`: the first visit starts with one extra floor, 400 gold, 60 food, 5 goblins, 2 hobgoblin Warriors (`kind` 0) and a WALL 1 cell on floor 1.

**Raids with nothing to capture.** For a dungeon fought for its loot or for quest progress, list its encounters in `no_capture`:

```json
{
  "map_info": {
    "label": "Outpost",
    "no_capture": [
      { "stage": 2, "level": 1 },
      { "stage": 2, "level": 2 }
    ]
  }
}
```

`no_capture` goes into the `map_info` of the manifest above, next to its other keys (left out here).

Winning Forest lvl 2 or lvl 3 on the Outpost then brings loot, and counts for quests and unlocks, but the cage stays empty; the player sees "Nothing to capture here". A vanilla boss among the enemies can still be captured, so boss progress on your map is never blocked. Pair it with `raid_spawns` for the enemies you want there ([§13](#13-raid-spawns-and-the-trade-shop)).

> **When** a mod must also work for players still on GNX 1.4.8: `map_info` is new in 1.5; before, it was called `map_button`. GNX 1.5 still reads `map_button`, so a mod written with `map_button` works in both versions, but `travel_cost`, the new `map_start` keys and cell names in `map_start` work only in 1.5. A mod with both `map_info` and `map_button` gets `map_info` and a warning in the `Mod loading problem(s)` box.

### 21.1 map

Not set or `"vanilla"`: the mod belongs to the village map. `"all"`: it loads on every map. Any other text: it belongs to that map and loads only there; the map ID is usually your folder name. A mod can also add content to **another** mod's map by using the same `map` value without `map_info` and `map_start`.

**A list of maps** loads the mod on each map it names, and only there (new in 1.5). Example: a class that should appear both in the village and on your Outpost, but not on other mods' maps:

```json
{ "map": ["vanilla", "outpost"] }
```

- The mod keeps one folder name, so its classes and cells get the same hash IDs on every listed map (unless another mod on one of the maps already took that number, [3.4](#34-duplicate-ids)), and a captive carried between them stays the same class.
- `map_info` and `map_start` describe the one mod map in the list (`"outpost"` here). A list naming two or more mod maps can still carry content for all of them, but its `map_info` and `map_start` are ignored and reported in the `Mod loading problem(s)` box.

> **When** `map` is an empty list `[]`, the mod would load nowhere: GNX reports it and treats the mod as a village mod.

### 21.2 map_info

| Key | What it means | Type | Default |
|---|---|---|---|
| `label` | The map's name in the travel menu and on the load page. | text | the `map` ID |
| `map_sprite` | PNG in your mod's `sprites/` folder, drawn as the raid panel's world map while on this map. Make it 133 × 113 like the game's own map (`spr_map`): only the top 133 × 91 shows, the FRONT / BACK bars cover the rest. A 133 × 91 picture works too. | text | none |
| `nest` | `[x, y]` on this map's raid map where raid carts to mod stages leave from ([27.4](#274-cart-routes)). Set it with a `map_sprite` that shows the nest elsewhere. | [x, y] | `[200, 59]` |
| `no_capture` | Raid encounters of this map that can be fought and won (loot, quest progress) but capture nobody, vanilla enemies included: a list of `{ "stage": 0-4, "level": 0-2 }` (stage and encounter level as in [13.1](#131-stages-and-encounter-levels)). The Tower (stage 4) has only level 0, the normal tower, and level 1, the endless tower: a Tower `"level": 2` is accepted but never matches. Bosses (vanilla boss classes) stay capturable, since capturing one records its defeat. The player gets a note when the raid ends. Only on this mod's own map; the village's raids are never touched. A wrong entry is a mod error and left out. | list | none |
| `return_label` | The village's name in the travel menu while on this map. | text | `"Return"` |
| `travel` | What may be taken along to or from this map: `"none"` (nothing: no gold, food, monsters or prisoners; new in 1.6.1), `"simple"` (gold, food, basic goblins), `"advanced"` (also a TROOPS tab with every monster type, one section per type, amounts set with the game's number pad) or `"complex"` (also a CAPTIVES tab: prisoners are dragged into the destination's free prison places). A trip between two maps uses the higher setting, except that `"none"` on either map wins: nothing is taken along in either direction, whatever the other map allows. Items travel on every trip, `"none"` included ([21.4](#214-how-travel-works)). A quest can raise it during play with the side effect `raise_travel` (new in 1.5.6, [QUESTS_SCHEMA.md](QUESTS_SCHEMA.md)); `"simple"` lifts a `"none"` map. Any other value is a mod error and works as `"simple"`. | text | `"simple"` |
| `vanilla_stages` | Hides, moves, re-pools or re-rewards the vanilla raid stages on this map only ([27.5](#275-changing-the-vanilla-stages-on-your-map)). | object | none |
| `shop`, `trader` | Hide, move or re-skin the raid shop and the trader on this map, show them only while a condition holds, and give the trader its own classes ([27.6](#276-the-shop-and-the-trader-on-your-map)). New in 1.5.6. | object | the vanilla ones |
| `travel_cost` | What a trip to or from this map costs: `{ "gold": …, "food": …, "days": … }`, each optional ([21.4](#214-how-travel-works)). A trip between two maps uses the higher value of each. | object | free |
| `unlock` | A condition, or a list that must all hold, in quest condition format ([QUESTS_SCHEMA.md](QUESTS_SCHEMA.md)). Until then the map is hidden from the world map and the travel menu; the first time it holds, the map unlocks for good on every map with `New map: <label> (travel from the world map)`. `state_*` conditions read this mod's own state. Any other value (text, number, true/false, `null`) is a mod error and keeps the map hidden (new in 1.5.1; GNX 1.5.0 opened the map at once), and so does a list entry that is no object. An empty list `[]` means the same as no `unlock`: the map is available from the start. | object or list | always available |
| `x`, `y`, `return_x`, `return_y` | Old 1.4.7 keys, ignored since 1.4.8; leave them out. | number | — |

**Travel cost.** The cost is paid from the map the player leaves, on departure. The selector shows it in its title (`Trip: 50 gold, 10 food, 1 day`), and the gold and food it needs cannot be taken along. While the trip cannot be paid, the selector's red warning line says `! Not enough for the trip (…)` and TRAVEL does nothing. `days` pass on arrival.

### 21.3 map_start

`map_start` is applied once, on the first visit; later visits find the map as the player left it.

| Key | What it means | Type | Default |
|---|---|---|---|
| `floors` | Extra floors below the entrance floor (floor 0): `2` gives floors 0, 1 and 2. | number | `0` |
| `money`, `food`, `mood` | Starting values, set only when given. | number | — |
| `goblins` | Basic goblins at the start; `0` for none. | number | `5` |
| `troops` | Other monsters: `[{ "type": "hobgoblin", "kind": 0, "num": 4 }]`. `type` is `goblin`, `hobgoblin`, `tentacle` or `ogre` (or 0–3); `kind` is the [troop type](#2-glossary), 0–3: 0 Warrior, 1 Ranger, 2 Mage, 3 Shaman (default 0). | list | none |
| `prisoners` | Captives in the prison: `[{ "class": 3, "level": 2, "num": 2 }]`. `class` is a class ID or reference (`"my_mod.Witch"`); `level` 0–4 for normal classes (special classes get 5). A new map's prison has 5 places (more with `prison`); extra prisoners are skipped. | list | none |
| `prison` | Prison places, as bought in the raid shop: 5, 11, 22, 44 or 66; a number between two takes the next one up. New in 1.5.6. | number | 5 |
| `range` | CELL RANGE+ upgrades bought, 0–4. New in 1.5.6. | number | 0 |
| `troop_size` | Troop size upgrades bought, 0–7 (the raid troop limit 10, 25, 50, 90, 150, 220, 320, no limit). New in 1.5.6. | number | 0 |
| `cages` | Cage places on the raid cart, 1–4. New in 1.5.6. | number | 1 |
| `cart_speed` | Raid cart speed, 1.0–1.5 (the shop adds 0.1 per purchase). New in 1.5.6. | number | 1.0 |
| `floors_allowed` | How many floors the raid shop sells on this map without the Tower's conditions (beating the Tower boss and climbing it), at the usual price; at most 10. For a map with no Tower, which would otherwise stop at 5 floors. Only raises the map's value; the quest side effect `allow_floors` raises it later. New in 1.6.1. | number | 0 |
| `cells` | Cells built at the start: `{ "h_type": …, "slot_type": …, "floor": … }` each. `h_type` is a number or a cell reference (`"my_mod.MY CELL"`, or `"MY CELL"` for your own cells). `slot_type` and `floor` default to 0; a floor that does not exist is skipped. | list | none |
| `unlock_cells` | Cells unlocked in the build menu from the start: `[2, "my_mod.MY CELL"]`, also cells with `"locked": true`. | list | none |

> **When** `unlock_cells` names a vanilla cell, the village gets it too once the player has been to this map, because unlocks are shared ([21.4](#214-how-travel-works)). A map mod's own cells stay on its map.

Numbers in `map_start` and `travel_cost` may also be written as text (`"400"`); other text uses the default. A `cells` entry with an `h_type` number that no cell has is skipped with a mod error (new in 1.5).

`python tools/build_mod.py <mod_dir> <game_dir>` ([§26](#26-checking-your-mod-schemas-and-check_modpy)) checks `map_info` and `map_start` before deploying (unknown condition types, unknown monster types, cells on floors that do not exist, a missing `map_sprite` file) and deploys the map image from `sprites/`.

### 21.4 How travel works

- **Where:** the round button in the top-left corner of the raid panel's world map opens the travel menu with every other reachable map, village included (the in-game guide has a TRAVEL page). A selector then shows what to take along (see `travel`) and the trip's cost.
- **Travel is refused** while a raid is out (`Can't travel while a raid is out.`), a window is open or the player holds something.
- **A `"none"` map** (`map_info.travel`, new in 1.6.1): on a trip to or from it the selector shows only the trip's cost and `Nothing can be taken along.` Gold, food, monsters and prisoners stay where they are; the trip cost is still paid, and the shared inventory still travels. Once a quest raises the map (`raise_travel`), its new setting applies both ways.
- **The inventory is shared** by all maps: items (milk, blueprints and their torn pieces, bells, orbs) travel with the player on every trip and join the destination's inventory, so blueprint pieces found on different maps complete each other.
- **Unlocks are shared** by all maps and merged on arrival. Boss progress, raid stages and encounters stay with each map.
- **A map the player is not on is frozen:** no births, income or day timer while away. The day counter itself is shared, so time never goes backwards.
- **Saves** store every visited map. If the current map's mod is no longer installed, the player goes back to the village with a short notice; the map stays in the save and returns when the mod is reinstalled.
- **Several map mods:** each map gets its own travel entry. If two mods declare `map_info` or `map_start` for the same map, the first in load order owns it and the other is reported in the `Mod loading problem(s)` box; its content still loads on that map.
- **Tool action** `travel_map` with `"target": "<map ID>"` opens the selector for that map ([§17](#17-tools-toolsjson)).
- **Quests** can follow the player between maps (new in 1.5): the trigger hook `map_arrive` runs once after every trip, the conditions `on_map`, `map_visited` and `map_unlocked` tell where the player is and has been, and the side effect `unlock_map` opens a map from a quest. A mod's save state is kept per map, so a storyline that spans maps reads `map_visited` / `map_unlocked` instead of state keys. Details: [QUESTS_SCHEMA.md](QUESTS_SCHEMA.md).
- **Limits:** one map per mod. A map's nest uses the vanilla backgrounds and walls; only the raid panel's world map can be replaced (`map_sprite`).

### 21.5 disabled_cells: cells left out of the build menu on a map

New in 1.6.1. `disabled_cells` in `manifest.json` lists cells the player cannot build on the maps your mod loads on: they are missing from the build menu tabs and from CUSTOM. Any mod can use it, map mod or not.

```json
{
  "map": ["vanilla", "outpost"],
  "disabled_cells": [
    "my_mod.OLD CELL",
    { "outpost": [25, 37, "MY CELL", "other_mod.PIT"] }
  ]
}
```

**What this example does:** `my_mod.OLD CELL` is left out on both maps the mod loads on. On the Outpost, CLONE (25), GIANT (37), the mod's own `MY CELL` and another mod's `PIT` are left out too; in the village they stay in the build menu.

- **An entry** is a cell, or an object `{ "<map ID>": [cells] }`. A cell on its own counts on every map the mod loads on (`map`, [21.1](#211-map)); the cells in an object count only on the map they are listed under. `"vanilla"` is the village. A one-map mod needs only the plain list: `"disabled_cells": [25, 37]`.
- **Cells:** vanilla cells by number ([Appendix A](#appendix-a-vanilla-ids-and-cell-list)); names such as `"GIANT"` are not read, because some vanilla cells have another name inside the game than in the build menu (CLONE is `CLONE_B`). Mod cells as `"mod.NAME"`, or your own cells as `"NAME"`.
- **Nothing else changes:** the cells stay unlocked (they show on other maps, and `unlock_cell` still unlocks them), cells already built keep working, `map_start.cells` still builds them, and COPY DOWN still copies them. Nothing is saved: the list is read again at every mod load, so an edit takes effect at the next start or trip.
- **Several mods** on one map: every cell any of them lists is left out.
- **Mod errors** (`Mod loading problem(s)` box, the rest of the list still counts): `disabled_cells` that is no list (ignored), a cell that does not exist (skipped), a map that is not one of the mod's `map` values, or a map whose value is no list.

---

## 22. Scene timing: frame counts, start, ej and loop strips

**In short:** new in 1.5. A mod cell can give each phase of its scene more frames than vanilla, play its start a set number of times, set how the ejaculation holds, and let the captive's strips loop a short animation inside a longer phase. All these keys sit in `physical`; a cell without them plays exactly as before.

```json
{
  "physical": {
    "scr_idle": "scr_slot_h_state_idle",
    "scr_h": ["scr_slot_h_big_start", "scr_slot_h_base_wait", "scr_slot_h_base_sloop", "scr_slot_h_base_floop", "scr_slot_h_base_wait", "scr_slot_h_base_ej", "scr_slot_h_base_wait"],
    "scr_draw": "scr_draw_slot_gnx",
    "frames": { "idle": 4, "start": 6, "loop": 8 },
    "start_loops": [2, 3],
    "ej_holds": [4, 6],
    "ej_start": 3,
    "ej_hold": 5,
    "loop_scale": true
  }
}
```

This is part of the `physical` block of a big fixed-mode cell such as BIG ALTAR ([§11](#11-multi-monster-cells)) with its own frame counts.

**What this example does**

- `frames`: the idle strips have 4 frames, the start strips 6 and the loop strips 8; the ejaculation is drawn with the loop strips (or with a `phase_3` table of 8 frames, when the cell has one). Every strip of the cell, the monsters' too, needs these counts ([22.5](#225-the-frame-rule-for-every-mod-cell)).
- `start_loops`: the start plays 2 or 3 times (vanilla 3–5).
- `ej_holds`, `ej_start`, `ej_hold`: the ejaculation holds 4 to 6 times, starting on frame 3 and holding on frame 5 of the 8 loop frames. For 8 frames these are also the defaults ([22.3](#223-the-ejaculation-ej_holds-ej_start-ej_hold)), so the two keys could be left out here; write them to pick other frames.
- `loop_scale`: each loop part lasts 8 / 5 times as long as in vanilla, so it plays as many cycles as vanilla.

### 22.1 physical.frames

| Key | Phase | Default |
|---|---|---|
| `frames.idle` | 1, idle; also the start of cells that are not big | 2 |
| `frames.start` | 0, the start of big cells (`base_body` `"big"` with `scr_slot_h_big_start`) | 2 |
| `frames.loop` | 2 and 3, the loops and the ejaculation (drawn with the loop pictures, or the cell's `phase_3` table) | 5 |
| `frames.birth` | 4, birth | 2 |
| `frames.birth_ej` | the `phase_birth_ej` strip after the labour, in cells on the GIANT birth scripts ([9.5](#95-scr_idle-and-scr_h-the-scene-scripts)). New in 1.5.6. | as `frames.birth` |

The Phase column gives the [phase](#2-glossary) numbers, the same as the `human_spr` tables `phase_0` to `phase_4`: 0 start, 1 idle, 2 loop, 3 ejaculation, 4 birth.

Each count is a whole number from 1 to 64; a phase left out keeps the vanilla count.

- Every frame lasts as long as in vanilla, so more frames make a longer animation: one cycle, the start and the ejaculation get longer. The two loop parts still end after 6–7 seconds each, unless `loop_scale` is on ([22.4](#224-loop_scale)).
- Frames the scripts react to move with the count: the squirt vanilla plays on frame 2 of 5 comes on frame 4 of 10.
- The log shows the counts used: `[GNX-FRAMES] BIG ALTAR: frames per phase (start, idle, loop, ej, birth) = <counts>`. `frames.ej` is not used outside underground cells, and `frames.start` not in cells that are not big; the log says so.

`frames` works only together with:

- `human_spr` mode `fixed` or `class_map` (the class sheets of `base+class` have the vanilla counts);
- `scr_draw` `scr_draw_slot_gnx` or `scr_draw_slot_parts`;
- the scene scripts `scr_slot_h_state_idle`, `scr_slot_h_big_start`, `scr_slot_h_base_start`, `scr_slot_h_base_wait`, `scr_slot_h_base_sloop`, `scr_slot_h_base_floop`, `scr_slot_h_base_ej` and `scr_slot_h_base_ej_2`, the GIANT birth scripts `scr_slot_h_giant_birth` and `scr_slot_h_giant_birth_ej` (since 1.5.6), or the independent places script `scr_slot_h_gnx_places` ([11.5](#115-independent-places)).

Otherwise `frames` is ignored with a mod error that names the reason, for example `[GNX] ERROR: Cell 'BIG ALTAR': physical.frames needs human_spr mode fixed or class_map; ...`. Cells on the tentacle scripts keep the vanilla counts. Underground cells have their own timing keys ([§24](#24-underground-cells)).

### 22.2 start_loops

How many times the start plays: a whole number from 1 to 99, or `[min, max]` for a random count each scene. Vanilla plays the start 3–5 times. It works for every cell with `scr_slot_h_big_start` or `scr_slot_h_base_start`, with or without `frames`, and for underground cells (where it defaults to 1).

### 22.3 The ejaculation: ej_holds, ej_start, ej_hold

The vanilla ejaculation plays from frame 2 of the 5 loop frames and holds on frame 3, 5 to 7 times.

| Key | What it means | Type | Default |
|---|---|---|---|
| `ej_holds` | How many holds: a whole number 1–99, or `[min, max]`. Works with `scr_slot_h_base_ej`, `scr_slot_h_base_ej_2` and in underground cells, with or without `frames`. | number or list | 5–7 |
| `ej_start` | The first ejaculation frame, counted from 0 in the loop frames. | number | 2 of 5, moved in proportion |
| `ej_hold` | The held frame, counted the same way. | number | 3 of 5, moved in proportion |

`ej_start` and `ej_hold` are used by cells with `frames` and by underground cells. Without them the key frames keep their place in proportion: with 8 loop frames they are 3 and 5, with 10 frames 4 and 6.

A count written as text or outside 1–99, or a pair with min above max, is a mod error and the default is used.

### 22.4 loop_scale

`"loop_scale": true` makes each loop part (slow and fast) last `frames.loop / 5` times its vanilla 6–7 seconds, so a 10-frame loop plays as many cycles as vanilla, in 12–14 seconds per part. It works for cells with `frames` and for underground cells. It is off by default because a longer scene means fewer scenes, so less gold, mood and pregnancies per hour.

### 22.5 The frame rule for every mod cell

When a mod cell loads, GNX checks its strips (new in 1.5): every captive strip in the `human_spr` tables and every monster strip in `monster_art`, `mon_spr`, `mon_spr_hob`, `mon_spr_ogr` and the placement keys must have the frame count of its phase. Without `frames` these are the vanilla counts: start 2, idle 2, loop 5, ejaculation 5, birth 2.

- **Fewer frames** than the phase needs is a mod error naming the strip, where it is used and the count it needs, for example `[GNX] ERROR: Cell 'BIG ALTAR': strip 'gob_back_loop' (mon_spr_p1.loop) has 3 frames, it needs 5 per row`. The game goes on; the strip only shows wrong frames.
- **More frames** that are not a whole multiple of the count is only a log line, because one strip can hold several rows (skins, placements) or be shared with a longer phase: `[GNX-FRAMES] BIG ALTAR: strip '<key>' (<where>) has 7 frames, the phase uses 5 per row; the last 2 are not shown`.
- A 1-frame strip is a still picture and always fits. Hand strips (`spr_array[3]`, `spr_c_array[3]`) are not counted. Game sprites and the class sheets are not checked.
- In a cell with its own counts, a monster type the cell allows but which has no own `start` or `loop` strips is reported: it would be drawn from the vanilla sheets, which have 2 and 5 frames.

### 22.6 Looping captive strips

A captive strip can be shorter than its phase and loop its own frames, for example a 2-frame breathing head over an 11-frame start:

```json
{
  "sprites": {
    "big_altar_start_head": { "strip": "strips/spr_h_big_altar_start_head.png", "frames": 2, "loop": true, "origin_from": "spr_h_base_big_start_head" }
  }
}
```

- `"loop": true`: the whole strip is one row that repeats (frames 0, 1, 0, 1 … for as long as the phase).
- `"loop": <n>` with 2 or more: `n` frames per row, for a strip with several rows (one per skin in `class_map` mode).
- Only the captive's strips loop (the `human_spr` tables, hair included). Monster strips, `touch` and `enter`, and the underground tentacle never loop: they need the phase's count, with or without `loop`, and a short one marked `loop` is a mod error that says so.
- A looping strip fits any phase length, so the frame rule ([22.5](#225-the-frame-rule-for-every-mod-cell)) accepts it.

> **When** two sprite entries use the same PNG with the same `frames` and origin, GNX loads it once ([5.2](#52-where-gnx-takes-the-image-from)), and `loop` belongs to that one sprite. Both entries must agree on `loop`: the first one wins and the clash is a mod error. For a different `loop`, use a copy of the PNG under another name.

---

## 23. Intermissions

**In short:** new in 1.5. An intermission is a short extra phase between two main phases of a scene, with its own captive and monster pictures: for example a few frames in which the monster changes its grip between the loop and the ejaculation. Any mod cell can declare up to four in `physical.intermissions`; a cell with independent places can also declare a fifth, `ej_end`. Vanilla cells are never changed.

```json
{
  "physical": {
    "intermissions": {
      "idle_start": { "speed": 4, "loops": 2 },
      "loop_ej": { "frames": 6, "speed": 10, "loops": [1, 2] }
    }
  },
  "human_spr": {
    "mode": "fixed",
    "base_body": "standard",
    "phase_loop_ej": {
      "spr_array": [-1, "gnx:altar_le_head", "gnx:altar_le_breast", -1, "gnx:altar_le_leg", -1, -1],
      "spr_c_array": [-1, -1, -1, -1, -1, -1, -1]
    }
  },
  "mon_spr": {
    "loop_ej": {
      "body": {
        "leg_any": { "alpha": "gnx:gob_altar_le", "line": "gnx:gob_altar_le_line" }
      }
    }
  }
}
```

These keys are added to a fixed-mode standard cell such as the ALTAR of [10.3](#103-fixed), next to its own `phase_1` and `phase_2` tables, `mon_spr` and `sprites`.

**What this example does**

- `idle_start` plays when a scene starts, before the start: 2 frames (the default, the frame count of the start it leads into) at 4 frames per second, twice. It has no pictures of its own, so the captive and the goblin show the pictures of the start, slowed down (for the captive of a standard cell those are her idle pictures).
- `loop_ej` plays after the loop, before the ejaculation: 6 frames at 10 frames per second, once or twice, with its own captive table `phase_loop_ej` and its own goblin body `mon_spr.loop_ej`. All these strips need 6 frames.

| Name | Played | Pictures when it has none of its own |
|---|---|---|
| `idle_start` | when the scene starts, before the start; in a scene without a start, before the loop | the start's (or the loop's) |
| `start_loop` | after the start, before the loop; only in a scene with a start | the loop's |
| `loop_ej` | after the loop, before the ejaculation | the ejaculation's (outside underground cells: the loop's) |
| `ej_birth` | after the ejaculation, when the captive gives birth in the cell (tentacle-script and underground cells) | the birth's |
| `ej_end` | after a monster's ejaculation, before it leaves; only in cells with independent places ([Independent places](#independent-places-intermissions-ej_end-join_skip-and-speed)) | the monster's `ej` strips, else its `loop` strips |

| Key in an intermission | What it means | Type | Default |
|---|---|---|---|
| `frames` | Frames of the intermission, 1–64. | number | the frames of the phase it leads into |
| `speed` | Frames per second, 0.1–60. | number | 8 |
| `loops` | How many times it plays: a whole number 1–99, or `[min, max]`. | number or list | 1 |

### 23.1 Pictures

All optional, by the intermission's name:

- **captive:** `human_spr.phase_<name>`, built like `phase_1` ([10.3](#103-fixed)); in `class_map` mode per class or in `default` ([10.5](#105-class_map));
- **monsters:** `mon_spr.<name>`, and the same in `mon_spr_hob`, `mon_spr_ogr` and the placement keys: a block like `loop` (`head`, `body`, `hand`, `pen`, `touch`, `enter`, [C.2](#c2-mon_spr-reference)). With `monster_art` an intermission is a phase block of the same name ([10.9](#109-monster_art-reference)). Without it the monsters keep the strips of the phase the intermission leads into;
- **captive hands:** `physical.hand_frames.frame_<name>` ([9.7](#97-hands-hand_x-hand_y-hand_xscale-hand_angle-hand_frames));
- **underground cells:** `tent_spr.<name>` and `milk_spr.<name>` ([§24](#24-underground-cells)).

**The frame rule.** The intermission's strips need its `frames`; captive strips may loop ([22.6](#226-looping-captive-strips)). Where it borrows the pictures of the next phase (no own table, no own monster strips, or no `mon_spr` at all, which means the vanilla monster sheets), its `frames` must be that phase's count. Otherwise a mod error says what to add, for example `[GNX] ERROR: Cell 'ALTAR': intermission idle_start has 4 frames but no phase_idle_start table, so the captive is drawn with the phase_1 art (2 frames); add phase_idle_start, give both the same count, or mark those strips "loop": true`.

### 23.2 Which cells

Intermissions work with:

- the base scene scripts (`scr_slot_h_big_start` or `scr_slot_h_base_start`, `scr_slot_h_base_wait`, `scr_slot_h_base_sloop`, `scr_slot_h_base_floop`, `scr_slot_h_base_ej`, `scr_slot_h_base_ej_2`): GNX puts each declared intermission into the cell's `scr_h`, right before the script it leads into, so you do not list it;
- the tentacle scene scripts (`scr_slot_h_tent_idle`, `scr_slot_h_tent_sloop` … `scr_slot_h_tent_birth_ej`);
- underground cells ([§24](#24-underground-cells));
- independent places ([11.5](#115-independent-places)), per monster and with `ej_end`, new in 1.5.1 ([Independent places](#independent-places-intermissions-ej_end-join_skip-and-speed)).

These are mod errors, and the intermission is ignored:

- other scene scripts (gang, chain, milk, cow, giant birth …): `[GNX] ERROR: Cell '<name>': physical.intermissions works with the base and tentacle scene scripts and underground cells, not <scripts>; ignored`;
- `ej_birth` with the base scripts: the captive gives birth in a BIRTH cell, not in this one;
- `start_loop` in a scene without a start;
- an unknown name.

### 23.3 How they play

- Intermissions play no sounds and no squirts. An underground cell keeps milking during them.
- A save made during an intermission restores its pictures.
- Each intermission sends its own event to reacting props, such as `phase_loop_ej` ([19.10](#1910-reactions-to-a-cell-react)).
- **Patches** ([§12](#12-patching-vanilla-cells-and-classes)) can merge `phase_<name>` tables into a mod cell and can replace its `scr_h` (the cell's intermissions are put in again), but cannot add or change `intermissions`.

---

## 24. Underground cells

**In short:** new in 1.5. An underground cell is a big cell sunk into the ground: its pit reaches 75 px below the floor line, and the floor it stands on gets a deeper band so the pit fits. GNX brings everything except the captive: a tentacle scene with milking, two walls, the cell floor, the tentacle and the floor band. A mod adds a cell with `"category": "ug_breed"` and the captive's sprites.

```json
[
  {
    "name": "WITCH PIT",
    "category": "ug_breed",
    "price": 800,
    "physical": {
      "required_class": "my_mod.Witch",
      "frames": { "idle": 2, "loop": 6, "ej": 6 },
      "sq_x": 38,
      "sq_y": [20],
      "sp_x": 38,
      "sp_y": [20]
    },
    "human_spr": {
      "mode": "fixed",
      "phase_1": {
        "spr_array": [-1, "gnx:pit_idle_head", -1, -1, "gnx:pit_idle_body", -1, -1],
        "spr_c_array": [-1, -1, -1, -1, -1, -1, -1]
      },
      "phase_2": {
        "spr_array": [-1, "gnx:pit_loop_head", -1, -1, "gnx:pit_loop_body", -1, -1],
        "spr_c_array": [-1, -1, -1, -1, -1, -1, -1]
      },
      "phase_4": {
        "spr_array": [-1, "gnx:pit_birth_head", -1, -1, "gnx:pit_birth_body", -1, -1],
        "spr_c_array": [-1, -1, -1, -1, -1, -1, -1]
      }
    },
    "milk_spr": { "loop": "gnx:pit_milk" },
    "infant_spr": "gnx:pit_egg",
    "sprites": {
      "pit_idle_head": { "strip": "strips/spr_pit_idle_head.png", "frames": 2, "xorig": 0, "yorig": 86 },
      "pit_idle_body": { "strip": "strips/spr_pit_idle_body.png", "frames": 2, "xorig": 0, "yorig": 86 },
      "pit_loop_head": { "strip": "strips/spr_pit_loop_head.png", "frames": 6, "xorig": 0, "yorig": 86 },
      "pit_loop_body": { "strip": "strips/spr_pit_loop_body.png", "frames": 6, "xorig": 0, "yorig": 86 },
      "pit_birth_head": { "strip": "strips/spr_pit_birth_head.png", "frames": 2, "xorig": 0, "yorig": 86 },
      "pit_birth_body": { "strip": "strips/spr_pit_birth_body.png", "frames": 2, "xorig": 0, "yorig": 86 },
      "pit_milk": { "strip": "strips/spr_pit_milk.png", "frames": 6, "xorig": 0, "yorig": 86 },
      "pit_egg": { "strip": "strips/spr_pit_egg.png", "frames": 8, "xorig": 0, "yorig": 86 }
    }
  }
]
```

**What this example does**

- `"category": "ug_breed"` makes an underground cell. GNX fills in everything the entry leaves out: the scene scripts, layers, walls, floor, tentacle, band and payout ([24.1](#241-what-gnx-fills-in)). The cell is listed under **NEW → CUSTOM** and built for 300 + 800 gold: 300 for the new big slot (the BIG CELL slot price, [8.4](#84-category-build-menu-tab-and-cell-size)) and 800, its `price`; the CUSTOM entry of an empty big slot builds it for its `price` only.
- `required_class` lets only the Witch in: fixed-mode pictures fit one class.
- `frames`: idle 2, start 2 (left out), loop 6, ejaculation 6, birth 2. The cell has no `phase_0` and no `phase_3`, so the start is drawn with the idle table and the ejaculation with the loop table; their counts must match those tables.
- `sq_*` / `sp_*`: the squirt and the splash start 38 px from the strip's left edge and 20 px below the floor line, in the pit.
- `milk_spr.loop`: the milk overlay; the other phases borrow it ([24.5](#245-milking-milk_spr)).
- `infant_spr`: the newborn, here an egg: 2 labour frames, then 6 frames of the egg coming out ([24.6](#246-birth-and-the-newborn-infant_spr)).
- All strips share one canvas, 77 × 161 px, with `yorig` 86: 86 px above the floor line and 75 below it.

### 24.1 What GNX fills in

Every key the cell writes itself stays as written.

| Key | GNX value |
|---|---|
| `physical.allow_preg`, `max_mon_num`, `anal`, `slot_dirt_init`, `character_row` | `true`, `0`, `-1`, `0`, `0` (no monsters come: the tentacle is part of the cell) |
| `physical.scr_idle`, `scr_h`, `scr_draw` | the underground scene `scr_slot_h_gnx_ug_*`, and `scr_draw_slot_gnx` |
| `physical.layers` | legs, breast, head, milk overlay (type 21), tentacle (type 20, `spr_gnx_ug_tent_ready`), cell floor (`spr_gnx_ug_floor`) |
| `physical.underground`, `underground_gap` | 75, 5 ([24.2](#242-below-the-floor-line)) |
| `physical.frames` | idle 2, start 2, loop 5, ej 5, birth 2 |
| `physical.hand_x` … `hand_angle` | empty: no captive hands |
| `physical.sq_x`, `sp_x` | `-1`: no squirt, drips or splash until you set them; the log says `[GNX-UG] mod 'my_mod': underground cell 'WITCH PIT' has no sq_x / sp_x - no squirt, drips or splash; set sq_x, sq_y, sp_x, sp_y in physical` |
| `physical.sp_spr` | `"spr_sp_v_start"`, the vanilla splash of the tentacle cells |
| `physical.transfer` | `false` ([24.7](#247-effects-transfer-and-the-frog-shrine)) |
| `sprites.wall`, `sprites.wall_2` | the GNX walls; the cell's swap button switches between them ([8.7](#87-sprites-and-the-wall-key)) |
| `tent_spr` | the tentacle shows only in the empty cell ([24.4](#244-the-tentacle-tent_spr)) |
| `human_spr.base_body` | `"big"` |
| `band_spr` | the GNX floor band |
| `spawn_info` | `{ "coin": 0, "mood": 2, "coin_mul": false, "mood_mul": false }`, as the vanilla tentacle walls |

**Who can enter.** In `class_map` mode the cell lets in the classes listed in `classes` (any class when there is a `default`), unless it has its own `required_class`. In `fixed` mode set `required_class`; without it every class can enter and the log warns: `[GNX-WARN] mod 'my_mod': underground cell 'WITCH PIT' uses fixed sprites without required_class - every class can enter`.

**The GNX graphics** are PNGs of the GNX installation, in `GNX_assets`: `gnx_ug_wall_1.png`, `gnx_ug_wall_2.png`, `gnx_ug_floor.png`, `gnx_ug_tent_ready.png` and `gnx_ug_band.png`. When one is missing, that part is not drawn, nothing else breaks, and the log says so once, for example `[GNX-UG] spr_gnx_ug_floor is not in the game: put gnx_ug_floor.png into GNX_assets (the installer names each PNG spr_<file name>); the cell floor is not drawn`. A mod can bring its own `wall`, `wall_2` and `band_spr` instead; a mod that gives its own `wall` but no `wall_2` keeps one wall. Layers can use the GNX parts by name, `"spr_gnx_ug_floor"` and `"spr_gnx_ug_tent_ready"`.

> **When** an underground cell is unlocked by a tool button, `unlock_cell` with its name works as for any cell; `unlock_all_cells` unlocks underground cells too.

### 24.2 Below the floor line

| Key | What it means | Type | Default |
|---|---|---|---|
| `physical.underground` | Pixels of the cell below the floor line, 1–140. | number | 75 for `ug_breed`, else none |
| `physical.underground_gap` | Free pixels of ground between the bottom of the pit and the next floor's ceiling, 0–64. | number | 5 for `ug_breed`, else 0 |
| `band_spr` | Top-level key: the floor tile of floors with an underground cell, drawn instead of the vanilla tile and repeated across the room. | sprite | the GNX band |

- **Floors move.** A floor with an underground cell gets a band `underground + underground_gap − 32` px deeper than vanilla (32 px is the vanilla space between the floor line and the next ceiling): 75 + 5 gives 48 px, so that floor is 188 px tall instead of 140. When such a cell is built the floors below move down, with their cells, props and monsters; when it is removed they move back up. Floors without one keep 140 px. Saves keep the layout.
- **The band** must be as tall as the floor tile plus the extra band: 28 + 48 = 76 px. The first underground cell with `band_spr` sets it for all such floors. A shorter band leaves a gap and the log says `[GNX-UG] the floor band is <h> px tall, a floor with <n> px extra needs <m> px (band_spr or gnx_ug_band.png); the rest stays uncovered`.
- **The canvas.** All sprites of the cell share one canvas, and `yorig` is the number of pixels above the floor line: a 161 px canvas with a 75 px pit has `yorig` 86. The GNX walls: the first is 77 × 183 px (108 px above the floor line, up to the ceiling), the second 77 × 161 px (86 px above, a lower wall). GNX puts the bottom 75 px of each below the floor line, whatever its height; for your own wall in `sprites.wall`, give `yorig` = its height − 75 (108 for a 183 px wall).
- **Drawing.** The cell is drawn as usual, then its part below the floor line again, over the floor band. Use `scr_draw_slot_gnx`: other draw scripts are not drawn below the floor line. A rotated layer (a hand with an angle) is not drawn below the floor line either; the log says so once per sprite.
- Clicking and the hover highlight use the part above the floor line, as in other cells.
- The log shows the setup: `[GNX-UG] WITCH PIT: underground=75 gap=5 -> floor band +48 px where built`, and `[GNX-UG] floor bands now: <list>` when the floors move.

### 24.3 The scene

An underground cell has no monsters: the captive and the tentacle play the scene on their own, like a vanilla tentacle wall (unless monsters join it on top, [9.11](#911-self-running-cells-the-tentacle-scripts)):

```
idle → start (start_loops times) → loop, slow then fast → ejaculation → payout and pregnancy roll → birth → rest → idle
```

Declared intermissions play in between ([§23](#23-intermissions)). Between scenes the captive rests in idle, as in the tentacle cells; a captive still pregnant (Bastet) starts the next birth at once.

| Key | What it means | Type | Default |
|---|---|---|---|
| `physical.frames.idle`, `.start`, `.loop`, `.ej`, `.birth` | Frames per row of each phase, 1–64. | number | 2, 2, 5, 5, 2 |
| `physical.speed.idle`, `.start`, `.loop`, `.loop_fast`, `.ej`, `.birth` | Frames per second of each phase, 0.1–60. `loop_fast` is the second part of the loop: stronger (bigger squirt), not quicker. | number | 1, 6, 9, 7, 9, 1 |
| `physical.start_loops` | How many times the start plays, 1–99 or `[min, max]`. | number or list | 1 |
| `physical.ej_holds`, `ej_start`, `ej_hold` | As in [22.3](#223-the-ejaculation-ej_holds-ej_start-ej_hold). The ejaculation works as in the tentacle cells: the first hold lasts 0.5–1 s, the middle ones 0.75–1.5 s, the last 2–3 s. | number or list | 5–7 holds, frames 2 and 3 of 5 |
| `physical.loop_scale` | As in [22.4](#224-loop_scale). | true/false | false |
| `physical.birth_rounds` | Labour: how many times the captive loops the birth frames, 1–99. | number | 3 |
| `physical.birth_rest` | Seconds the captive keeps the birth frames after the newborn is out, 0–60; `0` = straight to idle. | number | 2 |
| `physical.hand_frames.frame_0` | Hand frames during the start, like `frame_1` … `frame_4` ([9.7](#97-hands-hand_x-hand_y-hand_xscale-hand_angle-hand_frames)). | list | none |

**The captive's pictures** come from `human_spr` in `fixed` or `class_map` mode ([§10](#10-cell-sprites-human_spr-and-monster_art)), one table per phase: `phase_0` start, `phase_1` idle, `phase_2` loop, `phase_3` ejaculation, `phase_4` birth. Without `phase_0` the start uses `phase_1`, and without `phase_3` the ejaculation uses `phase_2`; their frame counts must then match, or those strips must loop ([22.6](#226-looping-captive-strips)). `phase_1`, `phase_2` and `phase_4` are needed. Every strip follows the frame rule with the cell's own counts ([22.5](#225-the-frame-rule-for-every-mod-cell)).

### 24.4 The tentacle (tent_spr)

Layer type 20 draws the tentacle. Its own sprite (GNX: `spr_gnx_ug_tent_ready`) shows in the empty cell; `tent_spr` gives a sprite per phase:

```json
{ "tent_spr": { "start": "gnx:pit_tent_start", "loop": "gnx:pit_tent_loop", "ej": "gnx:pit_tent_ej" } }
```

- Keys: `start`, `idle`, `loop`, `ej`, `birth` and the intermission names. `"spr_empty"` hides the tentacle in that phase.
- A main phase without a key draws the layer's own sprite; an intermission without a key draws no tentacle.
- Without `tent_spr` at all, the tentacle shows only in the empty cell.
- Tentacle strips need the frame count of their phase; they never loop.
- In `class_map` mode a `classes` entry, `default` or a leg entry can bring its own `tent_spr` (new in GNX 1.5.2, [Underground cells](#underground-cells-milk-and-newborn-per-class)); a class without one gets the cell's.

### 24.5 Milking (milk_spr)

There is no milking phase: while the captive has milk, she is milked alongside whatever the cell plays.

- Every `milk_interval` frames one milk item goes to the storage, with the icon over the cell; after `milk_items` items her milk is used up.
- She gets milk after giving birth in this cell, from a milk-producing class, or brought along from another cell.
- Layer type 21 draws `milk_spr` of the current phase while she is milked. The keys are those of `tent_spr`; `"spr_empty"` hides the milk in a phase.

| Key | What it means | Type | Default |
|---|---|---|---|
| `physical.milk_items` | Milk items per milking, 0–99; `0` turns milking off for the cell. | number | 4 |
| `physical.milk_interval` | Frames between two items, 1–36 000 (900 = 15 s at speed 1, as MILK 2). | number | 900 |
| `physical.speed.milk` | Frames per second of milk strips that run on their own clock. | number | 7 |
| `milk_spr` | Milk overlay per phase. | object | none |

How a milk strip plays:

- A strip with the phase's frame count (or whole rows of it) moves with the captive.
- A strip marked `"loop": true`, or one whose count does not fit the phase (5 frames in a 2-frame phase), runs on its own clock at `speed.milk`. So one 5-frame milk strip can serve every phase.
- **A strip with several rows** (one per `character_row`, shared by cells on different rows) that runs on its own clock needs `"loop": <frames of one row>`, for example `"loop": 5` for 3 rows of 5 frames. Give it whenever a strip has several rows: the length gives the frames of all rows together, not how many rows there are.

  | Cell on | Without `"loop": <n>`, GNX reads the strip as | The log |
  |---|---|---|
  | row 0 | one row | nothing by itself. When the same strip is also drawn on a later row (on its own clock or in step with the phase), GNX reports once more that the row-0 cells read it as one row. A strip drawn only on row 0 cannot be checked. |
  | row 1 or more | the rows the cell needs: rows 0 and 1 for a cell on row 1, and so on | a line asking for the number (a mod error for a strip marked `"skins": 3`) |

  Before GNX 1.5.2 such a strip played its whole length as one cycle, and a cell on row 1 or more showed the wrong rows.
- A phase without its own strip borrows one, so the milk shows whenever it comes. Without any `milk_spr` the items still come in but nothing is drawn: `[GNX-UG] WITCH PIT: no milk_spr - milk items come in, but no milk is drawn`.
- **Skin tones** (new in GNX 1.5.2): milk drawn over the breast shows her skin, so a strip can hold a block per skin tone, 3 blocks per row like the body strips of a normal class ([5.5](#55-how-frames-are-arranged-in-a-strip)): a 5-frame milk loop becomes 15 frames, skin 0, 1, 2. Mark such a strip in `sprites` with `"skins": 3`, as the newborn's ([24.6](#246-birth-and-the-newborn-infant_spr)):

  ```json
  { "pit_milk": { "strip": "strips/spr_h_pit_milk_loop.png", "frames": 15, "skins": 3, "xorig": 0, "yorig": 86 } }
  ```

  | Captive | Block she gets |
  |---|---|
  | a normal class (she has a skin tone), in a `class_map` cell | hers |
  | a special class (one skin) | the first |
  | anyone, when the marked strip is too short (below) | the first |

  - Only the mark makes the blocks. GNX does not guess them from the length: 10 frames can be two rows of one block (a cell with two rows) or one row with a second block. A strip without the mark is one block per row, as before.
  - On the milk's own clock a marked strip loops the frames of one block in one row (15 frames in a 2-frame phase: 5; for several rows, see above).
  - With `"loop"`, give the frames of one block, `"loop": 5`, not `"loop": true`: `true` loops the whole strip, through all three tones.
  - A marked strip with fewer than 3 blocks of the frames it plays (in each row up to the cell's) is a mod error when the cell loads, once per strip: `[GNX] ERROR: Mod 'my_mod': milk strip 'gnx:pit_milk' (milk_spr.loop) is marked "skins": 3 but has 10 frames, fewer than 3 blocks of 5. ...`.

  Before 1.5.2: GNX 1.5.1 ignores the mark and draws the first block for everyone.
- Keep the type 21 layer GNX writes, `[21, "spr_empty", false, -1]`: a layer whose sprite is `-1` is never drawn.

> **When** a declared `milk_spr` names a strip GNX cannot find, or has no phase key, the whole mod is not loaded (new in 1.5.1, [Underground cells](#underground-cells-milk-and-newborn-per-class)). That part also shows how a `class_map` cell gives each class its own `milk_spr`.

### 24.6 Birth and the newborn (infant_spr)

`infant_spr` is the newborn, for example an egg: one block of frames (or one per skin tone, below). First come the labour frames, spread over each loop of the birth frames; then the frames of the newborn coming out. The child joins the nest on the last frame.

| Key | What it means | Type | Default |
|---|---|---|---|
| `physical.infant_labour_frames` | Frames of `infant_spr` that belong to the labour, 1–64. | number | as many as `frames.birth` |
| `physical.infant_speed` | Frames per second of the rest of `infant_spr`, 0.1–60. | number | 8 |
| `physical.infant_time` | Seconds for the rest of `infant_spr` instead, 0.1–600; wins over `infant_speed`. | number | not set |

- Without `infant_spr` nothing is drawn and the birth ends after 0.5 s.
- **Skin tones** (new in GNX 1.5.2): a newborn that shows the mother's colours can have a block per skin tone. Draw the three blocks side by side (skin 0, 1, 2, the same number of frames each) and mark the strip in `sprites` with `"skins": 3`:

  ```json
  { "pit_egg": { "strip": "strips/spr_h_pit_egg.png", "frames": 27, "skins": 3, "xorig": 0, "yorig": 86 } }
  ```

  A 9-frame egg becomes 27 frames; `infant_labour_frames` and the other keys count the frames of one block. A mother with a skin tone (a normal class, not in a `fixed` cell) gets the block of hers; a special class (one skin) gets the first block. Without the mark the whole strip is one newborn, as before. GNX 1.5.1 ignores the mark and plays all 27 frames.
- **Mistakes with `"skins"`**, each reported once per definition while the mods load (a clash once per shared PNG):
  - A value other than exactly 3 or 1 is a mod error (3.8 is not 3); the strip is one block.
  - A frame count that cannot be split into 3 equal blocks (28, for example) is a mod error. The strip stays 3 blocks, each of the count divided by 3 and rounded down (9 each), and the frames left over (1) are not shown. As one block it would play all three tones one after the other.
  - Fewer than 3 frames cannot be 3 blocks: a mod error, one block.
  - One PNG with the same frames and origin is loaded once and shared, so its blocks belong to the shared sprite. Two definitions of it, one with `"skins": 3` and one without, are a mod error: the first one loaded is kept, as for `"loop"`. Give both the same `"skins"`, or use separate PNGs.
- The child's species is the class's `preg_mon_type_override`, otherwise tentacle ([14.1](#141-pregnancy-preg_c_override-and-preg_mon_type_override)); its troop type comes from `birth_class` ([14.2](#142-birth_class-which-troop-the-child-joins)). The child is given exactly once, even when the newborn picture is gone before its last frame.

> **When** a declared `infant_spr` names a strip GNX cannot find, the whole mod is not loaded (new in 1.5.1, [Underground cells](#underground-cells-milk-and-newborn-per-class)). That part also shows how a `class_map` cell gives each class its own `infant_spr`.

### 24.7 Effects, transfer and the frog shrine

- **Squirt and splash.** `sq_x`, `sq_y`, `sp_x`, `sp_y` are measured on the strip: x from its left edge, y from the floor line (pixel row − `yorig`, so positive is down, in the pit); `sq_y` and `sp_y` are lists. Once set, the cell plays as the tentacle cells do: slap sound and squirt on frame 2 of the loop, drips, the squirt and ejaculation sound at the start of the ejaculation, and the splash (`sp_spr`) growing during idle after it.
- **Where drops land.** The drops and drips fall to the pit floor: `physical.fx_floor`, by default `underground` − 4 px below the floor line ([9.8](#98-fluid-effects-sp_spr-sq_-sp_)), and they are drawn over the floor band.
- **TRANSFER.** The hobgoblins of a TRANSFER cell take no captive out of an underground cell and bring none in. The player can still move captives in and out by hand. `"transfer": true` in `physical` allows it ([9.9](#99-optional-keys)).
- **Frog shrine.** It works for underground cells: a captive with no pregnancies left, and not pregnant, is swapped for a unit of the same class from the prison that still has pregnancies. In a cell that milks, the swap waits until her milk is used up. A player can turn the swap off for a floor (FROG in the FLOOR menu of its entrance) or for a cell (frog row of its window); such a cell shows a crossed out frog next to the captive's head.
- **Payout.** `spawn_info` is paid after each ejaculation, as in other cells ([8.6](#86-spawn_info-gold-and-mood)).

### 24.8 Standard and XL pits (ug_size)

```json
{
  "name": "NARROW PIT",
  "category": "ug_breed",
  "ug_size": "standard",
  "physical": {
    "layers": [[0, "gnx:pit_floor", false, -1], [8, -1, false, -1, false], [6, -1, false, -1, false], [10, -1, -2, -1, false, -1], [20, "gnx:pit_tent", false, -1]]
  },
  "sprites": {
    "wall": { "strip": "strips/pit_wall.png", "frames": 1, "xorig": 0, "yorig": 108 }
  }
}
```

This is part of an underground cell entry such as the WITCH PIT of [§24](#24-underground-cells), with its own captive tables and sprites.

| Key | What it means | Type | Default |
|---|---|---|---|
| `ug_size` | Top-level key: the size of the cell. `"big"` (77 px), `"standard"` (45 px) or `"xl"` (150 px). CUSTOM builds the cell on a new slot of that size, at that slot's price; an XL pit needs room for an XL slot on the floor, like an XL cell. | text | `"big"` |

- **Bring your own art.** GNX's walls, cell floor and empty-cell tentacle are 77 px wide, so a standard or XL pit gets none of them. Give it `sprites.wall` (and `wall_2` for the swap button) and `physical.layers` with its cell floor (layer type 0) and its tentacle (layer type 20), all as wide as the cell. The floor band stays GNX's: it is repeated across the floor.
- Everything else works as in a big pit: the scene, milking, birth, `frames`, the squirt and splash spots, and the floor that moves down. Without `human_spr.base_body` a standard or XL pit uses `"standard"`.

> **When** a standard or XL pit has no `sprites.wall` or no `physical.layers`, the mod error dialog says `Mod 'my_mod': underground cell 'NARROW PIT' is standard size, and GNX's pit art fits big cells only: give it sprites.wall and physical.layers (its cell floor and tentacle); without it that part is not drawn`. The cell still loads.

---

## 25. Items and raid loot (items.json)

**In short:** a mod can add its own inventory items, and put them, or blueprints of its cells, into the loot of raid stages.

Declare the file in `manifest.json` with `"items": "items.json"`. A file may hold only `loot`, for example to drop blueprints of your cells or another mod's items. It can also be a plain list of items, `[ { "name": ..., "sprite": ... } ]`, but a list has no place for `sprites` or `loot`: use the object form below.

```json
{
  "sprites": {
    "shard": { "strip": "strips/shard.png", "frames": 1 }
  },
  "items": [
    { "name": "MOON SHARD", "sprite": "gnx:shard" }
  ],
  "loot": [
    { "stage": 0, "level": 1, "item": "MOON SHARD", "num": 2 },
    { "stage": 1, "level": 0, "blueprint": "ALTAR", "piece": 0 },
    { "stage": 2, "level": 2, "blueprint": "ALTAR", "complete": true }
  ]
}
```

### 25.1 Items

| Key | What it means | Type | Default |
|---|---|---|---|
| `name` | The item's name: shown when the player points at it, and how quests, tools and loot refer to it (`"MOON SHARD"` in your own mod, `"my_mod.MOON SHARD"` from another). | text | required |
| `sprite` | Its picture, 20 x 20 like the game's items: a `gnx:` key of the file's `sprites` ([5.1](#51-the-sprites-dict)). Only frame 0 is drawn. Without `xorig` / `yorig` it is centred in its slot like the game's items (since 1.6; GNX 1.5.x drew it from its top-left corner, so there set `"xorig": "center", "yorig": "middle"`). | text | required |
| `tower_lure` | While the inventory holds it, each Tower fight surely has this captive, and its other enemies may be her too ([25.3](#253-tower-lures-and-the-raid-shop)). New in 1.6. | object | none |
| `shop` | Sells it in the raid shop: a number of charges for a price ([25.3](#253-tower-lures-and-the-raid-shop)). New in 1.6. | object | not sold |

- An item stacks: the inventory shows one slot with the count, like the game's own items. It is saved with the game and travels between maps with the rest of the inventory ([21](#21-multi-map-travel)).
- An item does nothing by itself, except a Tower lure ([25.3](#253-tower-lures-and-the-raid-shop)) and as a build cost (`item_price`, [8.8](#88-item_price-items-a-build-costs)). Quests give it, count it and take it ([QUESTS_SCHEMA.md](QUESTS_SCHEMA.md): reward `item`, condition `has_item`, side effects `give_item` and `take_item`); tools give it (`give_item` with `item`, [17.6](#176-action-reference)).
- Its name follows the player's language when your mod translates it ([4.6](#46-translations-lang)).
- Items are new in GNX 1.5.1: set `"min_gnx_version": "1.5.1"`, so an older GNX tells the player to update instead of loading the mod without its items ([4.2](#42-the-version-check)).

> **When** a save holds items of a mod that is no longer loaded, they stay in the inventory as empty slots and come back with the mod.

### 25.2 Raid loot

Each entry of `loot` adds **one find** to a raid stage, like the game's own finds: the stage's reward list shows it, a won raid can bring it home, and once found it is gone. Each entry is added once per save (and per map, when the player has several), the first time the game runs with your mod, so an old save gets it too.

| Key | What it means | Type |
|---|---|---|
| `stage` | The raid stage, from 0 ([13.1](#131-stages-and-encounter-levels)), or its name, a mod stage included ([27.3](#273-naming-stages)). | number or text |
| `level` | The stage's level, from 0. | number |
| `item` + `num` | One of your items (or another mod's, `"mod.NAME"`), `num` of them: default 1, at least 1. | text, number |
| `blueprint` | A cell (`"ALTAR"`, `"other_mod.CELL"`): one blueprint **piece** of it. | text |
| `piece` | Which piece: 0, 1 or 2, default 0. Three different pieces combine into the cell, as for the game's cells. | number |
| `complete` | `true`: the whole blueprint instead of a piece, which unlocks the cell when it is picked up; `piece` is then not read. | true/false |
| `repeat` | `true`: a find that is never used up. A won raid can bring it home every time; it stays in the stage's reward list and the chest count on the raid window leaves it out, so a stage can show 0 finds left and still drop it. New in the next release. | true/false |
| `chance` | How often in 100 raids the entry can drop at all, 1 to 100, default 100. Most useful with `repeat`: `"chance": 25` makes a common find rarer. | number |

- A stage or level the map does not have is skipped (it is added if it appears later, for example on a mod map).
- Changing an entry of an existing save does not add it again; add a new entry instead. That holds for `repeat` too: turning an existing entry into a repeat one does not change saves that already have it.

> **When** an entry names an item or a cell that no loaded mod has, or has neither `item` nor `blueprint`, it is skipped and the log says so (`[GNX] ERROR: Mod 'my_mod': loot[1]: blueprint 'ALTER' is not a cell of any loaded mod; skipped`). The log lists each find it adds: `[GNX] loot my_mod|0|item MOON SHARD added to stage 0 level 1`.

---

### 25.3 Tower lures and the raid shop

New in 1.6. An item with `tower_lure` makes the Tower bring one captive while the player holds it: surely, in every fight, and often more than once. With `shop` the raid shop sells it, a set number of charges for a set price. Each item can have either key, or both: one item per captive.

```json
{
  "sprites": {
    "lure_lilith": { "strip": "strips/lure_lilith.png", "frames": 1 }
  },
  "items": [
    {
      "name": "LILITH LURE",
      "sprite": "gnx:lure_lilith",
      "tower_lure": { "class": 8, "guaranteed": 1, "chance": 25 },
      "shop": {
        "condition": { "type": "stage_discovered", "stage": "vanilla.TOWER" },
        "charges": 5,
        "price": 100
      }
    }
  ]
}
```

**What this example does:** once the player has found the Tower, the raid shop may offer LILITH LURE: 5 charges for 100 gold. While the player holds it, one enemy of each Tower fight is surely Lilith and each other enemy has a 25 % chance to be her too, and each Tower raid it worked in spends one charge.

| Key | What it means | Type |
|---|---|---|
| `tower_lure.class` | The captive: a class number (`8` Lilith, `10` Nyx), `"folder.Name"`, or a class of your own mod by its name. | number or text |
| `tower_lure.guaranteed` | How many enemies of each Tower fight are surely that captive, whole, 0–5. Default 1. New in 1.6. | number |
| `tower_lure.chance` | The chance in 100 for each other enemy of a Tower fight to be that captive too, 0–100. Default 0. `chance` and `guaranteed` may not both be 0. | number |
| `shop.condition` | A quest condition ([QUESTS_SCHEMA.md](QUESTS_SCHEMA.md)), checked in your mod at each restock; without it the item is always on offer. | object |
| `shop.charges` | How many charges (items) one purchase gives: whole, 1 or more. | number |
| `shop.price` | Its price in gold, 0 or more. | number |

**The charges are the item count.** A purchase puts `charges` items in the inventory, on the item's one stack, so its count is the raids left. Buying it again before they are used up adds to the same stack.

**In the Tower:**

- A fight has 5 enemies. First each lure held takes its `guaranteed` places, at random: those enemies are the lured captive, at level 6, like the Tower's other special captives. When the lures held want more places than 5, the first lures by item name get them.
- For each other enemy, every lure held rolls its `chance`; the first hit makes that enemy the lured captive. When no lure hits, the enemy is rolled as before: 5 % for a random special captive, else the Tower's pool.
- A lure only brings a captive who may already appear in the Tower: a boss the player has beaten, or a class whose `tower_boss_condition` holds ([15.3](#153-tower_boss_condition)). Otherwise it does nothing and is not spent.
- The Tower rolls its enemies at the start of each day and after each Tower raid won, and keeps them until then. A lure bought or given while the enemies are already rolled works on them at once: it takes its `guaranteed` places among the enemies that are no lured captive (when she is there already, she counts). Its `chance` works from the next roll. While a raid on the Tower is out, the lure waits for the next roll (that fight may be over).
- **One charge works on one level at a time.** The Tower has two levels, each with its own enemies. While the enemies of one level hold a charge of a lure (it brought captives there and the raid on them has not come back yet), that charge does not work on the other level: with 1 charge the lure works on one level, with 2 on both. When a level is rolled again without a raid, the charge it held is free again. A lure bought while enemies are rolled goes to level 0 first.
- A captive a lure brought keeps her place: another lure bought later does not take it, also when her own lure has run out. Enemies rolled by an older version have no such mark: there a lured captive is kept only while her lure is held, until the Tower rolls those enemies again.
- A lure is spent by the raid on the enemies it brought: one charge, once for those enemies, won or lost; raids elsewhere spend nothing. A raid again on the same enemies (after a lost raid) spends nothing more, and the captives it brought stay, also when the lure has run out. A lure that brought no captive (no free place left for it, or a `chance` that never hit) is not spent. The log says `[GNX] tower lure 'my_mod.LILITH LURE' spent, 4 left`. When that charge is gone by then (a quest took it with `take_item`, or a save from before this fix gave one charge to both levels), nothing is spent and the captives stay: `[GNX-WARN] tower lure '...': no item left to spend for Tower level <n> ...`.

**In the raid shop:**

- At each restock the shop picks its 3 offers from the blueprints still for sale, the lowest stage's first. Every item whose `condition` holds joins those blueprints, once.
- A bought offer leaves the shop until the next restock, but the item stays for sale. A blueprint is gone for good once bought; a shop item is not.
- The offer shows its `charges` as the count and its `price` on the button.

> **When** `tower_lure` has no `class`, a `chance` that is no number from 0 to 100, a `guaranteed` that is no whole number from 0 to 5, or `guaranteed` 0 without a `chance` above 0 (left out, `chance` is 0), or `shop` has no whole `charges` of 1 or more or no `price` of 0 or more, the mod gets an error and the key is ignored. A `class` that no loaded mod has gives one error the first time the Tower rolls, and lures nothing.

- `chance` is compared with a whole roll from 1 to 100: `2.5` works as 2, and a chance below 1 never hits. With `guaranteed` 0 such a lure lures nothing, and the log says `[GNX-WARN] item '...': tower_lure "chance" 0.5 with "guaranteed" 0 never hits`.
- GNX also reads these numbers written as text (`"25"`, `"5.0"`), as it does elsewhere; the schema ([26](#26-checking-your-mod-schemas-and-check_modpy)) accepts only numbers, so `check_mod.py` reports them. Write numbers.
- The shop shows the item's name as written when the player points at it: unlike the inventory, it does not take your mod's translation.
- Set `"min_gnx_version": "1.6"`: older GNX ignore both keys, so the item would do nothing and never be sold.
- The log says `[GNX] tower lure 'my_mod.LILITH LURE' put 1 captive(s) into Tower level 1` when a lure changes enemies already rolled.

---

## 26. Checking your mod: schemas and check_mod.py

**In short:** `tools/check_mod.py` and the schemas in `tools/schemas/` find misspelled keys and wrong types in your mod files, in a terminal or in your editor.

GNX skips keys it does not know without a word, so a typo (`"categroy"`, `"scr_ide"`) simply does nothing and the setting falls back to its default. The files in `tools/schemas/` describe every key GNX reads, file by file, so an editor or a script can tell you right away. New in 1.5.1.

### 26.1 check_mod.py

```
python tools/check_mod.py my_mod
```

`check_mod.py` and `build_mod.py` are in the `tools/` folder of the GNX repository, https://github.com/MovaFlow/GNX. They need Python 3.9 or newer; `build_mod.py` also needs Pillow (`pip install Pillow`).

Give several mod folders to check them at once: `python tools/check_mod.py my_mod other_mod`. `--quiet` prints only the summary line, `check_mod: <n> problem(s), <m> blocking`.

For each mod it reads `manifest.json`, then every data file the manifest names and `lang/*.json`, and prints one line per problem, for example:

```
my_mod/cells.json: [0].physical: unknown key 'scr_ide': GNX ignores it (known here: allow_preg, max_mon_num, ...)
```

- An **unknown key** is usually a typo: the line lists the keys that are valid at that spot.
- A few places decide what your mod or an entry *is*: the top level of `manifest.json`, and the top level of a class or cell entry (`map`, `override`, `h_type`, `category`...). An unknown key there is blocking: its line starts with `BLOCKING`.
- Exit code 0 = clean, 1 = warnings only, 2 = blocking problems.
- `build_mod.py` runs the same check before deploying: warnings are printed, and blocking problems stop the deploy unless you add `--deploy-anyway`.
- It needs the `jsonschema` Python package (`pip install jsonschema`). Without it the check is skipped with a note and exit code 0, so `build_mod.py` then deploys without checking.
- Keys starting with `_` (`"_comment"`, `"_about"`) are notes and are always accepted.

### 26.2 In your editor

Editors that read JSON Schema (VS Code, and others) then underline unknown keys and wrong types as you type, and show what a key means when you hover it.

**VS Code settings** (your workspace's `.vscode/settings.json`, or the user settings), for every file:

```json
{
  "json.schemas": [
    { "fileMatch": ["**/GNX_mods/*/manifest.json"], "url": "https://raw.githubusercontent.com/MovaFlow/GNX/main/tools/schemas/manifest.schema.json" },
    { "fileMatch": ["**/GNX_mods/*/classes.json"], "url": "https://raw.githubusercontent.com/MovaFlow/GNX/main/tools/schemas/classes.schema.json" },
    { "fileMatch": ["**/GNX_mods/*/cells.json"], "url": "https://raw.githubusercontent.com/MovaFlow/GNX/main/tools/schemas/cells.schema.json" },
    { "fileMatch": ["**/GNX_mods/*/quests.json"], "url": "https://raw.githubusercontent.com/MovaFlow/GNX/main/tools/schemas/quests.schema.json" },
    { "fileMatch": ["**/GNX_mods/*/tools.json"], "url": "https://raw.githubusercontent.com/MovaFlow/GNX/main/tools/schemas/tools.schema.json" },
    { "fileMatch": ["**/GNX_mods/*/sounds.json"], "url": "https://raw.githubusercontent.com/MovaFlow/GNX/main/tools/schemas/sounds.schema.json" },
    { "fileMatch": ["**/GNX_mods/*/props.json"], "url": "https://raw.githubusercontent.com/MovaFlow/GNX/main/tools/schemas/props.schema.json" },
    { "fileMatch": ["**/GNX_mods/*/items.json"], "url": "https://raw.githubusercontent.com/MovaFlow/GNX/main/tools/schemas/items.schema.json" },
    { "fileMatch": ["**/GNX_mods/*/raids.json"], "url": "https://raw.githubusercontent.com/MovaFlow/GNX/main/tools/schemas/raids.schema.json" },
    { "fileMatch": ["**/GNX_mods/*/lang/*.json"], "url": "https://raw.githubusercontent.com/MovaFlow/GNX/main/tools/schemas/lang.schema.json" }
  ]
}
```

Change the `fileMatch` patterns if your mod folders live elsewhere, or point `url` at your local copy (`"./tools/schemas/cells.schema.json"`) to work offline.

**Or a `"$schema"` key** at the top of a file that is an object:

```json
{
  "$schema": "https://raw.githubusercontent.com/MovaFlow/GNX/main/tools/schemas/quests.schema.json",
  "events": { }
}
```

GNX ignores that key. It does not work in a file that is a list (`classes.json` always is; `cells.json`, `props.json` and `items.json` when written as a plain list): use the VS Code settings for those.

> **When** the check reports something your mod relies on, the schema may lag behind GNX: GNX's behaviour is what counts. Report it so the schema can be fixed.

---

## 27. Raid stages (raids.json)

**In short:** a mod adds its own raid locations to the raid map: where each sits, how the player finds it, how many levels it has, and what every level holds (enemies, boss, strength, finds, reward). A map mod can also hide, move or change the five vanilla stages on its own map ([27.5](#275-changing-the-vanilla-stages-on-your-map)). Declare the file in `manifest.json` with `"raids": "raids.json"`.

```json
{
  "stages": [
    {
      "id": "CRYPT",
      "label": "Crypt",
      "pos": [215, 85],
      "icon": "crypt_icon.png",
      "unlock": { "type": "stage_cleared", "stage": "vanilla.FOREST", "min_level": 1 },
      "on_discover": "crypt_found",
      "raid_time": 3600,
      "path": [[196, 72], [205, 88]],
      "curve": true,
      "levels": [
        {
          "units": { "count": [2, 3], "pool": [
            { "class": "GHOUL", "weight": 50, "min_lvl": 1, "max_lvl": 2 },
            { "class": 0, "weight": 20, "min_lvl": 1, "max_lvl": 1 }
          ] },
          "enemy_ap": { "hp": [10, 14], "ap": [9, 12] },
          "drops": { "gold": [15, 25], "food": [20, 28] },
          "reward": { "gold": 40, "food": 20 },
          "xp": 6
        },
        {
          "units": { "count": [3, 4], "pool": [ { "class": "GHOUL", "weight": 1, "min_lvl": 2, "max_lvl": 3 } ] },
          "enemy_ap": { "hp": [40, 45], "ap": [35, 39] },
          "boss": { "class": "LICH", "lvl": 5, "chance": 35 },
          "drops": { "gold": [40, 60] },
          "reward": { "gold": 120, "food": 40 },
          "loot": [ { "item": "BONE KEY" } ]
        }
      ]
    }
  ]
}
```

**What this example does:**

- The Crypt sits at (215, 85) on the raid map with its own button picture. It appears once the Forest's lvl 2 is open (`"min_level": 1` counts levels from 0); the player then sees `New raid location: Crypt` and the mod's quest event `crypt_found` fires.
- A trip there takes 3600 frames each way at normal speed (vanilla's own values run from 2760 for the Village to 5100 for the Castle), and the cart curves through two points on its way.
- Level 1 (shown lvl 1) holds two or three units: the mod's GHOUL or Peasants (class 0). After six wins at it, level 2 opens.
- Level 2 adds a LICH boss in 35 % of the encounters, until one is captured, and holds a one-time find: the mod's BONE KEY item ([25](#25-items-and-raid-loot-itemsjson)).

New in 1.5.1. Set `"min_gnx_version": "1.5.1"` in the manifest, so an older GNX asks the player to update instead of loading the mod without its stages ([4.2](#42-the-version-check)).

### 27.1 Stages

| Key | What it means | Type | Default |
|---|---|---|---|
| `id` | The stage's name in your mod. Other mods, quests and saves refer to it as `"<mod folder>.<id>"` (`"my_mod.CRYPT"`), your own files as just `"CRYPT"`. | text | required |
| `label` | The name the player sees: next to the button while it is pointed at or selected (above it, or under its level bar near the top of the map), and in the discovery popup. Translated by your `lang` files ([4.6](#46-translations-lang)). | text | the `id` |
| `pos` | `[x, y]` of the button's centre on the raid map, in the map's pixels (the map shows 133 × 91 at x 173, y 39: the top of the 133 × 113 map picture). Keep x within 186–293 and y within 52–109 so the button and the level bar under it stay on the map. | [x, y] | required |
| `icon` | The button's picture: a PNG in your `sprites/` folder, either one 27 × 27 frame or two side by side (normal, pointed at), or a number 0–4 to reuse that vanilla stage's button ([27.3](#273-naming-stages)). One frame is lightened when pointed at, unless a `<icon>_sel.png` sits next to it: that picture is drawn on top, centred on the button, while it is pointed at (an outline like the vanilla buttons; new in 1.5.2). | text or number | `0` (the Village's) |
| `map` | The maps this stage is on: one map ID or a list, as the manifest's `map` ([21.1](#211-map)). For a mod that loads on several maps, e.g. a stage only on your own map while the rest of the mod also loads in the village. New in 1.5.2: an older GNX ignores it and puts the stage on every map the mod loads on. | text or list | every map the mod loads on |
| `unlock` | A quest condition, or a list that must all hold ([QUESTS_SCHEMA.md](QUESTS_SCHEMA.md)). GNX checks it every second; the first time it holds, the stage is discovered. Without `unlock` the stage is there from the start, without a popup; `"unlock": []` means the same. An `unlock` that is no condition object or list of them (text, a number, true/false, `null`) is a mod error and the stage stays hidden, as `map_info.unlock` does (GNX 1.5.2; before, the stage was there from the start). `state_*` conditions read your mod's own state. | object or list | none |
| `on_discover` | A quest event of your mod fired once, when the stage is discovered (an intro dialog, a side effect). | text | none |
| `raid_time` | Frames from the nest to the stage at normal speed; the way back takes as long. Vanilla's own values run from 2760 (Village) to 5100 (Castle). The raid panel shows the trip time. | number, at least 60 | `3600` |
| `path`, `curve`, `cart` | The cart's route on the raid map and its picture ([27.4](#274-cart-routes)). | | straight line, vanilla cart |
| `levels` | One entry per level the player can pick ([27.2](#272-levels)): 1 to 9 (more is a mod error, and the rest are left out). | list | required |

- **Where a stage exists.** A mod without `"map"` adds its stages to the village; a map mod adds them to its own map only ([21.1](#211-map)). A stage's own `map` narrows that down, stage by stage. Each map keeps its own progress on each stage.
- **Saves.** A save stores the stages by name. Removing the mod keeps their progress in the save (the stages are gone from the map), and reinstalling it brings them back as they were. The save keeps the game's own five-stage layout and stores mod stages apart, by name.
- **Discovery** works like the vanilla stages: the first level opens, its encounter is rolled, and the button appears on the raid map. The tool action `unlock_stage_next` also discovers it ([27.3](#273-naming-stages)).

> **When** the button does not fit on the map, a path point is outside the map, or the button lies within 12 px of another stage's button, the mod still loads and the error dialog says which stage and why (`Mod 'my_mod': stage 'CRYPT': its button at [ 180,72 ] does not fit on the raid map with its level bar: keep pos within x 186-293, y 52-109`). A stage without `id`, `pos` or `levels` is skipped. The log lists each stage it registers: `[GNX-STAGE] my_mod.CRYPT registered: 2 level(s) at (215,85)`.

### 27.2 Levels

Every key is optional. A level builds its encounter the way the vanilla stages do: a number of units from an enemy pool, a base enemy strength, sometimes a boss, and finds the raid can bring home.

| Key | What it means | Type | Default |
|---|---|---|---|
| `units.count` | How many units the encounter holds: a number or `[min, max]`. At most 5 with the boss. | number or [min, max] | `[1, 2]` |
| `units.pool` | The classes the units are drawn from, with the keys of a `raid_spawns` entry minus `stage` and `level`: `class` (required), `weight`, `min_lvl`, `max_lvl`, `condition`, `max_per_encounter`, `ap_override` ([13.2](#132-raid_spawns-fields)). Other mods add to it with `raid_spawns` ([27.3](#273-naming-stages)). A level whose pool stays empty (no `units` at all) has no enemy units, only its boss if it rolls one, and nobody to capture: the fight is against the level's `enemy_ap` alone, a sure win without `enemy_ap` (before 1.5.3 it got 1-2 peasants). | list | empty |
| `enemy_ap.hp`, `enemy_ap.ap` | The encounter's base strength, a number or `[min, max]` rolled each time. Like vanilla, the unit count is added, then each unit's own HP and AP: its class's values (built in for vanilla classes, `fap_mul`/`bap_mul` × level for mod classes), or `ap_override`. | number or [min, max] | `0` |
| `boss` | A unit added on top of the count: `class` (required), `lvl` (default 5), `chance` in % (default 100), `condition`, `until_captured` (default true: it stops coming once this boss was captured, on any map). | object | none |
| `drops.gold`, `drops.food` | Gold and food the raid may bring back, a number or `[min, max]`. Like vanilla finds, the encounter picks up to 3 + level items (5 at most) among the drops and the stage's loot, each with a 75 % chance. | number or [min, max] | none |
| `reward` | `{ "gold": n, "food": n }` paid for every win. | object | nothing |
| `loot` | One-time finds of this level: the keys of an `items.json` loot entry minus `stage` and `level` ([25.2](#252-raid-loot)). | list | none |
| `no_capture` | `true`: a win captures nobody (loot and progress only). A vanilla boss (classes 8–12) is still captured, since that records its defeat, and so is the level's own `boss` (GNX 1.5.2). | true/false | false |
| `xp` | Wins at this level, while it is the highest one open, before the next level opens. | number | `0` or left out: vanilla's (level × 0.4 + 1) × 9, so 9, 12, 16, … |

- The game shows the levels as lvl 1, 2, 3, …; the files count them from 0 (`"level": 0` is lvl 1). The level bar under the button shows one slot per open level: up to three fit the vanilla bar, a stage with more levels gets a longer bar, centred under its button.
- A win raises the stage's XP like on the vanilla Village to Castle (never like the Tower).
- **The boss and `no_capture`** (GNX 1.5.2): on a `no_capture` level the boss unit the level rolled can be captured; everyone else cannot. An enemy of the pool with the boss's class is not the boss, and neither is anyone when the boss did not come. GNX 1.5.1 let only the vanilla bosses through, so with `until_captured` such a boss came back to every raid for good.
- **How `until_captured` counts:** only the capture of that boss counts, by stage, level and class, for a boss of any class, vanilla classes included. The record is saved and shared by every map. Capturing an ordinary enemy of the same class, or that class on another stage or level, does not count. The boss counts once she is in the cage after the raid, not when Selene's grace frees her right after the capture. When she breaks out on the way home (`cage_escape`, [15.1](#151-cage_escape-fields)), the record is taken back, so she comes again. Before 1.5.2: GNX 1.5.1 went by class, and only for classes 14 and up; a save made there has no record, so a boss captured there comes once more.

> **When** a pool entry or a boss names a class no loaded mod has, it is left out and the error dialog says so. A level whose pool is empty and that no other mod fills holds Peasants at level 0 (and the log says `[GNX] pool_pick: no pool stage=… lvl=…`).

### 27.3 Naming stages

Everywhere GNX expects a raid stage, you can write it as:

| Form | Example | Means |
|---|---|---|
| a number 0–4 | `2` | a vanilla stage ([13.1](#131-stages-and-encounter-levels)) |
| `vanilla.<NAME>` | `"vanilla.FOREST"` | VILLAGE (0), MOUNTAIN (1), FOREST (2), CASTLE (3), TOWER (4) |
| `<folder>.<id>` | `"my_mod.CRYPT"` | a mod stage |
| `<id>` | `"CRYPT"` | a stage of your own mod |

This works in `raid_spawns` (`"stage": "my_mod.CRYPT"`, any of its levels, level 0 included), `items.json` loot, `trade_stage` (the class is sold once that stage is discovered; a mod stage adds no trader slot of its own, [13.5](#135-trade_stage)), the quest conditions `stage_discovered` and `stage_cleared`, the tool guard `stage_undiscovered` and the tool action `unlock_stage_next` (on a mod stage: discovers it, or opens its next level).

> **When** the stage named is not on the map the player is on (a stage of another map, or of a mod that is off), conditions read false and the entries wait: a `raid_spawns` or loot entry joins the stage when it loads.

### 27.4 Cart routes

Mod stages have no cart animation of their own: GNX draws the cart, which goes from the nest to the stage and back on the raid clock.

| Key | What it means | Type | Default |
|---|---|---|---|
| `path` | Points `[x, y]` the cart passes between the nest and the stage (both are added for you). The cart keeps the same speed along the whole route, and comes back the same way. | list of [x, y] | straight line |
| `curve` | `true`: a smooth curve through the points instead of straight legs. | true/false | false |
| `cart` | A PNG in your `sprites/` folder drawn as the cart (the vanilla one is 28 × 24, standing on a point 12 px from its left and 19 px from its top). | text | the vanilla cart |

The cart leaves from the vanilla nest at (200, 59). On a map mod with its own `map_sprite`, set `map_info.nest` to where your map shows the nest ([21.2](#212-map_info)). The cart stops 2 px left of and 5 px below the stage button, where the vanilla carts stop.

**Coordinates** (GNX 1.5.2): a stage `pos`, a `path` point, `map_info.nest` and `map_info.vanilla_stages.<STAGE>.pos` must be `[x, y]` with two numbers; numbers written as text (`["150", "80"]`) still work. Anything else is a mod error: a `raids.json` stage is skipped (its `pos` is required), a vanilla stage keeps its place, a `path` point is left out, and carts leave from the vanilla nest. Before, a list with fewer than two numbers in `vanilla_stages` stopped the game, and text such as `["abc", 80]` was read as 0. A `map_info.nest` off the raid map panel (outside x 173–306, y 39–130) is reported, but kept, as a cart may start at the edge on purpose.

**Placing a route.** Turn on GNX DEBUG > RAID ROUTES ([17.3](#173-built-in-menus-spawn-and-gnx-debug)) and open the raid map: every mod stage's route is drawn in yellow, its path points in red and its button area in cyan.

### 27.5 Changing the vanilla stages on your map

A map mod (the owner of its map, [21](#21-multi-map-travel)) can change the five vanilla stages on its own map with `map_info.vanilla_stages`. Other maps, the village included, keep them as they are.

```json
"map_info": {
  "label": "Outpost",
  "nest": [190, 100],
  "vanilla_stages": {
    "MOUNTAIN": { "hidden": true },
    "FOREST": { "pos": [230, 60], "path": [[215, 80]], "replace_pool": true, "reward": { "gold": 80, "food": 30 } }
  }
}
```

| Key | What it means | Type |
|---|---|---|
| `hidden` | No button and no map icon on this map, and Nyx never joins its encounters. The stage keeps its progress (vanilla quests read it), and still counts for the trader's slots. | true/false |
| `pos`, `path`, `curve` | The stage moves; its raids then use the GNX cart on this route instead of the vanilla cart animation ([27.4](#274-cart-routes)). | as in 27.1 / 27.4 |
| `icon` | Its button on this map: a PNG in your `sprites/` folder (one 27 × 27 frame, or two side by side: normal, pointed at) or a number 0–4 to use that vanilla stage's button, as a mod stage's `icon` ([27.1](#271-stages)). Shown on the raid map and while the cart is out. | text or number |
| `replace_pool` | Its vanilla enemies leave its encounter pools on this map; enemies that mods add with `raid_spawns` stay, so give it some (an empty pool falls back to level-0 Peasants). What the game sets itself stays: the Village's first level, the stage's own boss (Hathor in the Village, Selene in the Forest, Morrigan in the Castle) and the Tower's first encounter (Lilith). The Tower's other units come from its pools, so they change too. | true/false |
| `reward` | Replaces the win reward: `{ "gold", "food" }` for every level, or a list with one per level (the last one repeats). | object or list |

Keys are the vanilla names: VILLAGE, MOUNTAIN, FOREST, CASTLE, TOWER.

> **When** a key is not one of those names, it is a mod error and that entry is left out. A `path` without `pos` is a mod error too: the path is ignored and the stage keeps its vanilla cart.

### 27.6 The shop and the trader on your map

New in 1.5.6. A map mod can change the raid shop and the trader on its own map with `map_info.shop` and `map_info.trader`. Other maps, the village included, keep them as they are.

```json
"map_info": {
  "label": "Outpost",
  "shop": { "hidden": true },
  "trader": {
    "pos": [260, 90],
    "icon": "trader_icon.png",
    "visible_if": { "type": "state_gte", "key": "met_merchant", "value": 1 },
    "classes": ["my_mod.Witch", 3],
    "replace_pool": true
  }
}
```

On the Outpost there is no shop; the trader stands at (260, 90) with its own picture, only once a quest has set the state key `met_merchant` to 1, and it offers only Witches and Rangers.

| Key | What it means | Type |
|---|---|---|
| `hidden` | No button and no picture on this map. | true/false |
| `visible_if` | A condition in quest format ([QUESTS_SCHEMA.md](QUESTS_SCHEMA.md)); the button shows only while it holds. It is checked each time the raid map opens, so a quest can make the shop or trader appear or leave during play. `state_*` conditions read this mod's own state. | object |
| `pos` | Where the button stands: `[x, y]`, the same point as the vanilla place (shop 233, 50; trader 223, 76). | list |
| `icon` | Its button: a PNG in your `sprites/` folder, one frame or two side by side (normal, pointed at), or with an outline picture `<icon>_sel.png` next to it, as a stage icon ([27.1](#271-stages)). | text |
| `classes` (trader) | Classes the trader also offers on this map: class numbers or `"mod.Name"` (folder, then the class's name). A name that is not loaded is left out and logged. | list |
| `replace_pool` (trader) | `true`: only `classes` are offered on this map, not the classes of the discovered stages or `trade_stage`. Prices stay 100, 200 and 300 gold, and Bastet keeps her chance. | true/false |

A map without a shop can still give the shop's upgrades with `map_start` ([21.3](#213-map_start)). The shop's stock and the trader's offer are already kept per map.

> **When** `shop` or `trader` is not an object, `pos` is not two numbers, `visible_if` is not an object or `icon` is a number or a missing file, it is a mod error and that part is left out.

---

## 28. Custom monster types (monsters.json)

**In short:** a mod adds a monster type, such as a wolf, with a `monsters.json` file and the manifest key `monsters`. The type walks, fights, breeds and eats like the game monster it is `like`, and it has its own name, numbers and art. New in GNX 1.5.3: set `"min_gnx_version": "1.5.3"` in a mod that uses it ([4.2](#42-the-version-check)). The reference mod's `monsters.json` shows every key without sprites.

### 28.1 Minimal example

```json
{
  "wolf": { "like": "goblin" }
}
```

With `"monsters": "monsters.json"` in the manifest ([4.4](#44-data-file-keys)) this is a working type: it appears in the SPAWN menu and the raid window, a cell can call it, and it walks as a goblin in a blue tint, so it can be told apart. Everything else is optional and comes from the `like`.

A fuller entry:

```json
{
  "wolf": {
    "like": "goblin",
    "name": "Wolf",
    "idle": { "strip": "strips/spr_wolf_idle.png", "frames": 5 },
    "walk": { "strip": "strips/spr_wolf_walk.png", "frames": 8 },
    "icon": { "strip": "strips/spr_mon_icon_wolf.png", "frames": 1 },
    "heads": { "strip": "strips/spr_mon_icon_head_wolf.png", "frames": 4 },
    "infant_head": { "strip": "strips/spr_infant_ui_head_wolf.png", "frames": 1 },
    "stat": [2, 3, 3, 4],
    "range": [[0, 1], [1], [0], [1]],
    "skills": [0, 5, 2, 1],
    "food": 0.5,
    "speed": [1.3, 1.5]
  }
}
```

### 28.2 Keys

The key of an entry is the type's name: `a-z`, `0-9` and `_`, starting with a letter. The keys inside an entry are listed below; an unknown key is a mod error and the entry is left out. A key that starts with `_` (such as `"_note"`) is a comment, inside an entry and at the top of the file.

| Key | What it means | Type | Default |
|---|---|---|---|
| `like` | **Required.** The game monster this type behaves like: `"goblin"`, `"hobgoblin"`, `"ogre"` or `"tentacle"`. It decides the walking code, the art a cell draws for it ([28.4](#284-art-what-is-drawn-when)), the birth art and the one-body ogre drawing. A `"tentacle"` type (new in 1.5.4) has no walking body, as the game's tentacles: see [28.10](#2810-tentacle-types). GNX 1.5.3 refused `"tentacle"`. | text | none |
| `name` | The name shown in the tool menu. | text | the key with a capital first letter |
| `food` | Food eaten per unit and day. | number, 0 or more | the like's (goblin 0.5, hobgoblin 0.7, ogre 1, tentacle 0.5) |
| `stat` | Raid AP of the four troop types. | 4 numbers | the like's |
| `speed` | Walking speed `[min, max]`; each monster rolls one value. A TRANSFER carrier and a PATROL walker keep the speed of their job (1 and 0.5). | 2 numbers, `0 < min <= max` | the like's |
| `range` | The raid rows each troop type may stand in: one list per troop type, of `0` (front) and `1` (back). | 4 lists | the like's |
| `skills` | The raid skill of each troop type, as a skill ID 0–15. It reuses the game's effects, icons and texts; a new effect needs code. Two rows of troops that share one ID do not stack. | 4 integers | the like's |
| `idle`, `walk`, `b_walk` | The nest sprites: standing, walking, and walking away from the viewer. | sprite | the like's, tinted |
| `icon` | The type's picture in the top bar and the raid window: one frame. | sprite | the like's frame |
| `heads` | The head of each troop type in the raid window: **4 frames**, one per troop type. | sprite | the like's heads |
| `infant_head` | The head on a newborn's card. | sprite | the like's |
| `mood` | `false`: a worker type. Its monsters never change the nest's mood: not when they carry for TRANSFER, wander without finding a cell, or work a dirty cell (the mood bubble over them still shows). New in 1.6.1. | true / false | `true` |
| `jobs` | Jobs on top of the `like`: `"carry"` (TRANSFER) and `"patrol"` (PATROL). A type already does its like's job (a hobgoblin-like type carries, an ogre-like type patrols); list the other one to have one type do both. In a TRANSFER the type then runs the hobgoblin's carry code, in a PATROL the ogre's patrol code; everywhere else it stays its `like`. A tentacle type takes no job (no walking body). An unknown job is a mod error. New in 1.6.1. | list | none |
| `patrol` | A type with the patrol job: the walk of a PATROL monster carrying its captive, laid out as the game's `spr_ogre_walk_carry`. Without it the type patrols with the ogre's art (tinted when it has no `idle` and `walk`). New in 1.6.1. | sprite | the ogre's |
| `carry`, `log` | A type with the carry job (like a hobgoblin, or `"jobs": ["carry"]`): the walk of a TRANSFER pair carrying a captive, laid out as the game's `spr_hobgoblin_carry` (8 frames: 0–3 the front carrier, 4–7 the back one), and the pole they hold, as `spr_hobgoblin_log`. Without them the type carries with the hobgoblin's art (tinted when it has no `idle` and `walk`). The type carries only for a TRANSFER whose `mon_types` names it ([28.5](#285-where-a-type-name-works)). New in 1.6.1. | sprite | the hobgoblin's |
| `tent`, `tent_ej` | A tentacle type only ([28.10](#2810-tentacle-types)): its moving tentacle in the game's tentacle cells, laid out as the game's `spr_h_tent_mon` and `spr_h_tent_ej_mon` (one row of 5 frames per tentacle cell, at least as many frames). New in 1.5.4. | sprite | the game's tentacle, tinted |
| `mood_shift_x`, `mood_shift_y` | Where the mood bubble sits over the monster, in pixels. | number | the like's (goblin 6 / -56, hobgoblin 6 / -82, ogre 6 / -92) |
| `raid_cat_spacing` | Accepted and ignored ([28.9](#289-keys-of-older-builds)). | number | none |

A bad `like`, `food`, `stat` or `speed` is a mod error and leaves the whole entry out. A bad `range`, `skills` or `mood_shift_*` is a mod error and that key is ignored. A sprite is an object of [5.2](#52-where-gnx-takes-the-image-from) (`strip`, a `frames` list, `path`, `folder` or `from_game`), or a game sprite's name as text. Text is read only as a game sprite's name: `"strips/wolf.png"` or `"gnx:spr_wolf_walk"` there loads nothing. With an atlas, an object finds its atlas entry through its file, as everywhere else ([§20](#20-atlas-packing)). One that cannot load logs `[GNX-WARN] monsters.json '<name>' <key>: sprite not loaded, <like> art used`, and the like's art stays.

### 28.3 Names, numbers and saves

- **Mods name types.** In every JSON file a type is written by its name: `"wolf"`. The numbers `0`–`3` still mean goblin, hobgoblin, tentacle and ogre. A number from `4` up for a type is a mod error, because the numbers are not fixed (below).
- **Names that are refused.** `goblin`, `hobgoblin`, `tentacle` and `ogre` cannot be declared again. `hob`, `ogr`, `p1`, `p2` and any name that ends in `_p<number>` are reserved too: the cell keys `mon_spr_hob`, `mon_spr_ogr` and `mon_spr_<name>_pN` use them. If two mods declare one name, the first mod loaded keeps it and the second gets a mod error.
- **Numbering.** GNX numbers the custom types from 4 at each start, in the load order of the mods ([3.3](#33-load-order)), and by name inside one file. Your mod never sees the numbers, and they change when the mod list changes.
- **Saves hold the name.** A save lists the custom types it knows by name, and keeps each type's counts, levels, experience and skills under that name. On loading, GNX renumbers everything to the current start, so adding or removing another mod does not mix up your monsters.
- **Old keys.** `mon_spr_<name>` keys on cells ([C.2](#c2-mon_spr-reference)) keep working for a custom type. The order is `mon_spr_<name>`, then `mon_spr`, then the like's own sprites.

### 28.4 Art: what is drawn when

A type draws as its `like` wherever it has no art of its own.

- **No `idle` and `walk`:** the monster walks with the like's sprites and speed, in a blue tint. Give both `idle` and `walk` to lose the tint; one alone is not enough. `b_walk` is optional and falls back to `walk`.
- **No `icon`, `heads` or `infant_head`:** the like's frame is used. `heads` needs 4 frames; fewer logs `[GNX-WARN] monsters.json '<name>' heads: needs 4 frames (one per class), like's heads used`.
- **In a cell:** the cell's `mon_spr` keys and `monster_art` ([10.8](#108-monster_art-monster-sprites-in-a-cell)) draw it. With none, it draws the like's art. The order, first match wins:
  1. the cell's `monster_art` block named after the type;
  2. the type's own set `mon_spr_<name>` (or `mon_spr_<name>_p<place>` for its placement) on a mod cell, or for a mod class;
  3. the like's `monster_art` block;
  4. the like's old keys (`mon_spr_hob`, `mon_spr_ogr`, then `mon_spr`), else the like's game sprites.

  So a cell with `mon_spr_wolf` and a `goblin` block draws its wolves with `mon_spr_wolf` and its goblins with the block.
- **Origin of the three UI sprites.** An `icon`, `heads` or `infant_head` written as an object, in any form of [5.2](#52-where-gnx-takes-the-image-from), takes, on each axis with no `xorig` or `yorig`, the origin of the game sheet it stands in for: `spr_mon_icon`, `spr_mon_icon_head` and `spr_infant_ui_head`. The art then lands where the game's own icon does. Without this rule a mod sprite's origin would be its top left corner ([5.3](#53-the-origin)). Write `xorig` and `yorig`, or `origin_from`, to choose your own; `origin_from` sets both axes. A `from_game` frame keeps the origin of its game sprite. A `walk`, `idle` or `b_walk` strip with no origin takes the bottom centre and the like's animation speed.
- **`shift_x` and `shift_y`.** A sprite of `monsters.json` written as an object may carry `shift_x` and `shift_y`: pixels to move it right and down (negative: left and up), on top of the origin above. Use them to fine tune art without redrawing the strip. They work on `monsters.json` sprites only.

### 28.5 Where a type name works

| Place | How |
|---|---|
| `cells.json` `mon_types` and `physical.mon_placements` | The name next to the numbers: `"mon_types": [0, "wolf"]`. A cell may name a type of a map mod ([28.6](#286-maps-and-village)). |
| Sex cells | A custom type goes only to cells that name it in `mon_types` or `mon_placements`: vanilla cells call their fixed game types. A type no sex cell names never has sex, so a worker type (TRANSFER carriers, with `"mood": false`) needs nothing more. |
| TRANSFER `mon_types` (new in 1.6.1) | A patch of the vanilla TRANSFER (`{"h_type": 17, "mon_types": ["golem", 1]}`) chooses who carries: the first listed type with two free monsters sends the pair, in the list's order. Only types with the carry job carry (hobgoblins, hobgoblin-like types, `"jobs": ["carry"]`); another type is skipped with `[GNX-WARN] TRANSFER (cell 17): monster type '<name>' has no carry job (...); skipped`. The same works for PATROL (24) with the patrol job (ogres, ogre-like types, `"jobs": ["patrol"]`): `{"h_type": 24, "mon_types": ["golem", 3]}`. Only the vanilla TRANSFER and PATROL have these jobs; a mod cell cannot run them. Without `mon_types` TRANSFER sends hobgoblins, as the game does. The carried captive and the mood change are the same for every type. |
| `cells.json` `monster_art` | A block named after the type: `"monster_art": { "wolf": { ... } }`, with the keys of a goblin block. **Cell scope only.** The cell must name the type in `mon_types` or `mon_placements`. A mod cell with neither list calls only goblins and hobgoblins, and most vanilla cells call fixed game types, so there the block is a mod error (`the game never calls this monster to this cell`, on a vanilla cell `not drawn on this cell`). The type's `like` sets the limits: a type that is `like` an ogre has the ogre's hand and pen rules ([10.9](#109-monster_art-reference)). |
| class and manifest `monster_art` | **Not accepted.** A custom type's name there is a mod error: `monster_art: unknown monster '<name>'`. Those scopes swap the game's own sprites by address ([16.7](#167-monster_art-by-class-and-for-all-monsters)), and a custom type's own art has none. A wolf that draws goblin art is re-skinned by `goblin.*`. |
| `by_mon_type` in `human_spr` ([10.4](#104-by_class-and-by_mon_type-fixed-mode-only)) and in `voice` ([18.3](#183-which-voice-a-captive-gets)) | A key named after the type, next to `goblin` and `ogre`. |
| `preg_mon_type_override` ([14.1](#141-pregnancy-preg_c_override-and-preg_mon_type_override)) | `"preg_mon_type_override": "wolf"`: her children are wolves. |
| `birth_class` and `birth_spr` ([14.2](#142-birth_class-which-troop-the-child-joins), [14.4](#144-birth_spr-birth-animations)) | A key named after the type, next to `goblin`: `"birth_class": { "wolf": 1 }` sends wolf children to troop type 1. |
| `sounds.json` `ambience.species` ([18.7](#187-ambience-monster-voices)) | A key named after the type. A type with no clips is silent. |
| `tools.json` `spawn_mon` `species`, `map_start` `troops` `type` | The name, or 0–3. |

A name that no installed mod declares is not a crash. In a `mon_types` it is left out with `[GNX-WARN] Cell '<name>': monster type '<name>' is not installed; left out`. A cell's `monster_art` block for it waits while a map mod is not loaded yet (it may declare the type, [28.6](#286-maps-and-village)), with `[GNX-WARN] Cell '<name>' monster_art.<type>: monster type '<type>' is not installed; the art waits for it`. With no map mod waiting, the name is a mod error: `monster_art: unknown monster '<type>'`. A block still waiting when every map mod has loaded (a misspelled name) gets that error then; while map mods of other maps are not loaded yet, the log says `is still not installed; it may come from a map mod of another map`. In `preg_mon_type_override`, `birth_class` and `birth_spr` the name is kept and works once a mod adds the type; the log says so.

### 28.6 Maps and village

A type belongs to the mod that declares it, and exists wherever that mod loads: the village, or the maps its `map` key lists ([21](#21-multi-map-travel)).

- **A village mod, or one with `"map": "all"`,** declares types that exist on every map it loads on.
- **A map mod** declares types that exist while that map is loaded. A cell of a mod that loads at the start may still name such a type: the log shows `monster type '<name>' is not installed; left out` at the start, and the cell takes the type when the map mod loads. A patch of that cell by the map mod keeps the cell's own sprite sets. A `monster_art` block named after the type waits the same way: the log shows `the art waits for it` at the start, not a mod error, and the block is checked and drawn once the map mod loads.
- **Travel.** The TROOPS tab of the travel selector offers a custom type only when its owner mod loads on the destination map, and carries the troops by type name. A carried type the destination does not have arrives as its `like`, with a warning in the log.

### 28.7 What the player sees

- **Tool menu:** SPAWN > MONSTERS lists every type by name, the four game types first, then the custom ones.
- **Top bar:** a custom type shows once the player owns a unit of it, while it fits next to the buttons and the food counter. The rest show in the raid and travel screens.
- **Raid window:** each type's troops are a category of their own. The categories page by 4, with arrows.
- **Travel selector:** troops page by 4, with arrows.
- **MODS page:** a mod's monsters are counted with its cells, units and maps, so a removed mod whose monsters wait in a save raises the missing-mod warning on the load page.

### 28.8 If the mod is removed

A save keeps the data of a type whose mod is off or gone, and gives it back when the mod returns. Nothing is deleted.

| What | Result |
|---|---|
| Counts, levels, experience | Stay in the save, saved again each time. Reinstalling brings them back. |
| Live monsters (walking or in a cell) | Left out when loading. Their count is unaffected, so they count as back in the nest. |
| Population, food, mood | Count only installed types, so the numbers drop while the mod is off. |
| Formation rows and saved formations | The row is dropped; the troops of a live row go back to the kept counts. |
| A raid on its way | Its rows go back, and the raid continues with what is left. An army of only that type comes home with nothing; the monsters are safe in the kept data. |
| Pregnant captive, newborn, caged unit | Becomes the type's `like`: she gives birth to a goblin, not to nothing. |
| Troops carried by travel | Not saved. |

The log says what happened: `[GNX] load: monster type '<name>' not installed: <n> monster(s) taken off the board, <n> pregnancies and infants become <like>; its counts stay in the save`.

### 28.9 Keys of older builds

Some keys come from a wolf build made before `like` existed. GNX 1.5.3 reads them like this:

- `mood_shift_x`, `mood_shift_y`: supported, for custom types only. A game monster's bubble does not move.
- `shift_x`, `shift_y` inside a sprite of `monsters.json`: supported ([28.4](#284-art-what-is-drawn-when)).
- `raid_cat_spacing`: accepted and ignored, since the raid window now pages by 4. The log says so once per mod: `[GNX-INFO] monsters.json '<name>' raid_cat_spacing: ignored since GNX 1.5.3 (raid categories page by 4)`.
- A top-level key that starts with `_`: skipped, as a comment.
- An entry without `like`: a mod error. Add `"like": "goblin"`.
- A number for a type (`"mon_types": [4]`, `"preg_mon_type_override": 4`): a mod error. Write the name.

The schema of the file is `tools/schemas/monsters.schema.json`, and `check_mod.py` ([26](#26-checking-your-mod-schemas-and-check_modpy)) reads it.

### 28.10 Tentacle types

New in 1.5.4. A type with `"like": "tentacle"` works as the game's tentacles: it has no body that walks to cells. It is a troop count, with its own numbers, raid rows, skills, icon and food, and the SPAWN menu and quest rewards can give it. Tentacle cells breed it:

```json
{ "slime": { "like": "tentacle", "name": "Slime", "stat": [3, 3, 4, 4], "tent": { "strip": "strips/spr_slime_tent.png", "frames": 35 } } }
```

```json
[ { "h_type": 31, "tentacle_type": "slime" } ]
```

The cells.json entry above is a patch of the game's T.WALL 1 ([§12](#12-patching-vanilla-cells-and-classes)); a mod tentacle cell can have `"tentacle_type"` too. In such a cell:

- a captive who gets pregnant there carries a slime, and her birth adds a slime of her class;
- its moving tentacle is drawn with the type's `tent` (and `tent_ej` during the ejaculation) sheet, else with the game's tentacle tinted blue;
- a captive pregnant with any tentacle type may enter or stay, as with the game's tentacles.

> **When** `tentacle_type` names a type whose `like` is not `"tentacle"`, it is a mod error and the key is left out. A name no installed mod declares writes `[GNX-WARN] tentacle_type '<name>' is not an installed tentacle type: the game's tentacle is used` once.
>
> **When** a cell lists a tentacle type in `mon_types` or `mon_placements`, it is a mod error (`… a tentacle type, which does not walk to cells …`) and that entry is left out.

---

## 29. Cell triggers: reacting to events

**In short:** a cell's `triggers` lets it react when something happens: a scene starts, a monster arrives or leaves, the captive reaches a phase. Each trigger checks its conditions, then runs its side effects. Older GNX ignores `triggers` and loads the cell without them.

```json
{
	"name": "MILK BAR",
	"triggers": {
		"on_mon_enter": [ { "from": "any", "side_effects": [{ "type": "pop_up", "text": "Hello", "target": "mon" }] } ],
		"on_mon_exit": [ 
			{
			  "from": "self",
			  "conditions": [
				{ "type": "and", "conditions": [
				  { "type": "event_equals", "path": "source.unit_data.class_name", "value": "Ophelia" },
				  { "type": "event_equals", "path": "source.slot_data.h_type", "value": "py_more_cells_mod.MILK BAR" }
				] },
			  ],
			  "side_effects": [
				{ "type": "pop_up", "text": "Bye!", "target": "mon" },
				{ "type": "modify", "path": "mon_data.spd", "op": "set", "value": 5, "target": "mon" }
			  ]
			} 
		],
		"on_scene_start": [ { "side_effects": [{ "type": "pop_up", "text": "Scene!", "target": "slot" }] } ],
		"on_ej": [ { "side_effects": [{ "type": "pop_up", "text": "Ej", "target": "slot" }] } ]
	},
}
```

### 29.1 How a trigger runs

`triggers` is an object. Each key names what fires it, and holds a **list** of triggers (`[ ]` even for one):

| Key | Fires on | `from` default |
|-----|----------|----------------|
| `on_<action>` ([29.2](#292-actions)) | that action in a cell | `"self"` |
| `post_raid_win`, `post_raid`, `post_raid_loss`, `cell_built`, `day_start`, `map_arrive` | the quest hook of that name (QUESTS_SCHEMA.md, Hook points) | `"any"` |
| an event id with a colon, e.g. `core:mon_exit`, or one your mod sends with `emit` ([29.5](#295-chains-random-picks-and-sound)) | that event | `"any"` |
| `every` | a timer: each entry has `"frames"` (60 or more, game time: it stops while the game is paused and runs faster at higher speed) and runs every that many frames for each built cell of this type, with or without a captive. New in 1.6.1. | `"self"` (the cell itself) |

A trigger is `{ "from", "conditions", "side_effects" }`:

| Key | What it means | Default |
|-----|---------------|---------|
| `from` | Whose events count. `"self"`: only this cell's own. `"other"`: any cell but this one. `"any"`: every cell's. | see the table above |
| `conditions` | A list of conditions (QUESTS_SCHEMA.md, Condition types); all must hold. | none (always runs) |
| `side_effects` | A list of side effects (QUESTS_SCHEMA.md, Side effect types). | required |

**Every built cell of this type runs the trigger once.** With three MILK BARs built, an `"any"` trigger runs three times for one event, once per MILK BAR. That is what you want for a text over each cell, but a side effect on the event's monster then also happens three times: `"multiply"` speed by 2 makes it 8 times faster. Use `"self"` (a monster leaves exactly one cell), or `"set"` instead of `"multiply"`.

Mistakes are mod errors when the mod loads (log, [3.5](#35-the-log-file-gnx_debugtxt)), and the entry is skipped: an `on_` key that is no action (`on_scene_begin`), a `from` other than the three words, a trigger without `side_effects`, `triggers` that is not an object.

### 29.2 Actions

| Key | When |
|-----|------|
| `on_scene_start`, `on_scene_end` | the cell's scene starts (a monster arrived) / ends |
| `on_mon_enter` | a monster takes its place in the cell |
| `on_mon_exit` | a monster that was inside leaves the cell (one event per monster) |
| `on_ej` | the captive reaches the ejaculation phase |
| `on_birth` | a monster is born in the cell |
| `on_milk` | the cell is milked |
| `on_work_start`, `on_work` | a worker cell's monster starts work / finishes it ([29.8](#298-worker-cells-monsters-that-work-in-a-cell)) |
| `on_<phase>_start`, `on_<phase>_end` | the captive's art phase changes: the old phase ends, the new one starts. Phases: `start`, `idle`, `loop`, `ej`, `birth`, `idle_start`, `start_loop`, `loop_ej`, `ej_birth` (e.g. `on_loop_start`, `on_idle_end`) |

Only `on_mon_enter`, `on_mon_exit`, `on_work_start` and `on_work` know their monster (`mon` below). A phase ends when the next one starts, so the last phase of a scene ends when the next scene's first phase starts, or when the captive leaves the cell.

### 29.3 Conditions on the event

Besides every quest condition, a trigger can test the event itself:

```json
{ "type": "event_equals", "path": "source.slot_data.h_type", "value": "MILK BAR" }
```

`path` starts at:

| Start | What it is |
|-------|------------|
| `source` | the cell the event came from |
| `observer` | the cell running the trigger |
| `mon` | the event's monster (`on_mon_enter`, `on_mon_exit`; never matches elsewhere) |
| `payload` | the event's data: `payload.placement` (the monster's place) on `on_mon_enter` / `on_mon_exit` |

After the start come the game's own fields, e.g. `source.slot_data.h_type`, `mon.mon_data.mon_type`, `source.unit_data.class_name`. `value` is compared as it is: a number only matches a number, text only text (`"0"` never matches `0`). A path ending in `h_type` takes a cell name: `"Watch Tower"` for a cell of your mod, `"other_mod.Watch Tower"` for another mod's. A missing field or a gone cell never matches.

`and` / `or` group conditions, and nest:

```json
"conditions": [
  { "type": "or", "conditions": [
    { "type": "event_equals", "path": "source.slot_data.h_type", "value": "MILK BAR" },
    { "type": "event_equals", "path": "source.slot_data.h_type", "value": "MILK BAR 2" }
  ] },
  { "type": "event_equals", "path": "mon.mon_data.mon_type", "value": 0 }
]
```

The list itself is an `and`: all of its conditions must hold.

> The paths read the game's internal fields; they can change with a game update.

`chance` holds a share of the times it is checked: `{ "type": "chance", "value": 25 }` holds 25 % of the time. Each built cell rolls on its own, so with three cells an `"any"` trigger can run 0 to 3 times. It works in quests too (it is rolled each time the condition is checked).

### 29.4 Side effects at a target

Two side effects act on a `target`: `"slot"` (default, the cell running the trigger), `"source"` (the cell the event came from) or `"mon"` (the event's monster).

```json
{ "type": "pop_up", "text": "Spotted!", "icon": 4, "target": "mon" }
```

`pop_up` floats `text` over the target, like the food shrine's numbers. `text` is a key of your mod's `popups` (quests.json) or the text itself; `icon` is a frame of the game's icon sprite shown after it. Without a target (a monster on another event, a quest), the text shows in the top banner.

```json
{ "type": "modify", "target": "mon", "path": "mon_data.spd", "op": "multiply", "value": 2 }
```

`modify` changes a number on the target: `op` is `"add"`, `"subtract"`, `"multiply"` or `"set"`. Text fields take only `"set"` with a text `value`. `path` starts at a variable of the target (`mon_data`, `slot_data`, `unit_data`) and goes into its fields. Only a field that exists and holds the same kind of value changes: a misspelt path does nothing, so it never adds a field to the save. The change is saved with the target and adds up: `"multiply"` on every `on_mon_exit` doubles the speed again on each visit. `modify` only works in cell triggers.

```json
{ "type": "mood", "value": 0.5, "target": "mon" }
```

`mood` changes the nest's mood, on the game's own scale: a dirty cell costs a monster -0.18 to -0.54, a monster sent away -0.7. With a monster `target`, that monster also shows its mood bubble: happy for a positive `value`, less and less happy below 0. The mood itself is the nest's, whatever the target.

### 29.5 Chains, random picks and sound

```json
{ "type": "emit", "event": "my_mod:alarm" }
```

`emit` sends an event of your own: every trigger keyed by it runs, in any cell (`"triggers": { "my_mod:alarm": [...] }`), and quest triggers can hook it too. The event id needs a colon; `core:` is GNX's own and is refused. Its source is the cell running the trigger, so `"from": "other"` there means "sent by another cell", and the first event's monster goes along (`mon`, `payload`).

```json
{ "type": "fire_event", "event": "first_visitor" }
```

`fire_event` fires a quests.json event as a trigger would: its dialog, side effects and `next_event`. `"first_visitor"` is an event of your mod, `"other_mod.first_visitor"` one of another mod. An event that does not exist is a mod error when it is fired.

`emit` and `fire_event` can set each other off; a chain that goes 8 deep (a trigger that sets itself off) stops there, with a mod error.

```json
{ "type": "play_sound", "sound": "ding.ogg" }
```

`play_sound` plays a file of your mod's `sounds/` folder at the game's sound volume. A missing file is a mod error when the mod loads.

```json
{ "type": "one_of", "options": [
  { "weight": 3, "side_effects": [{ "type": "pop_up", "text": "Nice!" }] },
  { "side_effects": [{ "type": "add_gold", "amount": 10 }, { "type": "play_sound", "sound": "coin.ogg" }] }
] }
```

`one_of` runs the side effects of one option, picked at random: an option with `"weight": 3` comes three times as often as one with the default 1, and `0` turns it off. Together with `chance` it makes a cell less predictable.

### 29.6 Cells that use up and make resources

New in 1.6.1. `scene_requires` holds a cell's scene back until its conditions hold, and the cell's triggers can then pay for the scene and give something back:

```json
{
  "name": "MILK BAR",
  "scene_requires": [ { "type": "has_item", "item": "SWEET HERB" } ],
  "triggers": {
    "on_scene_start": [ { "side_effects": [
      { "type": "take_item", "item": "SWEET HERB" },
      { "type": "add_food", "amount": -5 }
    ] } ],
    "on_scene_end": [ { "side_effects": [
      { "type": "add_milk", "grade": 2, "amount": 3 }
    ] } ]
  }
}
```

**What this example does:** the MILK BAR calls no monster while the inventory has no SWEET HERB. Each scene then uses one herb and 5 food when it starts and gives 3 grade-2 milk when it ends.

- `scene_requires` is one condition or a list of them (QUESTS_SCHEMA.md, Condition types), checked in your mod; all must hold. The cell checks them each time it is about to call a monster (every 4 to 6 seconds), and monsters leaving a DRINK cell do not pick it either. A scene already running goes on.
- It works in the cells whose monsters walk in, like the ON/OFF row of the cell window (a captive is waiting, monsters come from the floor). Tentacle, underground and birth cells do not call monsters and ignore it.
- **Cells that act on their neighbours.** A cell can milk the captives around it on a timer, as the tentacle CLEAN cleans the cells around it:

```json
"triggers": {
  "every": [ { "frames": 600, "side_effects": [ { "type": "milk_nearby", "range": 3 } ] } ]
}
```

  `milk_nearby` takes the milk of the captives that have some in the cells up to `range` slots away (default 3) on the cell's floor, nearest first, at most `max` of them (default all). Each pays as at the end of a MILK 1 scene (grade from her level, `milk_lvl`, `milk_by_father`), with the milk popup over her cell and her cell's `on_milk`. MILK 1, MILK 2, DRINK (and `like` DRINK cells) and DAIRY keep their captives' milk. New in 1.6.1.
- **Moving a captive to another cell.** `send_captive` moves the captive of the cell into the nearest empty cell of another type, as if the player dragged her there:

```json
"on_scene_end": [ { "conditions": [ { "type": "chance", "value": 50 } ], "side_effects": [ { "type": "send_captive", "to": "BIRTH CELL" } ] } ]
```

  `to` is a cell of your mod, `"other_mod.NAME"`, a vanilla number (`5` = BIRTH 1), or a list of them. The cell is looked for on the same floor, nearest first; with `"any_floor": true` the other floors are searched after. The target must take her by the game's own rules (`required_class`, `only_listed_cells`, the shrine and tentacle rules); cells busy with a TRANSFER carry are skipped. When no cell fits she stays, and the log says so (`[GNX] send_captive: no empty cell that takes her`). The move happens on the next frame, so it is safe from any trigger, `on_scene_end` included. New in 1.6.1.
- The resource side effects work in quests too: `add_food` (a negative amount stops at 0), `add_milk` (`grade` 0-4), `give_item`, `take_item`, `add_gold`, `unlock_prop`. The conditions `food_gte`, `milk_gte`, `has_item` and `gold_gte` test the stock.
- A cell's triggers run once per built cell of its type ([29.1](#291-how-a-trigger-runs)): keep `"from": "self"` (the default for `on_` keys) so each cell pays for its own scene.
- The check has no event to read: `event_equals` in `scene_requires` is a mod error and `scene_requires` is ignored. `chance` works: it rolls at each check.

### 29.7 Seeing events

GNX DEBUG > EVENTS writes every event to the log ([3.5](#35-the-log-file-gnx_debugtxt)) as `[GNX-EVENT]` lines: its name, the source cell, its monster and how many triggers listen. Each `modify` logs the old and new value. When a mod loads, each of its triggers is logged as `[GNX] cell trigger cell=<name> hook=<event> from=<from> ...`.


### 29.8 Worker cells: monsters that work in a cell

A cell with `worker` calls monsters from its floor to work in it, one per place. A worker walks in, works there for a while, then goes home, and the cell's `on_work` triggers run. The cell can take no captive (a pump house, a forge, a kitchen), or have workers beside its captive's scene (a goblin at a milking machine).

```json
{
  "name": "PUMP HOUSE",
  "slot_type": 0,
  "category": "utility",
  "price": 300,
  "sprites": { "pump_goblin": { "strip": "strips/pump_goblin.png", "frames": 6, "xorig": 0, "yorig": 66 } },
  "physical": { "layers": [[0, "spr_slot_wall_1_back", false, -1]], "scr_draw": "scr_draw_slot_gnx" },
  "worker": { "mon_types": ["goblin"], "every": 600, "work_frames": 300, "fps": 8, "art": "gnx:pump_goblin" },
  "triggers": {
    "on_work": [ { "side_effects": [ { "type": "add_milk", "amount": 1, "grade": 0 } ] } ]
  }
}
```

| Key | What it does | Default |
|---|---|---|
| `mon_types` | Which monsters come, tried in this order: names (`"goblin"`, `"hobgoblin"`, `"ogre"`, a custom type's name) or numbers 0-3. Tentacles (and types `like` a tentacle) do not walk and are skipped. | `["goblin"]` |
| `every` | Frames between two calls (60-36000, game time). Each call brings one monster for a free place. | 600 |
| `work_frames` | How long a monster works (30-36000). | 300 |
| `fps` | Speed of the work art, frames per second (1-60). | 8 |
| `places` | Where the workers are, as `[x, y]` offsets from the cell, 1 to 8 of them: one worker per place. | `[[0, 0]]` |
| `art` | The picture drawn at a place while its monster works, looped: a sprite (`"gnx:key"`, a game sprite name), or an object by monster type name with `"any"` for the rest (`{ "goblin": "gnx:g_pump", "any": "gnx:pump" }`). A list gives each place its own (the last entry for the places after it). Drawn where the cell's layers are drawn plus the place's offset, with the sprite's own origin: make it like a layer of the cell. | none (nothing drawn) |
| `when` | `"empty"`: the cell takes no captive and only works. `"captive"`: workers come only while a captive is in the cell, beside her scene. `"always"`: with or without a captive. | `"empty"` |
| `behind` | `true`: the workers are drawn before the cell (behind the captive and the cell's layers); else over the cell. | `false` |

- **The call:** a monster of the first type that has one free: one wandering on the cell's floor, else a new one from the nest through the nearest door, as cells call monsters ([11.1](#111-mon_placements)). Nobody free: it tries again `every` frames later. A cell whose `scene_requires` ([29.6](#296-cells-that-use-up-and-make-resources)) do not hold calls nobody; work already started ends normally. A cell turned off calls nobody, and its workers, on their way or at work, go home at once without `on_work`.
- **At work** the monster is hidden and its place draws `art`. `on_work_start` runs when it arrives, `on_work` when it is done, once per worker; both know the monster (`mon`).
- **Beside a scene** (`"captive"`, `"always"`): the cell is an ordinary scene cell with its own scene monsters; workers never take part in the scene, and the scene monsters never become workers. With `"captive"`, a worker already there finishes when the captive leaves, and nobody new comes. Such a cell needs the full `physical` block of any new cell.
- **No captive** (`"empty"`): the cell is `slot_h: false` and has no scene. The scene keys a new cell needs elsewhere (`scr_idle`, `scr_h`, `allow_preg`, `max_mon_num`, the `hand_*`, `sq_*` and `sp_*` keys) can be left out of `physical`; `layers` and `scr_draw` are still needed.
- **Saving:** the work is not saved. A monster at work when the game is saved goes home after loading; one on its way still comes and takes a free place. Selling or rebuilding the cell sends its workers home, without `on_work`.
- Off-screen cells pause their work, as other cells do.

## Appendix A. Vanilla IDs and cell list

**In short:** the ID numbers of the unmodded game's classes, monster types, raid stages and cells, for numeric IDs, vanilla patches and `character_row`.

### A.1 Class IDs

| class_id | In-game name | Registry name | Special (boss) |
|---|---|---|---|
| 0 | PEASANT | peasant | no |
| 1 | CLERIC | cleric | no |
| 2 | KNIGHT | knight | no |
| 3 | RANGER | ranger | no |
| 4 | NUN | nun | no |
| 5 | SAMURAI | samurai | no |
| 6 | SHAMAN | mage | no |
| 7 | WARRIOR | warrior | no |
| 8 | LILITH | lilith | yes |
| 9 | HATHOR | cow | yes |
| 10 | NYX | nyx | yes |
| 11 | SELENE | giant | yes |
| 12 | MORRIGAN | morrigan | yes |
| 13 | BASTET | cat | yes |

- Mod classes get IDs from 14 to 9999 ([3.4](#34-duplicate-ids)).
- The registry name is GNX's internal name, used by some keys (`cow` for Hathor, `cat` for Bastet). Class 11 is `giant` internally but is the boss SELENE; the GIANT *cell* is h_type 37.
- SHAMAN and WARRIOR always use the kneeling `leg_0` body.

### A.2 Monster types (mon_type)

`0` goblin, `1` hobgoblin, `2` tentacle, `3` ogre; JSON keys use the same names (`goblin`, `hobgoblin`, `tentacle`, `ogre`). A custom monster type ([28](#28-custom-monster-types-monstersjson)) has no fixed number: write its name. A number from 4 up for a type in a mod's JSON is a mod error.

### A.3 Raid stages

`0` Village, `1` Mountain, `2` Forest, `3` Castle, `4` Tower (the boss tower: encounter level 0 is the normal tower, level 1 the endless tower, and it has no level 2; [§13](#13-raid-spawns-and-the-trade-shop), [§15](#15-bosses-cage-escape-and-tower)).

| Stage | Name in JSON | Button on the raid map |
|---|---|---|
| 0 Village | `vanilla.VILLAGE` | 240, 92 |
| 1 Mountain | `vanilla.MOUNTAIN` | 188, 108 |
| 2 Forest | `vanilla.FOREST` | 266, 50 |
| 3 Castle | `vanilla.CASTLE` | 272, 103 |
| 4 Tower | `vanilla.TOWER` | 294, 80 |

Mod stages come after these ([27](#27-raid-stages-raidsjson)). Raid carts leave the nest at 200, 59.

### A.4 Vanilla cells

- **h_type**: the cell's ID; 0, 16, 26 and 35 are not cells.
- **In-game name** is the English build-button name; **Registry name** is the `name` GNX stores (seen in some log lines). They differ for several cells.
- **Build tab**: the cell's `category`, which decides its size: `breed`/`utility`/`pleasure` small, `b_…` big, `t_…` tentacle. No vanilla cell is `xl_breed` (XL was added by GNX 1.4.6) or `ug_breed` (underground, added by GNX 1.5).
- **slot_type**: registry number (0 small, 1 big, 3 tentacle). It does not set the size and does not always match it (see GIANT or the OGRE cells); in a mod cell it only affects the default `base_body` ([10.1](#101-human_spr-the-three-modes)).
- **Body**: the cell's `human_spr`: `standard` / `big` / `tent` = class sprites on that `base_body`, `fixed` = the cell's own human sprites, `—` = the game's own code draws the cell.
- **Strip row**: the row the cell uses in a class's body strips ([5.5](#55-how-frames-are-arranged-in-a-strip)).

| h_type | In-game name | Registry name | Build tab | slot_type | Body | Strip row | Notes |
|---|---|---|---|---|---|---|---|
| 1 | WALL 1 | WALL 1 | breed | 0 | standard | 0 | |
| 2 | WALL 2 | WALL 2 | breed | 0 | standard | 1 | |
| 3 | TITFUCK | T.FRAME 1 | pleasure | 0 | standard | 2 | |
| 4 | MILK 1 | MILK 1 | utility | 0 | standard | 3 | |
| 5 | BIRTH 1 | BIRTH 1 | utility | 0 | standard | 4 | |
| 6 | ORAL | BJ 1 | pleasure | 0 | standard | 5 | |
| 7 | WALL 3 | WALL 3 | breed | 0 | standard | 6 | |
| 8 | WALL 4 | WALL 4 | breed | 0 | standard | 7 | |
| 9 | M.PRESS 1 | M.PRESS 1 | breed | 0 | standard | 8 | |
| 10 | DISPLAY | DISPLAY | utility | 0 | standard | 9 | |
| 11 | DRINK | DRINK | utility | 0 | standard | 10 | |
| 12 | BIRTH 2 | BIRTH 2 | utility | 0 | standard | 11 | |
| 13 | PRONE | PRONE | breed | 0 | standard | 12 | |
| 14 | RIDE 1 | RIDE | breed | 0 | standard | 13 | |
| 15 | FOREPLAY | FOREPLAY | pleasure | 0 | standard | 14 | |
| 17 | TRANSFER | CAGE | b_utility | 1 | big | 0 | |
| 18 | G.BANG 2 | G.BANG 2 | b_breed | 1 | big | 1 | |
| 19 | G.BANG 1 | G.BANG 1 | b_breed | 1 | big | 2 | |
| 20 | M.PRESS 2 | OGRE FRONT | b_breed | 0 | big | 3 | |
| 21 | BEHIND | OGRE BEHIND | b_breed | 0 | big | 4 | |
| 22 | RIDE 2 | OGRE BEHIND 2 | b_breed | 0 | big | 5 | |
| 23 | G.BANG 3 | G.BANG 3 | b_breed | 1 | big | 6 | |
| 24 | PATROL | DISPLAY_B | b_utility | 1 | big | 7 | |
| 25 | CLONE | CLONE_B | b_utility | 1 | — | — | |
| 27 | BIND 1 | BIND 1 | t_breed | 3 | tent | 0 | |
| 28 | BIND 2 | BIND 2 | t_breed | 3 | tent | 1 | |
| 29 | T.WALL 3 | T.WALL 3 | t_breed | 3 | tent | 2 | |
| 30 | MILK 2 | MILK 2 | t_utility | 3 | tent | 3 | |
| 31 | T.WALL 1 | T.WALL 1 | t_breed | 3 | tent | 4 | |
| 32 | T.WALL 2 | T.WALL 2 | t_breed | 3 | tent | 5 | |
| 33 | RECOVER | RECOVER | t_utility | 3 | tent | 6 | |
| 34 | CLEAN | CLEAN | t_utility | 3 | — | — | |
| 36 | DAIRY | DAIRY | b_other | 1 | fixed | — | `required_class` 9 (HATHOR) |
| 37 | GIANT | GIANT | b_other | 0 | standard | — | `required_class` 11 (SELENE); classes with `clothing_giant` use it ([§7](#7-clothing-maps-how-a-class-looks-in-each-cell)) |
| 38 | CHAINS | CHAINS | b_other | 1 | fixed | — | `required_class` 12 (MORRIGAN) |
| 39 | L.SHRINE | LILITH SHRINE | b_other | 0 | fixed | — | `required_class` 8 (LILITH) |
| 40 | S.SHRINE | S.SHRINE | b_other | 1 | — | — | |
| 41 | F.SHRINE | F.SHRINE | b_other | 1 | — | — | |
| 42 | R.SHRINE | R.SHRINE | b_other | 1 | — | — | |

> **When** G.BANG cells are looked up by number: G.BANG 1 is h_type **19** and G.BANG 2 is h_type **18**, the other way round from the names.

### A.5 Game sprites per vanilla cell

What each vanilla cell draws, by game sprite name, for mods that reuse or replace them (`sprite_replace` [5.9](#59-replacing-game-sprites-sprite_replace), game sprite names in a cell [5.4](#54-gnx-references-and-vanilla-sprite-names)). Generated from the game's code by `python tools/cell_sprite_table.py`; every name was checked against the sprite list of the game's `data.win`.

- **Cell layers**: the cell's own pictures (back, front, extras, dirt, the fluid effect `spr_sp_*`), from the cell's setup.
- **Monsters**: monster sprites the game picks for this cell only. A cell with none here uses the shared sheets listed under the table; its strip row (A.4) picks the frames. Each monster `_alpha` sprite has a `_line` twin with the outlines, not listed.
- **Captive**: most cells draw the captive from the class sheets ([7](#7-clothing-maps-how-a-class-looks-in-each-cell)); the cells listed here have their own captive sprites.
- **Draw script**: the script that draws the cell and the sprites it adds itself (`scr_draw_slot_parts` is the default).

Not listed: props such as the newborns, the tentacles of tentacle cells (`spr_h_tent_mon`, `spr_h_tent_ej_mon`) and the floor's wall styles. The game's own names do not always follow the button names: `gb_1` is drawn in G.BANG 2 and `gb_2` in G.BANG 1.

| h_type | Cell | Cell layers | Monsters | Captive (cell's own) | Draw script and what it adds |
|---|---|---|---|---|---|
| 1 | WALL 1 | `spr_dirt_wall`, `spr_slot_wall_1_back`, `spr_slot_wall_1_handc`, `spr_slot_wall_1_extra`, `spr_sp_v_start` | none | class sheets | `scr_draw_slot_parts_wall`: `spr_slot_wall` |
| 2 | WALL 2 | `spr_dirt_wall`, `spr_slot_wall_2_back`, `spr_slot_wall_2_legc`, `spr_slot_wall_2_handc`, `spr_sp_v_start` | none | class sheets | `scr_draw_slot_parts_wall`: `spr_slot_wall` |
| 3 | TITFUCK | `spr_slot_tf_1_back`, `spr_slot_tf_1_extra`, `spr_dirt_tf`, `spr_slot_tf_1_handc`, `spr_sp_v_start` | none | class sheets | `scr_draw_slot_parts` |
| 4 | MILK 1 | `spr_slot_milk_1_back`, `spr_slot_milk_1_handc`, `spr_slot_milk_1_sign` | **goblin**: `spr_h_goblin_milk_loop_alpha` | class sheets | `scr_draw_slot_milk`: `spr_h_goblin_milk_loop_line`, `spr_bowl` |
| 5 | BIRTH 1 | `spr_slot_birth_back`, `spr_slot_birth_extra`, `spr_slot_birth_sign` | none | class sheets | `scr_draw_slot_parts` |
| 6 | ORAL | `spr_slot_bj_1_back`, `spr_dirt_wall`, `spr_slot_bj_1_handc`, `spr_sp_v_start` | none | class sheets | `scr_draw_slot_parts` |
| 7 | WALL 3 | `spr_dirt_wall`, `spr_slot_wall_3_back`, `spr_slot_wall_3_legc`, `spr_slot_wall_3_handc`, `spr_sp_v_start` | none | class sheets | `scr_draw_slot_parts_wall`: `spr_slot_wall` |
| 8 | WALL 4 | `spr_dirt_wall`, `spr_slot_wall_4_back`, `spr_slot_wall_4_handc`, `spr_slot_wall_4_extra`, `spr_sp_v_start` | none | class sheets | `scr_draw_slot_parts_wall`: `spr_slot_wall` |
| 9 | M.PRESS 1 | `spr_slot_press_1_back`, `spr_slot_press_1_extra`, `spr_dirt_mp`, `spr_slot_press_1_handc`, `spr_sp_v_start` | none | class sheets | `scr_draw_slot_parts` |
| 10 | DISPLAY | `spr_slot_display_back`, `spr_slot_display_sign` | none | class sheets | `scr_draw_slot_parts` |
| 11 | DRINK | `spr_slot_drink_back`, `spr_slot_drink_handc`, `spr_slot_drink_sign` | **goblin**: `spr_h_goblin_drink_loop_alpha`, `spr_h_goblin_drink_loop_touch`, `spr_h_goblin_drink_loop_touch_nyx`, `spr_h_goblin_drink_loop_touch_lilith`, `spr_h_goblin_drink_loop_touch_morrigan`, `spr_h_goblin_drink_loop_touch_cat` | class sheets | `scr_draw_slot_drink`: `spr_h_goblin_drink_base`, `spr_h_goblin_drink_cow`, `spr_h_goblin_drink_nyx`, `spr_h_goblin_drink_lilith`, `spr_h_goblin_drink_cat`, `spr_h_goblin_drink_morrigan` |
| 12 | BIRTH 2 | `spr_slot_birth_2_back`, `spr_slot_birth_2_front`, `spr_slot_birth_2_sign` | none | class sheets | `scr_draw_slot_parts` |
| 13 | PRONE | `spr_slot_prone_1_back`, `spr_dirt_prone`, `spr_slot_prone_1_handc`, `spr_sp_v_start` | none | class sheets | `scr_draw_slot_parts` |
| 14 | RIDE 1 | `spr_dirt_back`, `spr_slot_ride_extra`, `spr_sp_v_start` | none | class sheets | `scr_draw_slot_parts` |
| 15 | FOREPLAY | `spr_slot_foreplay`, `spr_sp_v_start` | none | class sheets | `scr_draw_slot_parts` |
| 17 | TRANSFER | `spr_slot_carry_extra`, `spr_slot_carry_back`, `spr_slot_carry_sign` | none | class sheets | `scr_draw_slot_carry`: `spr_slot_carry_front` |
| 18 | G.BANG 2 | `spr_dirt_big`, `spr_slot_gb_1_back`, `spr_slot_gb_sign`, `spr_sp_v_start` | **goblin**: `spr_h_goblin_gb_1_loop_alpha`, `spr_h_goblin_gb_1_v3_loop_alpha`, `spr_h_ogre_touch_loop`, `spr_h_goblin_gb_1_cow_loop_alpha`, `spr_h_goblin_gb_1_lilith_loop_alpha`, `spr_h_ogre_touch_loop_cow`, `spr_h_ogre_touch_loop_nyx`, `spr_h_ogre_touch_loop_morrigan`, `spr_h_ogre_touch_loop_cat`, `spr_h_ogre_touch_loop_lilith`<br>**hobgoblin**: `spr_h_hobgoblin_gb_1_loop_alpha`, `spr_h_hobgoblin_gb_1_v3_loop_alpha`, `spr_h_hobgoblin_gb_1_lilith_loop_alpha` | class sheets | `scr_draw_slot_gb_1`: `spr_h_gb_1_big_loop_breast_d2`, `spr_h_goblin_gb_1_loop_line`, `spr_h_gb_1_big_loop_breast_v3_d2`, `spr_h_goblin_gb_1_v3_loop_line`, `spr_h_gb_1_big_loop_breast_cow`, `spr_h_goblin_gb_1_cow_loop_line`, `spr_h_gb_1_big_loop_breast_cat`, `spr_h_gb_1_big_loop_breast_morrigan`, `spr_h_gb_1_big_loop_breast_nyx`, `spr_h_gb_1_big_loop_breast_lilith`, `spr_h_goblin_gb_1_lilith_loop_line` |
| 19 | G.BANG 1 | `spr_dirt_big`, `spr_slot_gb_2_back`, `spr_slot_gb_sign`, `spr_sp_v_start` | **goblin**: `spr_h_goblin_gb_2_loop_alpha`, `spr_h_goblin_gb_2_v3_loop_alpha`, `spr_h_goblin_gb_2_loop_enter`, `spr_h_goblin_gb_2_cow_loop_alpha`, `spr_h_goblin_gb_2_loop_enter_cow`, `spr_h_goblin_gb_2_loop_enter_nyx`, `spr_h_goblin_gb_2_loop_enter_morrigan`, `spr_h_goblin_gb_2_loop_enter_cat`, `spr_h_goblin_gb_2_loop_enter_lilith` | class sheets | `scr_draw_slot_gb_2` |
| 20 | M.PRESS 2 | `spr_dirt_big`, `spr_o_big`, `spr_sp_v_start` | none | class sheets | `scr_draw_ogre_front` |
| 21 | BEHIND | `spr_dirt_big`, `spr_o_big` | none | class sheets | `scr_draw_ogre_behind` |
| 22 | RIDE 2 | `spr_dirt_big`, `spr_o_big`, `spr_sp_v_start` | none | class sheets | `scr_draw_ogre_behind` |
| 23 | G.BANG 3 | `spr_dirt_big`, `spr_o_big`, `spr_slot_gb_sign`, `spr_sp_v_start` | **goblin**: `spr_h_goblin_gb_3_loop_body_alpha`, `spr_h_goblin_gb_3_loop_hand_alpha`, `spr_h_goblin_gb_3_loop_enter`, `spr_h_goblin_gb_3_cow_loop_hand_alpha`, `spr_h_goblin_gb_3_cow_loop_enter`, `spr_h_goblin_gb_3_lilith_loop_hand_alpha`, `spr_h_goblin_gb_3_lilith_loop_enter`, `spr_h_goblin_gb_3_nyx_loop_enter`, `spr_h_goblin_gb_3_cat_loop_enter`, `spr_h_goblin_gb_3_morrigan_loop_enter`<br>**hobgoblin**: `spr_h_hobgoblin_gb_3_loop_body_alpha`, `spr_h_hobgoblin_gb_3_loop_hand_alpha`, `spr_h_hobgoblin_gb_3_loop_enter`, `spr_h_hobgoblin_gb_3_cow_loop_hand_alpha`, `spr_h_hobgoblin_gb_3_cow_loop_enter`, `spr_h_hobgoblin_gb_3_lilith_loop_hand_alpha`, `spr_h_hobgoblin_gb_3_lilith_loop_enter`, `spr_h_hobgoblin_gb_3_cat_loop_enter`, `spr_h_hobgoblin_gb_3_nyx_loop_enter`, `spr_h_hobgoblin_gb_3_morrigan_loop_enter` | class sheets | `scr_draw_ogre_behind` |
| 24 | PATROL | `spr_slot_patrol_back`, `spr_slot_patrol_sign` | none | class sheets | `scr_draw_slot_patrol`: `spr_slot_carry_front` |
| 25 | CLONE | `spr_slot_clone_sign` | none | class sheets | `scr_draw_slot_clone`: `spr_slot_clone`, `spr_slot_clone_loop` |
| 27 | BIND 1 | `spr_tent_front`, `spr_sp_v_start` | none | class sheets | `scr_draw_slot_tent` |
| 28 | BIND 2 | `spr_tent_front`, `spr_sp_v_start` | none | class sheets | `scr_draw_slot_tent` |
| 29 | T.WALL 3 | `spr_slot_wall_tent`, `spr_tent_front_1`, `spr_tent_front_2`, `spr_tent_front`, `spr_sp_v_start` | none | class sheets | `scr_draw_slot_tent` |
| 30 | MILK 2 | `spr_slot_wall_tent_2`, `spr_slot_milk_2_sign`, `spr_tent_front` | none | class sheets | `scr_draw_slot_tent` |
| 31 | T.WALL 1 | `spr_slot_wall_tent`, `spr_tent_front_1`, `spr_tent_front_2`, `spr_tent_front`, `spr_sp_v_start` | none | class sheets | `scr_draw_slot_tent` |
| 32 | T.WALL 2 | `spr_slot_wall_tent`, `spr_tent_front_1`, `spr_tent_front_2`, `spr_tent_front`, `spr_sp_v_start` | none | class sheets | `scr_draw_slot_tent` |
| 33 | RECOVER | `spr_slot_wall_tent_2`, `spr_slot_recover_sign`, `spr_tent_front` | none | class sheets | `scr_draw_slot_tent` |
| 34 | CLEAN | `spr_slot_clean_back`, `spr_slot_clean_sign` | none | class sheets | `scr_draw_slot_parts` |
| 36 | DAIRY | `spr_cow_blink`, `spr_dirt_big`, `spr_slot_cow_extra`, `spr_slot_cow_sign`, `spr_sp_v_start` | **goblin**: `spr_h_goblin_dairy_loop_alpha`, `spr_h_goblin_dairy_loop_touch`<br>**hobgoblin**: `spr_h_hobgoblin_dairy_loop_alpha`, `spr_h_hobgoblin_dairy_loop_touch` | `spr_cow_idle_head`, `spr_cow_breast`, `spr_cow_idle_hand`, `spr_cow_idle_leg`, `spr_cow_loop_head`, `spr_cow_loop_hand`, `spr_cow_loop_leg` | `scr_draw_slot_cow`: `spr_h_goblin_dairy_pump` |
| 37 | GIANT | `spr_dirt_giant`, `spr_slot_giant_extra`, `spr_slot_giant_control`, `spr_slot_giant_sign`, `spr_sp_v_start` | **goblin**: `spr_h_goblin_body_start_alpha_giant`, `spr_h_goblin_body_start_pen_giant`, `spr_h_goblin_body_alpha_giant`, `spr_h_goblin_pen_giant`, `spr_h_goblin_touch_giant`, `spr_h_goblin_enter_giant`<br>**hobgoblin**: `spr_h_hobgoblin_body_start_alpha_giant`, `spr_h_hobgoblin_body_start_pen_giant`, `spr_h_hobgoblin_body_alpha_giant`, `spr_h_hobgoblin_pen_giant`, `spr_h_hobgoblin_touch_giant`, `spr_h_hobgoblin_enter_giant`<br>**ogre**: `spr_h_ogre_giant_start_alpha`, `spr_h_ogre_giant_start_pen`, `spr_h_ogre_giant_loop_alpha`, `spr_h_ogre_giant_loop_pen`, `spr_h_ogre_giant_loop_touch` | class sheets | `scr_draw_slot_giant`: `spr_slot_giant_pillar`, `spr_h_goblin_body_start_line_giant`, `spr_h_hobgoblin_body_start_line_giant`, `spr_h_goblin_head_alpha_giant`, `spr_h_goblin_head_line_giant`, `spr_h_hobgoblin_head_alpha_giant`, `spr_h_hobgoblin_head_line_giant`, `spr_slot_giant_birth`, `spr_giant_idle_cloth` |
| 38 | CHAINS | `spr_dirt_big`, `spr_slot_chain_bg`, `spr_slot_chain_extra`, `spr_slot_chain_sign`, `spr_sp_v_start` | **ogre**: `spr_h_ogre_body_loop_morrigan` | `spr_h_morrigan_chain_idle_breast`, `spr_h_morrigan_chain_idle_leg`, `spr_h_morrigan_chain_idle_breast_c`, `spr_h_morrigan_chain_idle_leg_c`, `spr_h_morrigan_chain_loop_breast`, `spr_h_morrigan_chain_loop_leg`, `spr_h_morrigan_chain_loop_breast_c`, `spr_h_morrigan_chain_loop_leg_c` | `scr_draw_slot_chain`: `spr_h_ogre_body_loop_morrigan_extra` |
| 39 | L.SHRINE | `spr_slot_l_shrine`, `spr_dirt_l_shrine`, `spr_slot_lilith_sign`, `spr_sp_v_start` | **goblin**: `spr_h_goblin_shrine_start_body_alpha`, `spr_h_goblin_shrine_start_hand_alpha`, `spr_h_goblin_shrine_start_pen`, `spr_h_goblin_shrine_alpha`, `spr_h_goblin_shrine_touch`, `spr_h_goblin_shrine_enter`<br>**hobgoblin**: `spr_hobgoblin_shrine_start_body_alpha`, `spr_hobgoblin_shrine_start_hand_alpha`, `spr_hobgoblin_shrine_start_pen`, `spr_h_hobgoblin_shrine_alpha`, `spr_h_hobgoblin_shrine_touch`, `spr_h_hobgoblin_shrine_enter`<br>**ogre**: `spr_h_ogre_shrine_start_alpha`, `spr_h_ogre_shrine_start_enter`, `spr_h_ogre_shrine_loop_alpha`, `spr_h_ogre_shrine_loop_enter` | `spr_h_lilith_shrine_idle_head`, `spr_h_lilith_shrine_idle_breast`, `spr_h_lilith_hand`, `spr_h_lilith_shrine_idle_leg`, `spr_h_lilith_shrine_idle_breast_c`, `spr_h_lilith_hand_c`, `spr_h_lilith_shrine_idle_leg_c`, `spr_h_lilith_shrine_loop_head`, `spr_h_lilith_shrine_loop_hand`, `spr_h_lilith_shrine_loop_leg`, `spr_h_lilith_shrine_loop_leg_c` | `scr_draw_slot_l_shrine`: `spr_h_lilith_shrine_loop_breast_gob`, `spr_h_lilith_shrine_loop_breast_norm`, `spr_h_lilith_shrine_loop_breast_c_gob`, `spr_h_lilith_shrine_loop_breast_norm_c`, `spr_slot_l_candle` |
| 40 | S.SHRINE | `spr_dirt_big`, `spr_slot_v_shrine` | none | class sheets | `scr_draw_slot_parts` |
| 41 | F.SHRINE | `spr_dirt_big`, `spr_slot_f_shrine` | none | class sheets | `scr_draw_slot_parts` |
| 42 | R.SHRINE | `spr_dirt_big`, `spr_slot_r_shrine` | none | class sheets | `scr_draw_slot_parts` |

Shared monster sheets (cells without their own monster art above; the cell's strip row picks the frames):

- **goblin**: `spr_h_goblin_body_start_v1_alpha`, `spr_h_goblin_body_start_v2_alpha`, `spr_h_goblin_hand_start_alpha`, `spr_h_goblin_pen_start`, `spr_h_goblin_touch_start`, `spr_h_goblin_body_start_cow_alpha`, `spr_h_goblin_touch_start_cow`, `spr_h_goblin_touch_start_nyx`, `spr_h_goblin_touch_start_cat`, `spr_h_goblin_touch_start_morrigan`, `spr_h_goblin_touch_start_lilith`, `spr_h_goblin_head_loop_d1_alpha`, `spr_h_goblin_head_loop_d2_alpha`, `spr_h_goblin_body_loop_v1_alpha`, `spr_h_goblin_hand_loop_v1_alpha`, `spr_h_goblin_touch_loop_v1`, `spr_h_goblin_body_loop_v2_alpha`, `spr_h_goblin_hand_loop_v2_alpha`, `spr_h_goblin_touch_loop_v2`, `spr_h_goblin_pen_loop`, `spr_h_goblin_enter_loop`, `spr_h_goblin_body_loop_cow_alpha`, `spr_h_goblin_hand_loop_cow_alpha`, `spr_h_goblin_touch_loop_cow`, `spr_h_goblin_enter_loop_cow`, `spr_h_goblin_touch_loop_nyx`, `spr_h_goblin_enter_loop_nyx`, `spr_h_goblin_touch_loop_morrigan`, `spr_h_goblin_enter_loop_morrigan`, `spr_h_goblin_touch_loop_cat`, `spr_h_goblin_enter_loop_cat`, `spr_h_goblin_touch_loop_lilith`, `spr_h_goblin_enter_loop_lilith`, `spr_h_goblin_body_ej_alpha`, `spr_h_goblin_touch_ej`, `spr_h_goblin_body_ej_cow_alpha`, `spr_h_goblin_touch_ej_cow`, `spr_h_goblin_touch_ej_nyx`, `spr_h_goblin_touch_ej_morrigan`, `spr_h_goblin_touch_ej_cat`, `spr_h_goblin_touch_ej_lilith`, `spr_h_goblin_touch_start_anal_v1`, `spr_h_goblin_body_start_alpha_anal`, `spr_h_goblin_touch_start_anal_v2`, `spr_h_goblin_hand_start_alpha_anal`, `spr_h_goblin_pen_start_anal`, `spr_h_goblin_body_start_alpha_anal_cow`, `spr_h_goblin_touch_start_anal_cow`, `spr_h_goblin_touch_start_anal_nyx`, `spr_h_goblin_touch_start_anal_cat`, `spr_h_goblin_touch_start_anal_morrigan`, `spr_h_goblin_body_start_alpha_anal_lilith`, `spr_h_goblin_touch_start_anal_lilith`, `spr_h_goblin_head_loop_alpha_anal`, `spr_h_goblin_hand_loop_alpha_anal`, `spr_h_goblin_body_loop_alpha_anal`, `spr_h_goblin_pen_loop_anal`, `spr_h_goblin_enter_loop_anal`, `spr_h_goblin_touch_loop_anal`, `spr_h_goblin_body_loop_alpha_anal_cow`, `spr_h_goblin_touch_loop_anal_cow`, `spr_h_goblin_enter_loop_anal_cow`, `spr_h_goblin_touch_loop_anal_nyx`, `spr_h_goblin_enter_loop_anal_nyx`, `spr_h_goblin_touch_loop_anal_morrigan`, `spr_h_goblin_enter_loop_anal_morrigan`, `spr_h_goblin_touch_loop_anal_cat`, `spr_h_goblin_enter_loop_anal_cat`, `spr_h_goblin_body_loop_alpha_anal_lilith`, `spr_h_goblin_touch_loop_anal_lilith`, `spr_h_goblin_enter_loop_anal_lilith`, `spr_h_goblin_body_ej_alpha_anal`, `spr_h_goblin_body_ej_alpha_anal_cow`, `spr_h_goblin_body_ej_alpha_anal_lilith`, `spr_low_crate`, `spr_crate`, `spr_fence`, `spr_plank`, `spr_small_step_1`, `spr_small_step_2`, `spr_small_step_3`, `spr_bowl`
- **hobgoblin**: `spr_h_hobgoblin_body_start_v1_alpha`, `spr_h_hobgoblin_body_start_v2_alpha`, `spr_h_hobgoblin_body_start_v3_alpha`, `spr_h_hobgoblin_hand_start_d1_alpha`, `spr_h_hobgoblin_hand_start_d2_alpha`, `spr_h_hobgoblin_pen_start`, `spr_h_hobgoblin_hand_start_cow_alpha`, `spr_h_hobgoblin_body_start_cow_alpha`, `spr_h_hobgoblin_body_loop_v1_alpha`, `spr_h_hobgoblin_hand_loop_v1_alpha`, `spr_h_hobgoblin_hand_loop_v1_d1_alpha`, `spr_h_hobgoblin_body_loop_v2_alpha`, `spr_h_hobgoblin_hand_loop_v2_alpha`, `spr_h_hobgoblin_body_loop_v3_alpha`, `spr_h_hobgoblin_head_loop_alpha`, `spr_h_hobgoblin_pen_loop`, `spr_h_hobgoblin_touch_loop`, `spr_h_hobgoblin_enter_loop`, `spr_h_hobgoblin_body_loop_cow_alpha`, `spr_h_hobgoblin_touch_loop_cow`, `spr_h_hobgoblin_enter_loop_cow`, `spr_h_hobgoblin_touch_loop_nyx`, `spr_h_hobgoblin_enter_loop_nyx`, `spr_h_hobgoblin_touch_loop_cat`, `spr_h_hobgoblin_enter_loop_cat`, `spr_h_hobgoblin_touch_loop_morrigan`, `spr_h_hobgoblin_enter_loop_morrigan`, `spr_h_hobgoblin_enter_loop_lilith`, `spr_h_hobgoblin_body_ej_alpha`, `spr_h_hobgoblin_hand_ej_alpha`, `spr_h_hobgoblin_touch_loop_lilith`, `spr_h_hobgoblin_body_start_alpha_anal`, `spr_h_hobgoblin_hand_start_alpha_anal`, `spr_h_hobgoblin_pen_start_anal`, `spr_h_hobgoblin_head_loop_alpha_anal`, `spr_h_hobgoblin_hand_loop_alpha_anal`, `spr_h_hobgoblin_body_loop_alpha_anal`, `spr_h_hobgoblin_pen_loop_anal`, `spr_h_goblin_enter_loop_anal`, `spr_h_hobgoblin_touch_loop_anal`, `spr_h_hobgoblin_touch_loop_anal_cow`, `spr_h_hobgoblin_enter_loop_anal_cow`, `spr_h_hobgoblin_enter_loop_anal_lilith`, `spr_h_hobgoblin_touch_loop_anal_nyx`, `spr_h_hobgoblin_enter_loop_anal_nyx`, `spr_h_hobgoblin_touch_loop_anal_cat`, `spr_h_hobgoblin_enter_loop_anal_cat`, `spr_h_hobgoblin_touch_loop_anal_morrigan`, `spr_h_hobgoblin_enter_loop_anal_morrigan`
- **ogre**: `spr_h_ogre_body_start`, `spr_h_ogre_body_start_v3`, `spr_h_ogre_body_start_cow`, `spr_h_ogre_body_loop`, `spr_h_ogre_body_loop_v3`, `spr_h_ogre_body_loop_cow`, `spr_h_ogre_body_loop_lilith`

---

## Appendix B. Troubleshooting

**In short:** when something does not work, search `gnx_debug.txt` ([3.5](#35-the-log-file-gnx_debugtxt)) for the messages below. They are quoted exactly; `<...>` parts change.

### B.1 How to read the log quickly

1. **Search for `ERROR`.** Most of these lines stop a whole mod or file from loading, so fix them first; they also appear in the message box after loading. A line that names a `Cell '<name>'`, `Prop '<folder>.<id>'`, `Class '<name>'` or `Sprite '<key>'` (new in 1.5) is about one value: it says what GNX used instead, and the rest loads.
2. **Check for `[GNX] loading: <name> v<version>`** for your mod: the manifest was found and the version check passed.
3. **Search for `WARN`.** The mod loads, but a reference, sprite or script is missing; this explains most "invisible part" and "class not allowed" problems.
4. **Search for `FAIL`.** These are the self-checks after loading (`[GNX-TEST]`); one that names your cell (`h=<N>`) or class ID points to a content problem.
5. **For drawing problems, turn on VERBOSE** (settings window → DEBUG → GNX DEBUG → VERBOSE). Lines such as `[GNX] class_spr h=<N> ...` then show which sprite set each cell picks. The switch is not saved.

### B.2 Log messages

Rows whose meaning starts with "Information" (such as `override (merge)` and `patched h=`) are not mistakes; you can skip them.

| Message | What it means | What to do |
|---|---|---|
| `[GNX] mods/ folder not found, no mods loaded` | No `GNX_mods` folder where GNX looked. | Create it in the game folder; `[GNX] mods_root=<path>` shows the exact place. |
| `[GNX-WARN] folder '<name>' has no manifest.json, skipped` | No `manifest.json` directly inside a folder in `GNX_mods`. | Move a nested mod up one level, or add a manifest. |
| `[GNX] ERROR: Mod '<folder>': manifest.json invalid (<message>)` | The manifest is not valid JSON. | Validate it: commas, quotes, comments, a comma after the last item. |
| `[GNX] ERROR: Mod '<folder>': incompatible with game version 1.40 (compatible: <list>)` | `compatible_game_versions` is missing or has none of `"1.38"`, `"1.39"`, `"1.40"`; the mod is not loaded. | Use `["1.40"]` ([4.2](#42-the-version-check)). |
| `[GNX] ERROR: Mod '<folder>': cells file '<path>' not found` | A listed file does not exist. Same wording for `classes`, `quests`, `props` and `sounds`; for tools `[GNX] ERROR: Mod '<folder>': <path> not found`. | Fix the path; it is relative to the mod folder, and case may matter. |
| `[GNX] ERROR: Mod '<folder>': <path> invalid (<message>)` | A data file is not valid JSON; the whole file is skipped. | Validate the file. |
| `[GNX] ERROR: Mod '<folder>': <path> is not a JSON array` | classes.json must be a list `[ ... ]`. | Wrap the classes in `[` and `]`. |
| `[GNX-WARN] mod '<folder>': <file> exists but is not declared in manifest.json` | The file is not loaded. | Add its key to the manifest ([4.4](#44-data-file-keys)). |
| `[GNX] WARN <key>: no strip/path/frames/folder, returning fallback` | A sprite entry has no source key (for example a `mode` key or a misspelled name); nothing is drawn. | Use `strip`, `frames`, `path`, `folder` or `from_game` ([5.2](#52-where-gnx-takes-the-image-from)). |
| `[GNX] <key>: strip frames=<N> idx=-1` | The strip PNG could not be loaded, usually a wrong path or file name. | Check the path and name, including case. |
| `[GNX-WARN] <key>: folder '<path>' has no .png frames, returning fallback` | The `folder` sprite's folder is empty or missing. | Check the folder path ([5.2](#52-where-gnx-takes-the-image-from)). |
| `[GNX-WARN] <key>: from_game '<name>' is not a game sprite, returning fallback` | The `from_game` name does not exist. | Fix the sprite name. |
| `[GNX-WARN] <key>: origin_from '<name>' is not a game sprite - using xorig/yorig` | The `origin_from` sprite does not exist; the sprite loads with `xorig` / `yorig`. | Fix the name or remove `origin_from`. |
| `[GNX] ERROR: Cell '<name>': the <phase> has <N> frames but <monsters> have no <phase> strips in mon_spr (the vanilla ones have <M>)` | The cell has its own frame counts ([22.5](#225-the-frame-rule-for-every-mod-cell)) and a monster type that can enter has no strips made for them. | Add that monster's `mon_spr` strips with the right count, or limit `mon_types` to the monsters you drew. |
| `[GNX-FRAMES] <name>: <N> strip(s) do not match the frame counts, see the mod errors` | Summary of the line above for one cell. | Fix each strip the errors name. |
| `[GNX] ERROR: Cell '<name>': unknown intermission '<key>' (known: idle_start, start_loop, loop_ej, ej_birth, ej_end); ignored` | A misspelled intermission name ([23](#23-intermissions)). | Use one of the four names, or `ej_end` with independent places. |
| `[GNX-ATLAS] INVALID: mod=<mod> entry=<name>: frame <N> is on page <P>, which did not load; not used` | An atlas entry points into a page PNG that is missing or failed to load; the class falls back to the vanilla sprite there. | Check that every `atlas_<N>.png` listed in `uv.json` is in the mod ([§20](#20-atlas-packing)). |
| `[GNX] ERROR: Mod '<folder>': script '<name>' does not exist in this game or GNX version (misspelled, or from a newer GNX?); the cell skips that step` (also `a cell script is <value>, not a script name; the cell skips that step`) | A cell script name (`scr_h`, `scr_idle` …) does not exist, or is not text (1.5.3). The cell skips that step. GNX 1.5.2 and older wrote `[GNX] WARNING: script not found: <name>`, and the game stopped with "Trying to execute non-existing script" when a scene reached it. | Copy the name exactly ([§9](#9-the-physical-block-how-a-cell-behaves)). A script of a newer GNX needs that version: set `min_gnx_version` ([4.2](#42-the-version-check)). |
| `[GNX] class_id <N> override (merge)` | Information: your override was merged into class `<N>`; without `(merge)`, a new class was created at that ID. | Nothing, if intended ([§12](#12-patching-vanilla-cells-and-classes)). |
| `[GNX] class_id <N> hash collision (probe failed)  - skipped` | No free class ID was found; practically never happens. | Report it with your log. |
| `[GNX] patched h=<N> by mod=<folder>` | Information: an existing `h_type` changed that cell instead of creating one. | For a new cell, remove `h_type` ([3.4](#34-duplicate-ids)). |
| `[GNX-WARN] mod '<folder>' patches vanilla cell h=<N> (h_type 1-42 are vanilla). Remove 'h_type' from cells.json to auto-assign a unique ID.` | The same, for a vanilla cell. | Keep it if intended, otherwise remove `h_type` ([§12](#12-patching-vanilla-cells-and-classes)). |
| `[GNX-WARN] cell h=<N> required_class ref '<ref>' not found. Check: folder name + class name must match exactly (case-sensitive).` | A `required_class` text reference matches no loaded class. | Check folder, dot and class `name` letter by letter, that the class's mod is installed and on, and that numeric IDs have no quotes. |
| `[GNX-WARN] by_class '<ref>' not found. Check: folder name + class name must match exactly (case-sensitive).` | A fixed-mode `by_class` key matches no loaded class. | As for `required_class`. |
| `[GNX] ERROR: Mod '<folder>': cell '<name>' has no category ... - cell skipped` (also `has no physical block` and `physical is missing: <keys>`) | A new cell is incomplete and was not registered. | Add the missing keys ([9.1](#91-required-keys)). |
| `[GNX-WARN] Mod '<folder>' class <id>: <n> sprite(s) missing or not loadable, using the vanilla peasant's instead` | Clothing or naked map sprites could not be loaded; the Peasant's (for an override, the old class's) are drawn. | Check the sprite paths and file names. |
| `[GNX-WARN] skipped drawing a sprite that does not exist (<value>), probably a missing mod file` | A sprite that was never loaded was to be drawn; nothing is drawn. | Look for a missing PNG or a misspelled `gnx:` key. |
| `[GNX] ERROR: Mod '<folder>' needs '<mod>' (not installed); not loaded` | A mod in `requires` is missing. | Install it or remove it from `requires`. |
| `[GNX] ERROR: Mod '<folder>' also declares map '<map>' (already owned by '<other>'); its map_info and map_start are ignored` | Two mods declare `map_info` (or its old name `map_button`) or `map_start` for the same map. | Keep them in one mod only ([§21](#21-multi-map-travel)). |
| `[GNX] ERROR: Mod '<folder>': map_info.no_capture entry <n> needs "stage" 0-4 and "level" 0-2; ignored` | A `no_capture` entry with a missing or out-of-range stage or level ([21.2](#212-map_info)). | Fix the entry; the others still apply. |
| `[GNX-WARN] class_map h=<N> unresolved ref: <ref>` | A `class_map` class name was not found after all mods loaded. | Check the spelling. |
| `[GNX] raid_spawn skipped level=0 class=<N> stage=<S>` | `"level": 0` of vanilla stages 0–3: mods cannot add enemies to their first level. | Use level 1 or 2 for vanilla stages 0–3; mod stages and the Tower accept level 0 ([§13](#13-raid-spawns-and-the-trade-shop), [27.3](#273-naming-stages)). |
| `[GNX] portrait '<folder>.<key>': file not found (<path>)` | A quest portrait is missing. | Portraits are read from `<mod>/portraits/`. |
| `[GNX-SOUND] file not found: <path>` | A sound file is missing. | Sounds are read from `<mod>/sounds/` ([§18](#18-sounds-soundsjson)). |
| `[GNX-WARN] tool class ref '<ref>' not found (mod=<folder>)` | A tool button refers to an unknown class (also `tool cell ref`). | Check the reference ([§17](#17-tools-toolsjson)). |
| `[GNX-WARN] unlock: cell h=<N> is not in any build category - skipped` | The cell is in no build menu, usually because of a misspelled `category`. | Use a category from [§8](#8-cells-cellsjson). |
| `[GNX-SANITIZE] orphaned unit class=<N> -> fresh peasant (slot=<N>)` | A save holds a captive of a class that no longer exists; she became a new peasant. | Usually a renamed folder or class, or a removed mod ([3.4](#34-duplicate-ids)). |
| `[GNX-SANITIZE] orphaned cell h=<N> -> rebuild as h=<N>` | A save holds a cell type that no longer exists; it was rebuilt as a vanilla cell. | Same causes. |
| `[GNX-TEST] FAIL  T16 mod class entries invalid: <ids>` | These mod classes have neither `clothing_standard` nor `clothing_giant`. | Add a clothing map ([§7](#7-clothing-maps-how-a-class-looks-in-each-cell)). |
| `[GNX-TEST] FAIL  T84 bad required_class: h<N>[<i>]` | Entry `<i>` of cell `<N>`'s `required_class` (a single value: `h<N>`) is still unresolved text. | See the `required_class ref ... not found` warning above it. |
| `[GNX-TEST] FAIL  DROUTE h=<N> FIXED_MISSING_PHASE` | A fixed-mode cell lacks `phase_1` or `phase_2`. | Add both ([§10](#10-cell-sprites-human_spr-and-monster_art)). |
| `[GNX-TEST] FAIL  DROUTE h=<N> c=<class> CLASS_MAP_NO_MATCH` | A `class_map` cell has no `default` and does not list this class. | Add a `default` or list the class ([§10](#10-cell-sprites-human_spr-and-monster_art)). |
| `[GNX] ERROR: Mod '<folder>': cell '<name>' has h_type <value>, not a number; it gets its own id, as without h_type` | `h_type` is text that is no number (GNX 1.5.2). | Write the number without quotes, or leave `h_type` out ([8.3](#83-h_type-the-cells-id)). |
| `[GNX] ERROR: Mod '<folder>': cell '<name>' has h_type <value>, not a whole number of 0 or more; it gets its own id, as without h_type` | `h_type` is negative or a fraction (GNX 1.5.2). | Use a whole number, 100 or higher ([8.3](#83-h_type-the-cells-id)). |
| `[GNX] ERROR: Cell '<name>': <key> must be <range> (<value>); <value> is used` (also `Prop '<folder>.<id>'`, `Class '<name>'`, `Sprite '<key>'`) | A value is out of range, of the wrong kind or misspelled. GNX used the value at the end; the rest loads. | Fix the named key ([19.2](#192-prop-fields), [§22](#22-scene-timing-frame-counts-start-ej-and-loop-strips) to [§24](#24-underground-cells)). |
| `[GNX] ERROR: Cell '<name>': strip '<key>' (<where>) has <n> frames, it needs <m> per row` | A cell strip is shorter than its phase. | Give it the phase's frame count, or loop it if it is a captive strip ([22.5](#225-the-frame-rule-for-every-mod-cell)). |
| `[GNX-FRAMES] <cell>: strip '<key>' (<where>) has <n> frames, the phase uses <m> per row; the last <k> are not shown` | Information: a strip has frames left over after its last full row. | Nothing, if the strip is shared on purpose ([22.5](#225-the-frame-rule-for-every-mod-cell)). |
| `[GNX-FRAMES] <cell>: frames per phase (start, idle, loop, ej, birth) = <counts>` | Information: the counts a cell with `frames` plays. | Nothing ([22.1](#221-physicalframes)). |
| `[GNX-WARN] cell '<name>' of mod '<folder>': mon_placements has <n> places, max_mon_num is <m>; ...` | The placement list did not match `max_mon_num` and was cut or filled. | Give one placement per monster ([11.1](#111-mon_placements)). |
| `[GNX-WARN] cell <N> has no spawn_info: no gold or mood at the end of its scenes` | A cell with a scene has no payout. | Add `spawn_info` ([8.6](#86-spawn_info-gold-and-mood)). |
| `[GNX-WARN] class <id> has no birth_class: newborns are monster class 0` | A mod class gives children without a troop choice. | Add `birth_class` ([14.2](#142-birth_class-which-troop-the-child-joins)). |
| `[GNX-WARN] class <id> birth_classes: <problem> (entries are monster classes 0-3); now <list>` | `birth_classes` was not four numbers 0–3 and was repaired. | Use `birth_class` ([14.3](#143-birth_classes-old-format)). |
| `[GNX-WARN] mod '<folder>': sprites.wall_2 works only for mod cells, not vanilla cell h=<N>; ignored` | A patch gave a vanilla cell a second wall. | Remove `wall_2` from the patch ([8.7](#87-sprites-and-the-wall-key)). |
| `[GNX-UG] spr_<file> is not in the game: put <file>.png into GNX_assets ...` | A GNX graphic of the underground cell is missing; that part is not drawn. | Reinstall GNX with its `GNX_assets` ([24.1](#241-what-gnx-fills-in)). |
| `[GNX-UG] mod '<folder>': underground cell '<name>' has no sq_x / sp_x - no squirt, drips or splash; ...` | The cell's effects are off. | Set `sq_x`, `sq_y`, `sp_x`, `sp_y` ([24.7](#247-effects-transfer-and-the-frog-shrine)). |
| `[GNX-UG] <cell>: no milk_spr - milk items come in, but no milk is drawn` | An underground cell milks without a milk overlay. | Add `milk_spr` ([24.5](#245-milking-milk_spr)). |
| `[GNX-UG] the floor band is <h> px tall, a floor with <n> px extra needs <m> px ...` | The floor band image is too short. | Make `band_spr` taller ([24.2](#242-below-the-floor-line)). |
| `[GNX-WARN] prop '<folder>.<id>': number <N> is taken by '<other>', it gets <M> ...` | Two prop names give the same number; this one's number depends on the load order. | Refer to the prop by name ([19.5](#195-prop-ids)). |
| `[GNX] ERROR: prop '<name>' is not a prop of any loaded mod ...` | A tool action or quest reward names a prop that is not loaded; it does nothing. | Check the name `<folder>.<id>` ([19.5](#195-prop-ids)). |
| `[GNX-WARN] load: prop type <N> ('<name>') is not registered (mod missing?); kept aside with the save, back when its mod is` | A placed prop's mod is not loaded; the prop waits in the save. | Switch the mod back on ([19.12](#1912-props-in-saves)). |
| `[GNX-PERF] ring glows: <n> baked, ~<KB> KB estimated RGBA, <ms> ms, <n> left out over budget` | Information: the ring glows drawn at loading. | If glows were left out, use fewer sizes ([19.9](#199-glows)). |
| `[GNX-ATLAS] INVALID: mod=<folder> entry=<name>: <reason>; not used` | An atlas entry cannot be drawn; its strip PNG is used instead. | Re-run the packer ([20.4](#204-how-gnx-uses-the-atlas)). |
| `[GNX] ERROR: Cell '<name>': scr_slot_h_gnx_places runs the whole scene, so it must be the only entry of scr_h; the other entries are left out` (also `needs max_mon_num 1 or more; the cell gets no monsters`) | Other scene scripts were listed next to the independent places script (they are not run), or the cell has no room for a monster. | Use `"scr_h": ["scr_slot_h_gnx_places"]` and `max_mon_num` 1 or more ([11.5](#115-independent-places)). |
| `[MON:<id>] CALLED OFF from h_type=<N> place=<n> ...` (VERBOSE) | Information: a monster on its way was called off when the scene ended. | Nothing ([11.4](#114-how-a-scene-runs-with-several-monsters)). |
| `[GNX-WARN] cell '<name>': its ej has <n> frames, numbered 0-<n-1> (Aseprite 1-<n>), so these key frames were moved: <key> <old> -> <new>; ...` | `ej_start`, `ej_hold` or `ej_return` does not fit the ejaculation strip and was moved into it (1.5.1). | Count the frames from 0: the last frame of an 8-frame strip is 7 ([ej_return](#ej_return-and-the-ejaculation-key-frames)). |
| `[GNX] ERROR: Cell '<name>': intermission ej_end has <n> frames, but the <monsters> of place <p> have no ej_end, ej or loop strips (<why>), so they use the vanilla ej sheets (5 frames)` | Those monsters would play `ej_end` with the 5-frame vanilla sheets (1.5.1). | Give them `ej_end`, `ej` or `loop` strips, or give `ej_end` 5 frames ([Independent places](#independent-places-intermissions-ej_end-join_skip-and-speed)). |
| `[GNX] ERROR: Cell '<name>': physical.speed works only with scr_slot_h_gnx_places and underground scenes; ignored` (also `physical.join_skip works only with scr_slot_h_gnx_places (independent places); ignored` and the same for `intermissions.ej_end`) | The key does nothing in this cell (1.5.1). | Remove it, or use independent places ([11.5](#115-independent-places)). |
| `[GNX] ERROR: Mod '<folder>': underground cell '<name>', <cell / class '<key>' / default>: <problem>` | A declared `milk_spr` or `infant_spr` cannot load (1.5.1). | Fix the named strip, or leave the key out ([Underground cells](#underground-cells-milk-and-newborn-per-class)). |
| `[GNX] ERROR: Mod '<folder>': not loaded - an underground cell declares milk or newborn strips that cannot load (see the errors above)` | Because of the lines above, the whole mod is not loaded (1.5.1). | Fix every strip named above. |
| `[GNX-SAVES] <file> cannot be shown on the load page: <reason>; the slot shows as empty, the file is kept` | The save is broken or incomplete; the game goes on (1.5.1). | Load another save; keep the file if you want to repair it ([Other fixes](#other-fixes)). |
| `[GNX] ERROR: Mod '<folder>': quest condition <type> has no h_type or category, so it never matches` | A `cell_built`, `cell_occupied` or `cell_count` condition with neither the cell's `h_type` nor a `category` (1.5.1). | Add `h_type`: a number or `"<folder>.<cell name>"`, or a `category` (`QUESTS_SCHEMA.md`). |
| `[GNX] ERROR: Mod '<folder>': quest event '<folder>.<event>' has no completion condition, so it never completes` | A `"type": "quest"` event without a `completion` object (1.5.1). | Add `completion` ([Quests](#quests-build_count), `QUESTS_SCHEMA.md`). |
| `[GNX] ERROR: Mod '<folder>': event '<folder>.<event>' has no type ("notification" or "quest"); event left out` | An event without `"type"`, or with a `type` that is not text (1.5.3). | Add `"type": "notification"` or `"type": "quest"` (`QUESTS_SCHEMA.md`). |
| `[GNX] ERROR: Mod '<folder>': quest event '<folder>.<event>' has no quest_text; the quest log shows its name instead` | A `"type": "quest"` event without `quest_text` (1.5.3). | Add `quest_text` (`QUESTS_SCHEMA.md`). |
| `[GNX] ERROR: Mod '<folder>': event '<folder>.<event>': completion_hook must be a text such as "cell_built", not <value>; "frame" is used` | `completion_hook` is an object or a number (1.5.1). | Write it as text: `"completion_hook": "cell_built"`. |
| `[GNX] ERROR: Mod '<folder>': a condition is <value>, not an object like {"type": "state_equals", ...}; it never matches` (also `a condition has no "type"; it never matches`) | A condition in a quest, trigger, raid spawn, cage escape, tower boss or map unlock is not an object, or has no `type` (1.5.1). | Write it as an object with `type`, for example `{"type": "state_equals", "key": "stage", "value": 1}`. |
| `[GNX] ERROR: Mod '<folder>': '<type>' is not a condition type (see QUESTS_SCHEMA.md); it never matches` | A misspelled or unknown condition `type` (1.5.3). | Use a type from `QUESTS_SCHEMA.md`. |
| `[GNX] ERROR: Mod '<folder>': condition <type> has no "<key>"; it never matches` | A condition without a key its type needs, for example `stage_cleared` without `min_level` (1.5.3). | Add the key (`QUESTS_SCHEMA.md`). |
| `[GNX] ERROR: Mod '<folder>': map_info.unlock is <value>, not a condition object or a list of them; the map stays hidden` | `unlock` is text, a number, true/false or `null` (1.5.1). | Write a condition object or a list of them ([21.2](#212-map_info)). |
| `[GNX] ERROR: Cell '<name>' monster_art.<monster>.<phase>: <phase> needs a body` (also `... unknown part`, `... unknown variant`, `... mixes fill and variants`, `... sprite not found`) | A phase block of a cell's `monster_art` is wrong (1.5.2). | Check [10.9](#109-monster_art-reference); every `start` and `loop` needs a `body`. |
| `[GNX] ERROR: Cell <h_type> monster_art.<monster>: not drawn on this cell` | The vanilla cell sets that monster's sprites itself, or never calls it (1.5.2). | See the list in [10.10](#1010-anal-scenes-places-vanilla-cells-and-where-art-is-not-drawn); use class or global `monster_art` ([16.7](#167-monster_art-by-class-and-for-all-monsters)) there. |
| `[GNX] ERROR: Cell <h_type> monster_art.<monster>.<phase>.<part>: has <N> frames, one row here is <M>` | Art on a vanilla cell must be exactly one row: 2 frames for `start`, 5 for the others (1.5.2). | [10.10](#1010-anal-scenes-places-vanilla-cells-and-where-art-is-not-drawn). |
| `[GNX] ERROR: class '<name>' monster_art.<monster>...: no address <address>` | The address is not in the list (1.5.2). | Take it from [16.9](#169-address-list); `goblin.standard` has `leg_1`, not `leg_0`. |
| `[GNX] ERROR: ... art for <sprite> has <N> frames, the game sprite <M>` | A swap must have the frame count of the sprite it replaces (1.5.2). | Match the count; size and origin are not checked, so keep the layout too ([16.7](#167-monster_art-by-class-and-for-all-monsters)). |
| `[GNX] ERROR: ... at another size xorig and yorig are required` | `world` art with a size other than the game sprite's has no origin (1.5.2). | Give both `xorig` and `yorig` ([16.8](#168-world-art-how-monsters-stand-walk-and-carry)). |
| `[GNX] ERROR: Mod '<folder>' monsters.json: '<name>': <problem>; left out` | An entry of `monsters.json` was refused: not an object, a game monster's name, a bad name (`a-z`, `0-9`, `_`), a reserved name (`hob`, `ogr`, `pN`, `<name>_pN`), a name another mod declared first, no `like`, a `like` that is not goblin, hobgoblin or ogre, an unknown key (the message lists the known ones), or a bad `food`, `stat` or `speed`. | Fix the entry ([28.2](#282-keys), [28.3](#283-names-numbers-and-saves)). |
| `[GNX] ERROR: Mod '<folder>' monsters.json: '<name>': range must be 4 lists ...` (also `skills must be 4 skill ids 0-15`, `mood_shift_x must be a number`, `<key>: shift_x must be a number`) | One key of the entry is wrong and is ignored; the type still loads. | Fix the key ([28.2](#282-keys)). |
| `[GNX-WARN] monsters.json '<name>' <key>: sprite not loaded, <like> art used` (also `heads: needs 4 frames (one per class), like's heads used`) | A sprite of the type could not load, or `heads` has fewer than 4 frames; the like's art is used. | Check the path ([5.2](#52-where-gnx-takes-the-image-from)); give `heads` 4 frames ([28.4](#284-art-what-is-drawn-when)). |
| `[GNX-INFO] monsters.json '<name>' raid_cat_spacing: ignored since GNX 1.5.3 (raid categories page by 4)` | Information: the key is accepted and does nothing. | Remove it, or leave it ([28.9](#289-keys-of-older-builds)). |
| `[GNX] monster type '<name>' = <n> (like <like>) from <folder>` | Information: the type was added, with its number of this start. | Nothing. |
| `[GNX] ERROR: Cell '<name>': mon_types entry <value> is no monster (0-3 or a type name); left out` | A number from 4 up, or other text, in `mon_types` or `mon_placements`. | Write the type's name ([28.3](#283-names-numbers-and-saves)). |
| `[GNX-WARN] <where>: monster type '<name>' is not installed; left out` | A cell names a type that no installed mod declares (yet). | Install the mod that declares it, or fix the name; a map mod's type is taken when that map loads ([28.6](#286-maps-and-village)). |
| `[GNX] ERROR: Class '<name>' (mod <folder>): preg_mon_type_override must be 0-3 (goblin, hobgoblin, tentacle, ogre) or a monster type name, not <value>; ignored` | A number from 4 up, or a value that is neither a number nor a name. | Write 0-3 or the type's name ([14.1](#141-pregnancy-preg_c_override-and-preg_mon_type_override)). |
| `[GNX-WARN] class <name>: preg_mon_type_override '<name>' is not installed, <what is used instead>` (also `class <name>: birth_class.<name>, birth_spr.<key>.<name>: no installed mod declares that monster type yet; kept by name, it takes effect once a mod adds the type`) | A class names a type no mod declares yet. The name is kept. | Install the mod that declares it ([28.5](#285-where-a-type-name-works)). |
| `[GNX] ERROR: <cell or class> monster_art: unknown monster '<name>'` | `monster_art` names something that is not a monster. In class and manifest scope a custom type's name is not accepted. | Use `goblin`, `hobgoblin` or `ogre` there, or a cell's `monster_art` for a custom type ([28.5](#285-where-a-type-name-works)). |
| `[GNX-WARN] mod '<folder>' sounds.json ambience.species: '<name>' is not a monster type any installed mod declares (ignored)` (also `voice by_mon_type: '<name>' ...`) | A sound key names an unknown custom type. | Fix the name, or install the mod that declares the type ([28.5](#285-where-a-type-name-works)). |
| `[GNX-WARN] travel: monster type '<name>' not on this map, its troops arrive as <like>` | Troops of a custom type were carried to a map where its mod does not load. | Nothing; the TROOPS tab only offers types the map has ([28.6](#286-maps-and-village)). |
| `[GNX] load: monster type '<name>' not installed: <n> monster(s) taken off the board, ...; its counts stay in the save` (also `was <n>, is now <m>`) | Information: a save holds a type whose mod is off, or numbered otherwise. Nothing is lost. | Switch the mod back on ([28.8](#288-if-the-mod-is-removed)). |


### B.3 Common mistakes

- **ID numbers in quotes:** `"h_type": "24680"` or `"required_class": "11"` is text; write numbers without quotes ([1.3](#13-json-in-two-minutes)). GNX 1.5.2 reads a quoted `h_type` number; GNX 1.5.1 stops the game on it.
- **Wrong case or spelling in references:** `"my_mod.witch"` does not find `Witch`, and the folder part must match exactly too.
- **A needed mod is switched off:** check the MODS menu and list needed mods in `requires` ([4.5](#45-requires-and-the-mods-menu)).
- **Manifest one folder too deep:** `GNX_mods/my_mod/my_mod/manifest.json` is not found.
- **Wrong game version:** `compatible_game_versions` needs `"1.38"`, `"1.39"` or `"1.40"` as text.
- **`mode` in a sprite entry:** there is no such key; use the source keys of [5.2](#52-where-gnx-takes-the-image-from).
- **Wrong frame counts:** `frames` must match the strip; normal classes need 3 skin tones in every body strip and 6 hand frames ([5.6](#56-frame-counts)).
- **`class_id` without `"override": true`:** ignored; the class gets a hash ID ([§6](#6-classes-classesjson)).
- **An explicit `h_type` that already exists:** the entry patches that cell. Leave `h_type` out for new cells, or use 100 or higher: below 100, custom monster sprites miss vanilla captives and `mon_positions` does not change the strip rows ([§8](#8-cells-cellsjson)).
- **Misspelled `category`:** the cell appears in no build menu, with no warning at load time ([§8](#8-cells-cellsjson)).
- **Missing phases:** fixed-mode cells need `phase_1` and `phase_2`, plus `phase_0` for a big cell starting with `scr_slot_h_big_start` ([§10](#10-cell-sprites-human_spr-and-monster_art)).
- **Missing monster sprites:** without `monster_art` (or the old `mon_spr` / `mon_spr_hob` / `mon_spr_ogr`) for a monster type, vanilla sprites (usually the wall-cell pose) are drawn ([§10](#10-cell-sprites-human_spr-and-monster_art)).
- **`monster_art` without `min_gnx_version`:** GNX 1.5.0 and older load the mod and ignore the art; a mod cell with only `monster_art` shows vanilla monsters there ([4.2](#42-the-version-check)).
- **A class swap that changes more than you meant:** an address swaps the sprite everywhere the game draws it, `ej` and the intermissions included ([16.7](#167-monster_art-by-class-and-for-all-monsters)).
- **No troop choice for offspring:** a mod class without `birth_class` and `birth_classes` gives children of troop type 0 ([§14](#14-pregnancy-and-birth)).
- **Too short BIRTH 2 strip:** `birth_2` needs 6 frames per skin (18 for a normal class), although the last frame of each block is never shown ([14.4](#144-birth_spr-birth-animations)).
- **Raid weights too high:** vanilla weights are 12–65 per pool, the default 10; 100–200 puts your class in almost every encounter ([§13](#13-raid-spawns-and-the-trade-shop)).
- **Stage numbers mixed up:** 1 is Mountain, 2 is Forest ([A.3](#a3-raid-stages)).
- **`fap_mul` / `bap_mul` as income:** they set enemy strength in raids, not income ([§13](#13-raid-spawns-and-the-trade-shop)).
- **Quest triggers firing again and again:** a trigger fires whenever its hook runs and its conditions pass; guard it with a state key. `increment_state` does not exist ([QUESTS_SCHEMA.md](QUESTS_SCHEMA.md)).
- **Map mod for players still on GNX 1.4.8:** 1.4.8 reads only the old name `map_button`; with `map_info` alone the map gets no travel entry there ([§21](#21-multi-map-travel)).
- **Renaming after release:** a renamed folder, class or cell changes hash IDs and breaks saves ([3.4](#34-duplicate-ids)).
- **`0` instead of `-1`:** in a sprite field `0` is a real game sprite ([1.4](#14-what--1-means)).
- **A prop that should stand still now animates:** since 1.5 multi-frame props loop; add `"speed": 0` ([19.7](#197-animation)).
- **Prop numbers in tools and quests:** write the prop's name; a number can change when two prop names collide ([19.5](#195-prop-ids)).
- **Cell strips with the wrong frame count:** every strip needs the frame count of its phase; read the `Cell '<name>': strip '<key>' ...` errors ([22.5](#225-the-frame-rule-for-every-mod-cell)).
- **Parts of an underground cell missing:** the GNX graphics are not in `GNX_assets`, or the cell's own walls or band are missing ([24.1](#241-what-gnx-fills-in)).

---

## Appendix C. Old monster keys

The keys `mon_spr`, `mon_spr_hob`, `mon_spr_ogr` and the placement keys (`mon_spr_p0` to `mon_spr_ogr_p2`, [11.2](#112-per-placement-sprite-keys)) give the monsters of one cell their sprites. They are the way mods were written before GNX 1.5.2, they keep working in every later version, and a cell can carry them together with `monster_art` ([10.8](#108-monster_art-monster-sprites-in-a-cell)), which wins when it has art for the monster. The old class keys are in [16.4](#164-mon_spr_overrides-how-it-works) to [16.6](#166-override-keys-that-gnx-reads-but-does-not-apply) and [16.11](#1611-mon_sprite_swap-replacing-monster-sprites-by-name-old-key). The text below is the reference for the cell keys as it was in 1.5.1.

### C.1 mon_spr: monster sprites

`mon_spr` replaces the goblin sprites in this cell, `mon_spr_hob` the hobgoblin's and `mon_spr_ogr` the ogre's, all with the same structure. This example gives the ALTAR its own goblin and hobgoblin:

```json
{
  "mon_types": [0, 1],
  "mon_spr": {
    "start": {
      "body": {
        "leg_1": { "alpha": "gnx:gob_altar_start_v1", "line": "gnx:gob_altar_start_v1_line" },
        "leg_2": { "alpha": "gnx:gob_altar_start_v2", "line": "gnx:gob_altar_start_v2_line" },
        "leg_any": { "alpha": "gnx:gob_altar_start_v1", "line": "gnx:gob_altar_start_v1_line" }
      },
      "hand": { "alpha": "gnx:gob_altar_start_hand", "line": "gnx:gob_altar_start_hand_line" },
      "pen": "gnx:gob_altar_start_pen",
      "touch": "gnx:gob_altar_start_touch",
      "hand_xscale": "random"
    },
    "loop": {
      "head": [
        { "alpha": "gnx:gob_altar_head_a", "line": "gnx:gob_altar_head_a_line" },
        { "alpha": "gnx:gob_altar_head_b", "line": "gnx:gob_altar_head_b_line" }
      ],
      "body": {
        "leg_any": { "alpha": "gnx:gob_altar_loop", "line": "gnx:gob_altar_loop_line" },
        "cow": { "alpha": "gnx:gob_altar_loop_cow", "line": "gnx:gob_altar_loop_cow_line" }
      },
      "hand": {
        "leg_any": { "alpha": "gnx:gob_altar_loop_hand", "line": "gnx:gob_altar_loop_hand_line" }
      },
      "pen": "gnx:gob_altar_loop_pen",
      "touch": { "default": "gnx:gob_altar_loop_touch", "cow": "gnx:gob_altar_loop_touch_cow" },
      "enter": "gnx:gob_altar_loop_enter"
    },
    "ej": {
      "body": {
        "leg_any": { "alpha": "gnx:gob_altar_ej", "line": "gnx:gob_altar_ej_line" }
      }
    }
  },
  "mon_spr_hob": {
    "start": {
      "body": {
        "leg_any": { "alpha": "gnx:hob_altar_start", "line": "gnx:hob_altar_start_line" }
      }
    },
    "loop": {
      "body": {
        "leg_any": { "alpha": "gnx:hob_altar_loop", "line": "gnx:hob_altar_loop_line" }
      },
      "pen": "gnx:hob_altar_loop_pen"
    }
  }
}
```

(Every `gnx:` key also needs an entry in the cell's `sprites`, as in [8.1](#81-minimal-example-the-altar-cell).)

**What this example does**

- `"mon_types": [0, 1]`: goblins and hobgoblins come, and both may use this cell's sprites.
- `start`: the body depends on the captive's leg variant (`leg_1`, `leg_2`, otherwise `leg_any`); the hand is one fill + line pair; `pen` and `touch` are single sprites; `"hand_xscale": "random"` mirrors the goblin's hand at random each time.
- `loop` (both loops): one of two heads is picked at random each time the loop sprites are set. The vanilla Cow class gets the `cow` body and touch overlay. `enter` is the penetration overlay.
- `ej` replaces only the body during ejaculation; every other part comes from `loop`.
- `mon_spr_hob` has no head, hand, touch or enter, so those parts are not drawn for the hobgoblin.

### C.2 mon_spr reference

**Phase blocks**

| Block | Used during | Keys it reads |
|-------|-------------|---------------|
| `start` | the start step | `body`, `hand`, `pen`, `touch`, `hand_xscale` |
| `loop` | slow and fast loop; fallback for `ej` | `head`, `body`, `hand`, `pen`, `touch`, `enter` |
| `ej` | ejaculation | as `loop`; each missing part uses `loop` |
| `idle_start`, `start_loop`, `loop_ej`, `ej_birth` | the intermissions ([§23](#23-intermissions)) | as `loop`; without the block the strips of the next phase |
| `ej_end` | after a monster's ejaculation, in cells with independent places ([Independent places](#independent-places-intermissions-ej_end-join_skip-and-speed)) | as `loop`; without the block the `ej` strips, else the `loop` strips |

**Part keys**

| Key | What it is | Format |
|-----|------------|--------|
| `body` | The monster's body. Required in practice: no body = vanilla sprites ([C.3](#c3-when-gnx-uses-vanilla-monster-sprites)). | object of variants (below) |
| `hand` in `start` | The monster's hand. | one pair or one sprite, no variants |
| `hand` in `loop`/`ej` | The monster's hand. | variants: `leg_any`, `leg_1`, `leg_2`, `cow` |
| `head` | Head (`loop` and `ej` only). | one pair, or a list of which the first two are used 50/50 |
| `pen` | Drawn first, behind the other monster parts, without transparency. | one sprite |
| `touch` | Hand-on-captive overlay, on the captive's leg layer (type 8). | one sprite or class variants |
| `enter` | Penetration overlay on the leg layer (`loop`/`ej` only). | one sprite or class variants |
| `hand_xscale` | `"random"` = mirror the hand at random; `start` only, other values ignored. Loop and ejaculation always use the normal direction. | text |

A **pair** is `{ "alpha": <fill sprite>, "line": <outline sprite> }`; `line` is optional, and a plain sprite name is a pair without a line. The game's monster transparency setting decides how fill and line are drawn; the line is drawn in all three modes.

**Body and hand variants:** `cow` (vanilla Cow, body and hand), `lilith` (vanilla Lilith, body only), `leg_1`, `leg_2` (captive leg variants), `leg_any` (everyone else, and the fallback). GNX checks the class variant, then the leg variant, then `leg_any`, then your other leg variants (`leg_1`, then `leg_2`). There is no `leg_0`: kneeling captives use `leg_any`, or your `leg_1` art when there is no `leg_any` ([§7](#7-clothing-maps-how-a-class-looks-in-each-cell)).

**Touch and enter class variants:** `default`, `cow`, `nyx`, `lilith`, `morrigan`, `cat` (the vanilla classes of those names); every other class, and a plain sprite name, means `default`. Class variants matter only in cells with ID 100 or more, where vanilla classes get custom monster sprites.

**Frame layout of monster strips:** frame = row × frames per row + current frame, with row = `character_row` (or the placement with `mon_positions`). With the standard scene scripts a row has 2 frames for `start` and 5 for `loop` and `ej` (ejaculation shows frames 2–4). A cell with its own `frames` uses its own counts ([22.1](#221-physicalframes)), and GNX checks every strip against them ([22.5](#225-the-frame-rule-for-every-mod-cell)).

**Frame layout of touch and enter:** they use the **captive's** frame numbers, so they need the layout of the captive's strips (3 skin blocks per row in base+class and class_map, 1 in fixed mode). `touch` is not drawn in the third monster transparency mode.

> **When** monster sprites have the wrong shape, they are ignored:
> - `body` and the loop/ej `hand` must use variants. A pair directly under `body` (`"body": { "alpha": … }`) is ignored, and the monster falls back to vanilla sprites.
> - `start.hand` is the opposite: one pair only; variant keys inside it are ignored.
> - `touch` and `enter` are stored once per cell, not per monster ([§11](#11-multi-monster-cells)).

### C.3 When GNX uses vanilla monster sprites

GNX draws vanilla monster sprites instead of yours when:

- the cell has no block for that monster type. `mon_spr_hob` and `mon_spr_ogr` fall back to `mon_spr`, so with only `mon_spr`, **hobgoblins and ogres get your goblin art**; limit `mon_types` or add their blocks;
- the monster type is not in `mon_types`;
- the phase block has no body (for example no `start`); without start art, point `start.body` at your loop strips (with row 0 the start shows their first two frames);
- the captive is a vanilla class (ID below 14) and the cell ID is below 100;
- for goblins, in an anal scene with a vanilla captive, in a `base+class` cell ([9.2](#92-anal)). Cells with their own art (`fixed`, `class_map`) keep your sprites.

**Ogres.** By default an ogre in a custom cell is **one opaque body sprite**: only the `body` alpha is used and the transparency setting does not apply. If the ogre's body in `mon_spr_ogr` has both `alpha` and `line`, the ogre is drawn like goblins: fill plus outline, following the player's MON TYPE and OPACITY settings.

```json
{
  "mon_spr_ogr": {
    "loop": {
      "body": {
        "leg_any": { "alpha": "gnx:ogre_altar_loop", "line": "gnx:ogre_altar_loop_l" }
      }
    }
  }
}
```

Here the loop body has fill `ogre_altar_loop` and outline `ogre_altar_loop_l` for any leg pose. Without `line` the ogre stays opaque.

---

## 30. Guide pages (guide.json)

**In short:** new in the next release. A mod can add pages to the in-game guide (options window > GUIDE). They show in a **MODS** tab under the game's NEST, RAID and CELLS tabs, which appears as soon as one loaded mod has a `guide.json`.

```json
{
  "guide": "guide.json"
}
```

```json
[
  {
    "label": "WITCHES",
    "pages": [
      { "speaker": "Morgana", "portrait": "morgana", "text": "Witches come from the marsh. Keep them away from fire." },
      { "speaker": "Morgana", "text": "Each witch you capture brings a new spell." }
    ]
  }
]
```

**What this example does:** the MODS tab gets a WITCHES button. Clicking it opens the dialogue box with two pages spoken by Morgana, the first with her portrait.

| Key | What it means | Type | Default |
|---|---|---|---|
| `label` | The button text in the MODS tab. A text too long for the button is cut and ends in `..`. | text | required |
| `pages` | The pages, in order. | list | required |
| `pages[].speaker` | The name above the text. | text | `""` |
| `pages[].portrait` | A game portrait number, or the name of a portrait your `quests.json` declares ([QUESTS_SCHEMA.md](QUESTS_SCHEMA.md)). Without one, Lilith's. | text or number | Lilith |
| `pages[].text` | The text of the page. | text | required |

- The buttons are listed in mod load order, then in file order: up to 12 fit; with more, 10 show per page with arrows to turn the pages.
- Labels, speakers and texts are translated through your `lang/` files ([4.6](#46-translations-lang)).
- A guide page is not added to the DIALOGUE log ([17.3](#173-built-in-menus-spawn-and-gnx-debug)), like the game's own guide pages.

> **When** an entry has no `label` text, no `pages` list, or a page without `text`, the mod error dialog says `Mod 'my_mod': guide.json entry 3 needs a "label" text and "pages", a list of { "speaker", "portrait", "text" } with a text each; left out`. The other entries load.
