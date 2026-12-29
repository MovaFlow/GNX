<img width="416" height="416" alt="gnx_logo" src="https://github.com/user-attachments/assets/ee2b9912-30fb-404c-b447-fe62f0832e9e" />

# GNX  - Goblin Nest Extender

> **Game version:** 1.40

GNX is a mod layer patched into `data.win` that lets you add custom content via JSON files: captive classes, dungeon cells, quest chains, raid encounters, boss mechanics, tool menus, and more. No GameMaker, no recompilation  - drop a folder into `GNX_mods/` and run.

---

## Features

**Classes & Sprites**  - custom captive classes with full sprite support: standard, big, and tent cell clothing layers, naked body layer overrides, goblin sprite overrides, patrol and ogre-touch sprites, unit icons, and special-class rendering. Hash-based ID auto-assignment means modders never pick IDs manually.

**Cells**  - custom dungeon cells with three sprite dispatch modes (`base+class` for clothing layers, `fixed` for cell-controlled sprites, `class_map` for per-class sprite dispatch), physical properties, class restrictions, birth mappings, and build-menu integration across all 8 categories. Multi-monster cells (2+ goblins per cell with per-slot species, offsets, and sprite overrides), locked cells gated behind quest rewards, and `by_class`/`by_mon_type` sprite overrides for fixed-mode cells. Own frame counts, intermissions, second walls and own ejaculation poses (`phase_3`) per cell; underground cells (big, standard or XL with `ug_size`). Cells with 2 or 3 captives (`physical.prisoners`), each with a monster of her own, sharing one (`place`, `shared_preg`) or with several (`places`, `preg_places`). Worker cells (`worker`): monsters from the floor come in to work for a while. Cell triggers run actions on cell events. Hash-based h_type assignment, automatic unlock migration on save load.

**Quests & Dialogs**  - event-driven quest chains with dialog popups, portrait sprites, 20+ condition types, side effects, dialogs with their own music, and multiple trigger hooks (post-raid, cell-built, per-frame). Full save/load persistence. Mods can also add pages to the in-game guide, in a MODS tab (`guide.json`).

**Custom Monster Types**  - mods add their own monster, such as a wolf, next to goblins, hobgoblins, tentacles and ogres (`monsters.json`): own name, raid strength, food, speed, raid skills and art, behaving like the game monster it is `like` until told otherwise. Saves keep custom types by name, and SPAWN, the raid window and the travel selector page through any number of types.

**Raid & Boss Mechanics**  - custom raid encounter pools with conditional spawning, AP overrides, per-encounter limits, post-raid cage escape behaviors, birth-class mapping (human class to goblin troop class per species), and tower boss support (modded classes as endgame tower bosses via `tower_boss_condition`).

**Tool System**  - mod-defined cheat/debug menus with 41 action types, keybind support (single keys, ranges, modifiers), toggle buttons with save-state persistence, guard conditions, and continuous effects. The same menu holds CAPTIVES, a guide to every captive class (her lore, what each monster type gives with her, her own cells), and DIALOGUE, a log of the dialogues seen in the save that plays them again.

**Sound & Voice**  - runtime-loaded moan voice banks and h-scene SFX (orgasm, plap, ejaculation, oral) via `sounds.json`, per-class voice assignment, positional 3D audio, and an in-game SOUND settings page (volume + frequency sliders). Cells can be silent (`"sfx_type": "none"`) or play a sound set of their own (`sfx_sets`). Sounds persist with the save.

**Items & Raid Loot**  - items of your own (`items.json`) given by quests and tools (`give_item`), raid loot per stage (also loot that drops on every raid with `repeat`, and a drop `chance`), tower lures and raid shop entries.

**Custom Props**  - custom decorative props (lamps, barrels, swords, etc.) via `props.json`. Props appear in the edit-mode menu, support custom sprites (SprRef-aware), random placement offsets, and horizontal flip. Orphaned props from removed mods are sanitized on load.

