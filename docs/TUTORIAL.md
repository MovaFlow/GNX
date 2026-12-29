# GNX Modding Tutorial - Building Your First Mod

> **Compatibility:** GNX 1.6.1 · Game version 1.40 (mods made for 1.38 and 1.39 still load)

This is a hands-on walkthrough for a new modder. It builds up a mod step by
step, from "hello world" to a custom class and a custom cell, using
[`GNX/example_mod/`](../GNX/example_mod/) as the working reference.

For the full field-by-field reference, see [GNX_MODDING.md](GNX_MODDING.md).
This tutorial only explains *what to do, in what order, and how to tell if it
worked*.

---

## Table of Contents

- [0. Prerequisites](#0-prerequisites)
- [1. Mod skeleton (no sprites yet)](#1-mod-skeleton-no-sprites-yet)
- [2. Easiest real change: patch a vanilla cell (no sprites)](#2-easiest-real-change-patch-a-vanilla-cell-no-sprites)
- [3. Sprite pipeline basics](#3-sprite-pipeline-basics)
- [4. Custom class  - your own character](#4-custom-class---your-own-character)
- [5. Custom cell  - your own room](#5-custom-cell---your-own-room)
- [6. Test, debug, iterate](#6-test-debug-iterate)
- [7. Going further](#7-going-further)
- [8. A map of your own](#8-a-map-of-your-own)
- [9. Tooling reference](#9-tooling-reference)
  - [export_class_sprites.py](#export_class_spritespy---copy--rename-a-vanilla-class)
  - [scaffold_class.py](#scaffold_classpy---generate-a-classesjson-stub-from-detected-sprites)
  - [scaffold_cell.py](#scaffold_cellpy---generate-a-cell-stub)
  - [generate_class.py](#generate_classpy---interactive-classesjson-generator)
  - [generate_cell.py](#generate_cellpy---interactive-cellsjson-generator)
  - [check_mod.py](#check_modpy---find-typos-and-wrong-keys)
  - [build_mod.py](#build_modpy---pack--verify--deploy)

---

## 0. Prerequisites

**Software:**

- **GNX**  - install via the standalone installer (drop `GNX_v<version>.exe` next to `GoblinNest.exe` and run it).
- **Python 3.9+**  - required to run the modding tools. Download from
  [python.org](https://www.python.org/downloads/).
- **Pillow**  - Python image library used by all tools:
  ```
  pip install Pillow
  ```
- A text editor and basic JSON literacy. No GameMaker, no recompilation, ever.

**Setting up `<tools>/`:**

All commands in this tutorial reference `<tools>/`  - the folder containing the
GNX modding scripts. Depending on how you got them:

- Download the GNX repository from GitHub ([github.com/MovaFlow/GNX](https://github.com/MovaFlow/GNX),
  green **Code** button → **Download ZIP**) and extract it anywhere. Its `tools/` folder is `<tools>/`.

Example  - if you extracted to `C:\GNX\tools\`:
```bash
python C:\GNX\tools\scaffold_class.py --name Barbarian ...
```

**Game folder layout after setup:**

```
<game folder>/
  GNX_mods/
    my_mod/
      manifest.json
```

GNX auto-discovers every subfolder that contains a `manifest.json` and loads
them in alphabetical order. No index file needed.

Everything below happens inside `<game folder>/GNX_mods/`: you edit the mod
where the game reads it. (You can also keep your mod somewhere else and let
`build_mod.py` copy it in, see [§9](#build_modpy---pack--verify--deploy).)

**Running the commands on Windows:** open PowerShell in a folder (Shift +
right-click on an empty spot of the folder, "Open PowerShell window here"; on
Windows 11: right-click, "Open in Terminal") and type the command there;
double-clicking a script does nothing useful. Some commands below are split
over several lines with `\` at the line ends: in PowerShell or cmd, write the
whole command on **one line** without the `\`. Replace each `<...>` with the
real path, without the `<` `>`, and keep the quotes around any path that has
spaces in it (`"C:\Games\Goblin Nest\GNX_mods\my_mod\sprites"`).

---

## 1. Mod skeleton (no sprites yet)

Goal: get GNX to recognize your mod and load it cleanly, before you write any
real content.

1. Inside `GNX_mods/`, right-click → New Folder → name it `my_mod`.
   Inside `my_mod/`, create a new text file, rename it `manifest.json`
   (make sure Windows isn't hiding the `.txt` extension  - it should not say
   `manifest.json.txt`). Open it and paste:
   ```json
   {
     "mod_id": "my_mod",
     "name": "My Mod",
     "version": "0.1.0",
     "compatible_game_versions": ["1.40"]
   }
   ```
   Use the folder name as `mod_id`. GNX makes the IDs of your classes and
   cells from the folder name, so don't rename the folder once people play
   with your mod. Each data file gets its own key later (`"cells":
   "cells.json"` in §2, `"classes": "classes.json"` in §4); never name a file
   that does not exist.

2. Launch the game. Open `gnx_debug.txt`  - written to
   `%LOCALAPPDATA%\goblin_nest\gnx_debug.txt` (GameMaker's default sandbox
   folder on Windows). You should see:
   ```
   [GNX] loader start
   [GNX] mods_root=<game folder>/GNX_mods/
   [GNX] loading: My Mod v0.1.0
   [GNX] loader done
   ```
   followed by `[GNX-TEST] N/N passed`.

If something is wrong with a mod, a **Mod loading problem(s)** window lists it
when the game starts, and the same text is in `gnx_debug.txt` as
`[GNX] ERROR: ...` lines. For example `[GNX] ERROR: Mod 'my_mod': manifest.json
not found` means the file is missing or named `manifest.json.txt`. If you see
`[GNX] mods/ folder not found, no mods loaded`, the `GNX_mods/` folder itself
is missing.

**Stop here and confirm this works before moving on.** This step has zero
gameplay effect, but if the mod isn't loading cleanly now, nothing else will
work either.

---

## 2. Easiest real change: patch a vanilla cell (no sprites)

Goal: change something visible without drawing a single sprite, by reusing
existing vanilla sprites.

Add `my_mod/cells.json`:
```json
[
  {
    "h_type": 1,
    "physical": {
      "layers": [
        [12, "spr_dirt_wall",          false, -1, false],
        [0,  "spr_slot_wall_2_back",   false, -1],
        [2,  "spr_slot_wall_1_handc",  true,  -1],
        [5,  "spr_slot_wall_1_extra",  false, -1],
        [7,  -1,                       false, -1, false],
        [8,  -1,                       false, -1, false]
      ]
    }
  }
]
```
Then add `"cells": "cells.json"` to your `manifest.json`. `h_type: 1` is a
**vanilla** cell ID (0–42; 1 is WALL 1), so GNX treats this as a *patch*: only
`physical.layers` is replaced, everything else about the cell (price, income,
h-scene logic) stays vanilla. See [GNX_MODDING.md §12](GNX_MODDING.md#12-patching-vanilla-cells-and-classes).

Relaunch and check `gnx_debug.txt`:
```
[GNX] patched h=1 by mod=my_mod
```
In-game, WALL 1 now has WALL 2's back wall (`spr_slot_wall_2_back` in place
of `spr_slot_wall_1_back`); the other layers are WALL 1's own. This confirms:
cells.json is being read, and patching an existing `h_type` works. The
example mod has another vanilla patch: the DAIRY entry (`h_type` 36) in
`GNX/example_mod/cells.json`.

**Note on IDs:** vanilla `h_type` is 0–42, vanilla `class_id` is 0–13. For
new cells and classes, **leave the numeric ID out**: GNX gives them a stable
number made from your mod folder name and the entry's name (`h_type` 100 to
9999, `class_id` 14 to 9999). It is the same every run, and mods don't need to
agree on numbers. Other mods and your own files refer to them by name
(`"my_mod.MY CELL"`). An `h_type` of a vanilla cell (or of another mod's cell)
makes the entry a patch, as here; a `class_id` is read only with
`"override": true` (§4).

---

## 3. Sprite pipeline basics

Everything past this point needs sprites. The packer (`gnx_pack_strips.py`,
documented in [GNX_MODDING.md §5.8](GNX_MODDING.md#58-packing-tool-and-atlas)) turns a folder of numbered per-frame
PNGs into a single strip image + metadata block.

**Don't have custom art yet?** Use `export_class_sprites.py` (see
[§9 → export_class_sprites.py](#export_class_spritespy---copy--rename-a-vanilla-class))
to copy a vanilla class's full sprite set and rename it to your prefix. This
gives you a working sprite folder you can pack and test immediately, then swap
for real art later. The script requires a one-time UMT sprite export  - the full
steps are in §9.

**Basic workflow:**

```
my_mod/
  sprites/
    spr_h_mychar_idle_head/
      0.png
      1.png
      ...
  classes.json   ← declares "idle_head": { "xorig": 0, "yorig": 90 }
```
```bash
python <tools>/gnx_pack_strips.py GNX_mods/my_mod/ --dry-run   # preview
python <tools>/gnx_pack_strips.py GNX_mods/my_mod/             # writes strips/ + rewrites classes.json
```

After packing, the JSON entry becomes:
```json
"idle_head": {
  "strip": "strips/idle_head.png",
  "frames": 90,
  "xorig": 0, "yorig": 90
}
```
At runtime you'll see in `gnx_debug.txt`:
```
[GNX] idle_head: strip frames=90 idx=ref sprite 1530
```
If instead you see:
```
[GNX] WARN idle_head: no strip/path/frames, returning fallback
```
the packer never ran (or the JSON edit happened after packing and the
`strip` key is missing/wrong)  - the sprite falls back to a placeholder.

Two fields matter beyond `xorig`/`yorig`:
- `folder`: exact source folder name, when it doesn't match
  `{sprite_prefix}_{key}`.
- `canvas_w` / `canvas_h`: pad frames to a fixed size  - required when a
  sprite must match a vanilla slot exactly (e.g. class icons must be 21×26,
  origin 10×13).

---

## 4. Custom class - your own character

Goal: a new selectable class (ID 14 or higher, given by GNX) that goblins can
interact with in cells. Add `"classes": "classes.json"` to your manifest.

**Choosing a tool  - pick one:**

- **You copied vanilla sprites in §3** → run `scaffold_class.py` now
  (see [§9 → scaffold_class.py](#scaffold_classpy---generate-a-classesjson-stub-from-detected-sprites)).
  It scans your `sprites/` folder and generates a ready-to-fill `classes.json`
  stub with every detected sprite pre-wired and all clothing sections built.
  Merge the output into your `classes.json` array and skip to step 3 below.

- **No sprites yet / using custom art** → run `generate_class.py` instead
  (see [§9 → generate_class.py](#generate_classpy---interactive-classesjson-generator)).
  It walks you through the class fields interactively and writes a stub without
  needing a `sprites/` folder at all. Use `GNX/example_mod/classes.json` as a
  reference for field semantics.

**Steps:**

1. **Choose a `sprite_prefix`** (e.g. `spr_h_mychar`). Leave `class_id` out:
   GNX gives the class its number (see the note at the end of §2).
2. **Decide `override`**:
   - `false` (or left out) = brand new class, fully separate from vanilla. A
     `class_id` you write is then ignored.
   - `true` + the `class_id` of an existing class (vanilla 0–13, or another
     mod's) = change that class: your keys are merged into it. Logged as
     `[GNX] class_id <N> override (merge)`.
3. **Declare every sprite your cells will need** in the `sprites` dict. The
   minimum set depends on which cell types your class will be placed in  -
   see [GNX_MODDING.md §7.1](GNX_MODDING.md#71-which-map-is-used-in-which-cell):
   - Standard cells (slot_type 0): `hand`, `idle_*`, `loop_*` (head/breast/leg_1/leg_2/legp).
   - Large cells (slot_type 2): `big_start_*`, `big_idle_*`, `big_loop_*`.
   - Tent cells (slot_type 3): `tent_idle_*`, `tent_loop_*`, `tent_birth_*`.
   - If `has_hair: true`, add the matching `*_hair` sprites.
   - If `icon != -1`, add `icon_head` (3 frames, canvas 21×26, origin 10×13)
     and optionally `icon_hair`.
4. **Map sprites to cell phases** in `clothing_standard` / `clothing_big` /
   `clothing_tent`, using `"gnx:<key>"` references back into your `sprites`
   dict. Every `leg_1`/`leg_2` variant needs its own entry; use `-1` for
   slots you don't have (e.g. `hair: -1` if `has_hair: false`).
5. Optional fields, all documented in GNX_MODDING.md §6 and §14: `fap_mul`,
   `bap_mul`, `preg_c_override`, `preg_mon_type_override`, `raid_spawns`,
   `trade_stage`, `birth_class`.

Pack sprites (see §3), then relaunch. Success looks like this (your number
will differ: it is somewhere from 14 to 9999):
```
[GNX] class 4817 registered: WITCH
```
Each sprite line should show `strip frames=N idx=ref sprite <N>` with frame
counts matching what the cell-type table expects (e.g. 90 = 3 skins × 30
frames for `idle_*`, 225 = 3 skins × 75 frames for `loop_*`). A frame-count
mismatch won't error here, but will desync animations in-game  - double-check
against [GNX_MODDING.md §5](GNX_MODDING.md#5-sprites).

You can test a new class immediately by giving it `raid_spawns` (so it
appears in raid encounters)  - no custom cell required, since it can occupy
any vanilla cell its `mon_types`/`required_class` allow.

---

## 5. Custom cell - your own room

Goal: a new cell type (ID 100 or higher, given by GNX) with its own
background, hand-cursor animation, and h-scene sprites.

**Choosing a tool  - pick one:**

- **Starting from scratch** → run `scaffold_cell.py`
  (see [§9 → scaffold_cell.py](#scaffold_cellpy---generate-a-cell-stub)).
  Generates a complete stub with every sprite key pre-wired and every sprite
  folder named, ready to drop art into.

- **Prefer interactive prompts** → run `generate_cell.py` instead
  (see [§9 → generate_cell.py](#generate_cellpy---interactive-cellsjson-generator)).
  Asks questions and writes the stub; also handles vanilla patches.

**Using scaffold_cell.py:**

```bash
python <tools>/scaffold_cell.py \
  --name "MY CELL" \
  --category breed \
  --cell-prefix my_cell \
  --mod-dir "<game>/GNX_mods/my_mod"
```

This generates `cell_my_cell_scaffold.json`. The stub omits `h_type` so GNX
hash-assigns a stable ID. Merge it into your `cells.json` array, create the
sprite folders it lists, add your art, then pack (§3).

**Key fields** (full reference: the "RITUAL" entry in `GNX/example_mod/cells.json`):

- `physical.layers`: background/foreground sprite layers  - see
  [GNX_MODDING.md §9](GNX_MODDING.md#9-the-physical-block-how-a-cell-behaves).
- `physical.scr_idle` / `physical.scr_h`: state-machine script names.
  **These must already exist in the game's code**  - GNX cells reuse existing
  scripts (e.g. `scr_slot_h_base_*`), they don't let you inject new GML. If
  you misspell one, the game shows a mod error when it starts
  (`script '<name>' does not exist in this game or GNX version`) and the cell
  skips that step of its scene.
- `required_class`: restrict the cell to your custom class(es), e.g.
  `["my_mod.WITCH"]` to make it Witch-only. Accepts class references by name
  (`"<folder>.NAME"`, from any mod) or vanilla class numbers. A custom class listed here also treats the cell as its
  own: TRANSFER, birth and milking send it there first.
- `mon_spr`: per-phase goblin sprite assignment (`start`/`loop`, each with
  `body`, `hand`, `pen`, `touch`, optional `head`/`enter`). Every `_alpha`
  (fill) sprite needs a matching `_line` sprite  - the linework overlay drawn
  on top in the game's color modes 1 and 2.
- `sprites`: strip declarations for both the cell's own background sprites
  (`wall`, `handc`, `extra`) and every goblin h-scene sprite referenced by
  `mon_spr`.

Pack sprites, relaunch. Success:
```
[GNX] cell sprites h=100: [0]=ref sprite 1400 [1]=ref sprite ...
[GNX] cell OK: h=100 name=MY CELL cat=breed
[GNX] registered N cell(s)
```
If `h_type` collides with one already registered (vanilla *or* another mod),
you'll instead get `[GNX] patched h=<N> by mod=...` and only the fields you
specified are applied on top  - usually not what you want for a brand-new cell.
Omit `h_type` entirely and let GNX hash-assign one.

**Building it in game:** modded cells are not in the vanilla SMALL/BIG/TENT/XL
lists. Click an empty spot between cells, choose NEW, then **CUSTOM**: it lists
every unlocked modded cell and builds the slot and the cell together. An empty
slot you already built has CUSTOM at the end of its own menu, for cells of its size.

---

## 6. Test, debug, iterate

After every change: relaunch the game, read `gnx_debug.txt` top to bottom.
It's at `%LOCALAPPDATA%\goblin_nest\gnx_debug.txt`  - cleared on every launch.

**Loader section** (one block per mod, in alphabetical load order):
```
[GNX] loader start
[GNX] mods_root=...
[GNX] loading: <name> v<version>
... per-sprite/class/cell lines ...
[GNX] registered N cell(s)
[GNX] loader done
```

**Turning mods on and off:** the main menu's MODS button lists every installed
mod with an ON/OFF toggle (APPLY reloads the game with your choice). Use it to
test your mod alone, or against others, without moving folders around. Saves
remember which mods they were made with: the load page warns when one is
missing, and its MATCH button switches to exactly the mods a save was made with
before loading it. ALL ON / ALL OFF switch every mod at once.

**Self-test section**  - runs automatically after loading:
```
[GNX-TEST] N/N passed                          (count varies with GNX version)
[GNX-TEST] DROUTE: N PASS N FAIL N SKIP        (numbers vary with game content)
```
Any `FAIL` here points at a structural problem (registry size, missing
required field)  - it's not specific to your content but worth checking after
big changes.

**Common log messages and what they mean:**

Lines starting `[GNX] ERROR:` are also shown in the **Mod loading problem(s)**
window at startup.

| Message | Meaning | Fix |
|---|---|---|
| `[GNX] mods/ folder not found, no mods loaded` | `GNX_mods/` folder missing | Create `<game_dir>/GNX_mods/` |
| `[GNX] ERROR: Mod '<folder>': manifest.json not found` | No `manifest.json` in that folder (or it is `manifest.json.txt`) | Rename or create the file |
| `[GNX] ERROR: Mod '<folder>': incompatible with game version <v> (compatible: [...])` | `compatible_game_versions` doesn't include the running game version | Add `"1.40"` to the list |
| `[GNX] ERROR: Mod '<folder>': cells file 'cells.json' not found` (also `classes file`) | `manifest.json` names a file that is not there | Fix the name, or remove the key |
| `[GNX] ERROR: Mod '<folder>': script '<name>' does not exist in this game or GNX version ...` | `scr_idle`/`scr_h`/etc. names a script the game does not have | Use an existing vanilla script name; the cell skips that step until then |
| `[GNX] WARN <key>: no strip/path/frames/folder, returning fallback` | Sprite not packed yet, or `strip` key wrong | Run `gnx_pack_strips.py` |
| `[GNX] class_id <N> override (merge)` | Your `override: true` entry changed an existing class | Expected if intentional |
| `[GNX] patched h=<N> by mod=<id>` | `h_type` already registered (vanilla or earlier mod), only your fields applied | Expected for vanilla patches; leave `h_type` out for new cells |

The full list is in [GNX_MODDING.md, Appendix B](GNX_MODDING.md#appendix-b-troubleshooting).

**In-game checks**, once `gnx_debug.txt` looks clean. These logs are off by
default: first turn on verbose logging at **Settings → DEBUG → GNX DEBUG →
VERBOSE**, then do what you are checking (place a captive, etc.). They are
written when something is placed or changes state, not while units only
animate. Toggling VERBOSE itself writes `[GNX-TOOL] set_var gnx_debug_verbose = 1`,
a quick sign the menu works.
- `[GNX] REG-STANDARD class=N phase=N head/breast/leg/head_c/leg_c=...` fires
  whenever a goblin is placed in a standard cell  - confirms your class's
  clothing maps resolve.
- `[GNX] class_spr h=N (vanilla|custom) class=N phase=N mode=M base_body=B is_special=N`
  fires for **every** cell a captive is dispatched into (vanilla and custom
  alike)  - the complete dispatch trace. `mode=fixed base_body=?` is normal for
  fixed-art cells like shrines (they have no `base_body`, so `?` just means
  "field not present"); `mode=class` is the normal clothing/naked path.
- The `[DRINK]` and `[PROP]` traces need VERBOSE too.

---

## 7. Going further

Once the basics above work, GNX_MODDING.md covers the rest:

- [§10 Cell sprites](GNX_MODDING.md#10-cell-sprites-human_spr-and-monster_art)  - three cell
  dispatch modes: `base+class` (default, class clothing system), `fixed`
  (cell-controlled sprites, all classes render the same), and `class_map`
  (per-class sprites with a default fallback, solves multi-mod sprite
  conflicts). Read this if you're building a cell that needs different sprites
  per class without the clothing strip system.

- [§7 Clothing maps](GNX_MODDING.md#7-clothing-maps-how-a-class-looks-in-each-cell)  - the full structure of
  `clothing_standard`/`big`/`tent`, including how leg variants, shared sprites,
  and the `leg_any` fallback key work. Read this when your class's sprites
  aren't rendering or are rendering for the wrong leg types.

- [§13 Raid spawns and the trade shop](GNX_MODDING.md#13-raid-spawns-and-the-trade-shop)  - how to add your class to
  enemy encounter pools, control spawn rates per stage, and weight the trader
  pool. The fastest way to see your new class in-game without building a custom
  cell first.

- [§13.5 trade_stage](GNX_MODDING.md#135-trade_stage) and [§14 Pregnancy and birth](GNX_MODDING.md#14-pregnancy-and-birth)  -
  `trade_stage` controls whether units of your class appear in the raid trader.
  `birth_class` controls how offspring of your class map to goblin troop
  types (0-3) per species. Both are optional but matter once your mod ships
  to users with existing saves.

- [§15 Bosses: cage escape and tower](GNX_MODDING.md#15-bosses-cage-escape-and-tower)  -
  boss-style characters that escape from the cage after capture, with
  configurable escape chance, popups, and event chains.

- [§15.3 tower_boss_condition](GNX_MODDING.md#153-tower_boss_condition)  -
  add your modded class to the endgame tower boss pool. Pair with
  `post_raid.cage_escape` for the full boss experience: escape, recapture,
  then appear in the tower.

- **Locked cells**  - set `"locked": true` on a cell to prevent it from
  auto-appearing in the build menu. Unlock it later via the `unlock_cell`
  quest side effect as a reward. See the SIREN POOL in `example_mod/cells.json`.

- **Multi-monster cells**  - cells with `max_mon_num > 1` support multiple
  goblins. Use `mon_placements` to control species per slot, `mon_positions`
  for per-slot visual offsets, and `mon_spr_pN` keys for per-slot goblin
  sprite variants. See the DOUBLE PIT in `example_mod/cells.json`.

- [§11.6 Several captives](GNX_MODDING.md#116-several-captives-physicalprisoners)  -
  a cell with `physical.prisoners` holds two or three captives, each on her own
  seat. Seats can share one monster (`place`, [§11.6.1](GNX_MODDING.md#1161-one-monster-for-several-captives-place))
  or give one captive several monsters (`places`, [§11.6.2](GNX_MODDING.md#1162-several-monsters-on-one-captive-places)).

- [§19 Props](GNX_MODDING.md#19-props-propsjson)  - decorative props for passages
  and floors (`props.json`), including props that glow, animate or react to
  cell events.

- [§23 Intermissions](GNX_MODDING.md#23-intermissions) and [§22 Scene timing](GNX_MODDING.md#22-scene-timing-frame-counts-start-ej-and-loop-strips)  -
  frame counts, start/ej/loop strips, and short extra phases between two
  phases of a scene (a monster changing its grip before the ejaculation).

- [§24 Underground cells](GNX_MODDING.md#24-underground-cells)  - pits below the
  nest (`ug_breed`), in standard or XL size with `ug_size`.

- [§25 Items and raid loot](GNX_MODDING.md#25-items-and-raid-loot-itemsjson)  - items
  of your own (`items.json`), raid loot (also loot that drops on every raid,
  `repeat`) and tower lures.

- [§29 Cell triggers](GNX_MODDING.md#29-cell-triggers-reacting-to-events)  - run
  actions when something happens in a cell (a monster enters, a phase starts,
  a birth). [§29.8](GNX_MODDING.md#298-worker-cells-monsters-that-work-in-a-cell) adds
  worker cells: monsters from the floor come in to work.

- [§30 Guide pages](GNX_MODDING.md#30-guide-pages-guidejson)  - your own pages in
  the in-game guide's MODS tab (`guide.json`).

- [§20 Atlas packing](GNX_MODDING.md#20-atlas-packing)  - pack your sprites into
  a few texture pages to save VRAM and sprite frames.

- **Fixed-mode by_class/by_mon_type**  - `fixed` mode phases can nest
  `by_class` to show different human sprites per captive class, and further
  nest `by_mon_type` per monster species. See the RITUAL cell in
  `example_mod/cells.json`.

- [§16 Special classes](GNX_MODDING.md#16-special-classes-and-monster-sprite-overrides)  -
  `max_row`, `gb1_breast_d2`, and `mon_spr_overrides` for `is_special`
  classes (Nyx/Lilith-tier) that need custom sprite handling.

- **Quest/dialog system**  - see [QUESTS_SCHEMA.md](QUESTS_SCHEMA.md) for
  the full reference on events, triggers, completion conditions, and
  side effects. Declare `"quests": "quests.json"` in your manifest and
  `save_state` for persistent flags.

- **Tool system**  - mods can declare tool buttons, keybinds, and cheat
  menus in `tools.json`. Declare `"tools": "tools.json"` in your manifest.
  Supports 41 action types (resources, spawning, unlocks, speed, state),
  toggle buttons with save persistence, guard conditions, and key ranges.
  See [GNX_MODDING.md](GNX_MODDING.md) for the full reference.

- **Sound system**  - add moan voice banks and h-scene SFX via `sounds.json`
  (declare `"sounds": "sounds.json"`). Clips must be **OGG Vorbis**. Adds a
  SOUND settings page; supports per-class voices (`voice` / `voice_map`) and
  oral-cell SFX (`sfx_type`). See [§18](GNX_MODDING.md#18-sounds-soundsjson).

- [§28 Custom monster types](GNX_MODDING.md#28-custom-monster-types-monstersjson)  -
  add a monster of your own (a wolf, a bear) with a `monsters.json` and
  `"monsters": "monsters.json"` in the manifest. The smallest type is
  `{"wolf": {"like": "goblin"}}`; `example_mod/monsters.json` shows every key.

- **Multi-mod setups:** mods load in alphabetical folder-name order. A later
  mod can patch/override an earlier one's `h_type` or `class_id` (last-writer-
  wins). A single mod can declare multiple classes and cells in the same
  `classes.json`/`cells.json` arrays  - `example_mod` shows one of each plus a
  vanilla patch, all in one `cells.json`.

---

## 8. A map of your own

Goal: a second dungeon the player travels to, with its own floors, cells and
economy. No sprites needed: this uses vanilla cells.

New folder `GNX_mods/my_map/manifest.json`:
```json
{
  "mod_id": "my_map",
  "name": "My Map",
  "version": "1.0.0",
  "compatible_game_versions": ["1.40"],
  "map": "my_map",
  "map_info": {
    "label": "Old Mine",
    "return_label": "Village",
    "unlock": {"type": "gold_gte", "value": 2000}
  },
  "map_start": {
    "floors": 1,
    "money": 300,
    "food": 40,
    "goblins": 3,
    "cells": [{"h_type": 1, "slot_type": 0, "floor": 1}]
  }
}
```
- `map` makes this a **map mod**: everything it adds (classes, cells, quests...)
  loads only while the player is on that map. Other maps never see it.
- `map_info` lists "Old Mine" in the travel menu (the round map button in the
  top-left corner of the raid panel's world map, on every map). `unlock` keeps it
  hidden until the player has had 2000 gold once.
- `map_start` is the state of a first visit: one extra floor, some gold, food
  and goblins, and a WALL1 cell (vanilla `h_type` 1) on floor 1.

To start the map with a cell, name it in `cells`. A plain name such as
`"MY CELL"` means a cell from this map mod's own cells.json. For the cell you
made in `my_mod` (§5), add the folder: `{"h_type": "my_mod.MY CELL", "floor": 1}`.
`my_mod` has no `map` key, so it loads only on the village map; add
`"map": "all"` to its manifest so its cell exists on this map too
([GNX_MODDING.md 21.1](GNX_MODDING.md#211-map)).
`map_start` can also bring other monsters, captives and unlocked cells:

```json
"troops": [{"type": "hobgoblin", "num": 4}, {"type": "ogre", "num": 1}],
"prisoners": [{"class": 3, "level": 2, "num": 2}],
"unlock_cells": ["my_mod.MY CELL", 2]
```

Check the manifest before playing:
```
python <tools>/build_mod.py "<game_dir>/GNX_mods/my_map" "<game_dir>" --skip-pack
--- Map mod checks ---
OK - map 'my_map'
```
It reports what the game would silently skip: a cell on a floor that does not
exist, an unknown `unlock` condition, a missing map image.

In game: get 2000 gold, and a notice says "New map: Old Mine". Open the raid
panel, click the map button, pick Old Mine, choose what to take along (gold,
food, goblins), and travel. Things to know:
- The village stays as you left it (maps you are not on are frozen).
- Unlocks are shared: a cell unlocked on one map is unlocked on all of them.
- A save remembers which map you were on; the load page shows its name.

Full reference: [GNX_MODDING.md §21](GNX_MODDING.md#21-multi-map-travel).

### A raid location for the Old Mine

The Old Mine can have raid locations of its own. Add `"raids": "raids.json"` to the
manifest and create `GNX_mods/my_map/raids.json`:
```json
{
  "stages": [
    {
      "id": "DEEP SHAFT",
      "label": "Deep Shaft",
      "pos": [205, 84],
      "icon": 1,
      "path": [[196, 74]],
      "levels": [
        {
          "units": {"count": [2, 3], "pool": [{"class": 0, "weight": 1, "min_lvl": 1, "max_lvl": 2}]},
          "enemy_ap": {"hp": [10, 14], "ap": [9, 12]},
          "drops": {"gold": [20, 30]},
          "reward": {"gold": 50, "food": 20}
        },
        {
          "units": {"count": [3, 4], "pool": [{"class": 4, "weight": 1, "min_lvl": 1, "max_lvl": 2}]},
          "enemy_ap": {"hp": [40, 45], "ap": [35, 39]},
          "reward": {"gold": 120, "food": 40}
        }
      ]
    }
  ]
}
```
- `pos` places the button on the raid map; keep x within 186-293 and y within
  52-109 or the log warns that it does not fit.
- `icon: 1` reuses the Mountain's picture (a 27 x 27 PNG of your own also works).
- Without `unlock` the stage is there from the start; with one (a quest condition)
  it appears when the condition holds, with a "New raid location" notice.
- Each level lists its enemies (vanilla classes by number, your classes by name),
  their strength, the gold the raid may bring back and the win reward.

Because `my_map` is a map mod, the Deep Shaft exists only on the Old Mine. To tidy
the Old Mine's raid map, hide a vanilla stage there in `map_info`:
```json
"vanilla_stages": { "MOUNTAIN": { "hidden": true } }
```

In game: travel to the Old Mine, open the raid panel. The Deep Shaft is on the map;
pick it, set a formation, and raid. GNX DEBUG > RAID ROUTES draws
the cart's route, handy while you move the `path` points.

Full reference: [GNX_MODDING.md §27](GNX_MODDING.md#27-raid-stages-raidsjson).

---

## 9. Tooling reference

All scripts are in `<tools>/` (see [§0](#0-prerequisites) for how to find that
path). Run them with Python 3. All require Pillow (`pip install Pillow`).

**On Windows:** see [Running the commands on Windows](#0-prerequisites) in §0: one line, no `\`.

---

### `export_class_sprites.py` - copy + rename a vanilla class

Use this when you want to base a new class on an existing vanilla class's
sprites. It does the mechanical rename work so you can immediately pack and
test, then replace frames with real art incrementally.

**One-time prerequisite  - export vanilla sprites with UMT:**

1. Download UMT from
   [GitHub](https://github.com/krzys-h/UndertaleModTool/releases)
   and extract it.
2. Open UMT and load your game's `data.win` (File → Open).
3. Run Scripts → Export all sprites and choose an output folder  - this becomes
   `<umt-sprites>/`. The export takes a few minutes and only needs to be done
   once.

**Command:**

```bash
python <tools>/export_class_sprites.py \
  --src warrior --src-id 7 \
  --dst barbarian \
  --sprites "<umt-sprites>/" \
  --output "<game>/GNX_mods/my_mod/sprites"
```

`--src` / `--src-id`: the vanilla class to copy from. `--dst`: your new class
name (used in folder naming). `--sprites`: the UMT export folder.
`--output` **must** be the `sprites/` subfolder inside your mod folder.

**Vanilla class IDs (`--src-id`):**

| ID | Class    | ID | Class    | ID | Class    |
|----|----------|----|----------|----|----------|
| 0  | Peasant  | 5  | Samurai  | 10 | Nyx      |
| 1  | Cleric   | 6  | Mage     | 11 | Giant    |
| 2  | Knight   | 7  | Warrior  | 12 | Morrigan |
| 3  | Ranger   | 8  | Lilith   | 13 | Cat      |
| 4  | Nun      | 9  | Cow      |    |          |

**What it does:** copies every sprite folder belonging to the source class and
renames it from `spr_h_warrior_*` to `spr_h_barbarian_*`. Also extracts the
three icon frames (offset = `src_id × 3` in the shared icon sheet) and copies
ogre carry sprites if they exist for the source class.

**Output:** renamed PNG folders in `--output`, plus a full `sprites` JSON
block printed to the console  - copy-paste it directly into your `classes.json`
entry's `"sprites"` dict.

**After running:** follow up immediately with `scaffold_class.py` (below) to
generate the `classes.json` stub, then pack with `gnx_pack_strips.py`.

---

### `scaffold_class.py` - generate a classes.json stub from detected sprites

Run this immediately after `export_class_sprites.py`, pointing at the same mod
folder. It scans `sprites/` for all folders matching known sprite key patterns
and writes a complete `classes.json` stub with every detected sprite pre-wired
and all clothing sections built.

```bash
python <tools>/scaffold_class.py \
  --name Barbarian \
  --prefix spr_h_barbarian \
  --mod-dir "<game>/GNX_mods/my_mod"
```

`--prefix` must match the `--dst` you used in `export_class_sprites.py`.

Output: `<mod-dir>/class_barbarian_scaffold.json`. Fill in the stat fields
(`fap_mul`, `bap_mul`, `raid_spawns`, etc.), then merge the object into your
`classes.json` array.

---

### `scaffold_cell.py` - generate a cell stub

Generates a `cells.json` stub for a new cell from scratch  - no existing sprites
needed. Defines the sprite folder naming convention and pre-wires all `mon_spr`
and layer refs so you know exactly which folders to create and fill.

```bash
python <tools>/scaffold_cell.py \
  --name "MY CELL" \
  --category breed \
  --cell-prefix my_cell \
  --mod-dir "<game>/GNX_mods/my_mod"
```

`--cell-prefix` is a short lowercase tag used in sprite folder names
(`spr_slot_{prefix}_*`, `spr_h_goblin_{prefix}_*`). After generating, the
script prints the full list of sprite folders to create under `sprites/`.

Output: `cell_my_cell_scaffold.json`. The stub omits `h_type` so GNX
hash-assigns a stable ID. Fill in `hand_x`/`hand_y`/`sp_x`/`sp_y` to match
your art, set `price`/`spawn_info`/`mon_types`, optionally add
`required_class`, then merge into `cells.json` and pack.

Pairs naturally with `scaffold_class.py` when adding a class + dedicated cell
together.

---

### `generate_class.py` - interactive classes.json generator

An alternative to `scaffold_class.py` for when you have no sprites yet or
prefer a guided questionnaire over a scan-based stub.

```bash
python <tools>/generate_class.py
```

Asks for class_id, override, has_hair, cell types used, stats, special sprites,
raid spawns, etc. Writes a standalone `class_<slug>.json` with a
fully-populated `sprites` dict (each entry with an explicit `folder`) and
`clothing_standard`/`big`/`tent` skeletons. Paste the resulting object into
your mod's `classes.json` array.

---

### `generate_cell.py` - interactive cells.json generator

An alternative to `scaffold_cell.py`, also handles vanilla patches.

```bash
python <tools>/generate_cell.py
```

Two modes:

- **Vanilla patch** (h_type 0–42, see §2): asks only for the four layer
  sprites and writes `physical.layers`  - nothing else is touched.
- **New cell** (h_type ≥ 43, see §5): full questionnaire  - name, category,
  mon_types, slot_type, price, spawn_info, optional `required_class`, h-scene
  toggle. Builds the complete `physical` block (layers, scr_idle/scr_h,
  hand positioning, splash VFX), `human_spr`, `mon_spr`, and a
  fully-populated `sprites` dict with correct frame counts (30/90 start,
  75/225 loop, matching RITUAL).

Writes a standalone `cell_<slug>.json` (or `patch_h<N>.json`). Paste the
resulting object into your mod's `cells.json` array. Advanced physical fields
(DAIRY/DRINK/tent/shrine-style mechanics) are not covered  - add those by hand
if needed; see [GNX_MODDING.md §9](GNX_MODDING.md#9-the-physical-block-how-a-cell-behaves).

---

### `check_mod.py` - find typos and wrong keys

`python <tools>/check_mod.py <your mod folder>` checks every JSON file of the mod against the schemas in `<tools>/schemas/`: unknown keys (usually typos, which GNX silently ignores) and wrong types. `build_mod.py` runs it for you. To get the same warnings while you type, see the modding guide, section 26.

### `build_mod.py` - pack + verify + deploy

Replaces the manual sprite-packing and deploy steps with one command. Use this
once your mod is working and you want a clean deployment to the game folder.

```bash
python <tools>/build_mod.py <mod_dir> <game_dir> [--dry-run] [--force] [--skip-pack]
```

`<mod_dir>` is your mod's folder (it contains `manifest.json`, `sprites/`,
etc.). `<game_dir>` is the game's install folder. If `<mod_dir>` is outside the
game, build_mod.py copies the mod to `<game_dir>/GNX_mods/<mod_id>/`. If it
already is that folder (the way this tutorial works), build_mod.py only checks
and packs it and copies nothing.

Steps it runs:

1. `gnx_pack_strips.py <mod_dir>`  - pack sprites (skip with `--skip-pack` if
   `strips/` is already current; add `--force` to repack everything).
2. Verify every `sprites` entry in `classes.json`/`cells.json` has a `strip`
   key  - warns on leftovers that would ship as fallback sprites.
3. Clean-rebuild `<game_dir>/GNX_mods/<mod_id>/` from `manifest.json`,
   the declared JSON files, and `strips/`. Source `sprites/` frames are not
   copied  - only packed strips go to the game. Skipped when `<mod_dir>` already
   is that folder.

Use `--dry-run` to preview what would be written without touching anything.
After deploying, relaunch the game and check `gnx_debug.txt` as in §6.