**Birth Sprites**  - modded classes can define custom birth/infant prop sprites per cell type and monster species via `birth_spr` in `classes.json`. Every captive counts how often she was bred and gave birth (`BRED n  BIRTHS n` in her hover window).

**Save Safety**  - mod removal sanitize system replaces orphaned cells and units with vanilla equivalents on load. No save corruption when removing mods.

**Performance**  - off-screen draw culling on slots, monsters, buttons, and empty cells (~3x fps on large saves; 12 to 35-38 FPS on a 74-floor endless tower), throttled ambient speaker scans, runtime sprite caching for fast reloads.

**Multi-Map Travel**  - map mods add whole new nests (`map`, `map_info`, `map_start` in `manifest.json`). A map button on the raid window's world map opens a travel menu; a pre-travel selector takes gold, food, troops and prisoners along, depending on the map's tier. Each map keeps its own state; unlocks are shared; maps can unlock later through a condition.

**Mod Menu**  - a MODS button on the main menu turns installed mods on and off (with `requires` dependencies between mods). Saves remember the mods they were made with: the load page warns when one is missing, and MATCH switches to exactly the mods a save was made with.

**Building & Nest Management**  - edit a whole floor from its starting pillar, the one every new floor comes with (FLOOR: style, props and CLEAR for every passage at once), copy a floor onto the empty floor below (COPY DOWN, at the normal build price), move floors up or down from that pillar, or straight to any place with MOVE (a number pad; the floors in between shift by one, and every floor shows its number while a slot menu is open), sort the prison (class, level, milk, fertility), turn a cell off (it keeps its captive, no monster comes in), six save slots (three per page), and grouped prop menus (by `category` or mod).

**Raid Variety**  - map mods can mark raid encounters that bring loot and quest progress but no captives (`map_info.no_capture`; bosses stay capturable).

**Atlas Packing**  - optional texture atlas system (`gnx_atlas_pack.py`) packs sprite strips into large atlas PNGs, cutting texture pages from hundreds to single digits, VRAM by ~45%, and boot time from 94s to 1.8s. Fully backwards-compatible: mods work with or without atlas.

**Self-Testing**  - a self-test suite plus a dispatch-routing check runs at boot and logs results to `gnx_debug.txt`.

---

## Installing GNX

### Standalone Installer (recommended)

1. Download `GNX_v<version>.exe` from the [Releases](https://github.com/MovaFlow/GNX/releases) page.
2. Place it next to `GoblinNest.exe` in your game folder.
3. Run it. GNX is installed. No mod manager, no downloads, no command line.

To **update**: the installer checks for new versions on launch and offers to update itself. You can also drop a newer exe in the same folder and run it  - it patches from your backup automatically.
To **uninstall**: run the exe and choose "Restore Backup".
To **install mods**: drag a mod `.zip` onto the exe.

### Via G3M (mod manager)

1. Install [G3M](https://github.com/y114git/G3M).
2. Add Goblin Nest as a custom game in G3M.
3. Download the GNX package and add it as a mod for Goblin Nest in G3M.
4. Activate it and launch from G3M.

### Verifying

On first boot, `gnx_debug.txt` is written to `%LOCALAPPDATA%\goblin_nest\gnx_debug.txt`. It should contain `[GNX-TEST] N/N passed`, followed by a `[GNX-TEST] DROUTE:` line with `0 FAIL`.

---

## Making Mods

A mod is a folder inside `<game>/GNX_mods/` containing a `manifest.json`. GNX auto-discovers and loads all such folders on startup, in alphabetical order.

```
GNX_mods/
  my_mod/
    manifest.json
    classes.json     ← optional
    cells.json       ← optional
    quests.json      ← optional
    tools.json       ← optional
    props.json       ← optional
    sounds.json      ← optional
    items.json       ← optional
    raids.json       ← optional
    sprites/         ← your per-frame PNGs (the packer turns them into strips/)
    strips/          ← packed sprite strips
    portraits/       ← quest dialog portraits
    sounds/          ← .ogg voice + sfx clips
    lang/            ← optional translations
```

**Docs:**
- [`docs/TUTORIAL.md`](docs/TUTORIAL.md)  - step-by-step walkthrough, from skeleton mod to custom class and cell.
- [`docs/GNX_MODDING.md`](docs/GNX_MODDING.md)  - full field-by-field reference for every JSON block.
- [`docs/QUESTS_SCHEMA.md`](docs/QUESTS_SCHEMA.md)  - quest/dialog system reference (events, triggers, conditions).
- [`GNX/example_mod/`](GNX/example_mod/)  - a reference mod showcasing every JSON feature (classes, cells, quests, tools, sounds, raid stages, a map, vanilla patches). Schema-complete; sprite/audio paths are placeholders.

**Tools** (in `tools/`, require Python 3.9+ and `pip install Pillow`):

| Script | Purpose |
|--------|---------|
| `scaffold_class.py` | Generate a `classes.json` stub from detected sprite folders |
| `scaffold_cell.py` | Generate a `cells.json` stub for a new cell |
| `generate_class.py` | Interactive `classes.json` generator |
| `generate_cell.py` | Interactive `cells.json` generator (also handles vanilla patches) |
| `export_class_sprites.py` | Copy + rename a vanilla class's sprites as a starting point |
| `gnx_pack_strips.py` | Pack per-frame PNG folders into sprite strips |
| `gnx_atlas_pack/gnx_atlas_pack.py` (or `gnx_atlas_pack.exe`) | Pack a mod's strips into atlas pages (less video memory) |
| `check_mod.py` | Find typos and wrong keys in a mod's JSON files |
| `build_mod.py` | Pack sprites, verify, and deploy a mod to the game folder |

---

## Compatibility

GNX targets game version **1.40** and still loads mods made for 1.38 and 1.39. Mods declare which versions they support in `manifest.json`  - a mod that lists none of the accepted versions is not loaded, and the **Mod loading problem(s)** window at startup says so.

---

## In-Game Debug Tools

GNX adds a **DEBUG** entry to the Settings menu. This provides framework-level toggles (perf logging, verbose debug logging, capture 100%, free floor copies) and any mod-defined tool buttons.

Mods can define custom tools, keybinds, and toggles via `tools.json`. See [`docs/GNX_MODDING.md`](docs/GNX_MODDING.md) for details.

---

## Development

The changes against the vanilla game are in [`GNX/diffs/`](GNX/diffs/) in this repository. The full GML source
of the files GNX changes is available on request. To get a feature of your fork merged into GNX, see
[`docs/CONTRIBUTING.md`](docs/CONTRIBUTING.md).

---

## License

GNX (code, tools, docs) is licensed under the Mozilla Public License 2.0
with the Commons Clause condition ([LICENSE](LICENSE)). You may use, modify,
fork and share GNX. If you distribute GNX or a modified version, the source of
the GNX files you changed must be available under the same terms.
You may not sell GNX, or a product or service whose value comes mainly from GNX.

Mods built for GNX (JSON, art, sounds) are not covered by this license and
belong to their authors, unless they copy GNX code or files.

Not covered either: Goblin Nest code and assets (c) BadColor, including the
vanilla lines in GNX/diffs/, and third-party content credited in CREDITS.md,
which keeps its authors' terms.

GNX art (GNX/GNX_assets/) is licensed under CC BY-NC-SA 4.0.
GNX/example_mod/ and tools/schemas/ are released under CC0: copy them freely
as a starting point for your mod.

Contributions are accepted under the same terms.

---

## Credits

All credit goes to @BadColor for making this game. Go support the developer:
[Steam](https://store.steampowered.com/app/3782910/Goblin_Nest/) | [Itch.io](https://badcolor.itch.io/goblin-nest) | [Discord](https://discord.gg/7HEAnEmyW2)

GNX is built with contributions from @Mav, @nevereverever, @kazull, @Jadwick, @Radeonix, and @Sokarg.
See [CREDITS.md](CREDITS.md) for full details.

## Coffee
GNX is and will always be free.
If you really like GNX and want to say thank you in some way, [coffee for me please](https://patreon.com/MovaFlow).
