# Contributing a feature to GNX

This guide is for people who forked GNX and want a feature merged back into it.

Before you start, check whether you need a fork at all. Most content (classes, cells, quests, raids, props,
sounds, maps, monster types) is JSON in a mod folder, see [GNX_MODDING.md](GNX_MODDING.md). A fork is for
changes to GNX itself: a new key, a new screen, a fix in the framework.

## 1. Talk first

Post your idea in the GNX thread on the [Goblin Nest Discord](https://discord.gg/7HEAnEmyW2) or open a GitHub
issue before you write code. Say what a modder or player gets and which part of GNX it touches. Someone may
already be working on it, or there may be a simpler way with keys that exist.

## 2. Get the sources

The repository does not hold the GML source. GNX is patched into the game's decompiled code, and that code
belongs to BadColor, so only the changes are public (`GNX/diffs/`, `GNX/gnx.patch`).

Ask for the sources zip of the latest release, `GNX_<version>_sources.zip` (for example
`GNX_1.5.6_sources.zip` for the tag `v1.5.6`). Two ways:

- open a GitHub issue with the **Sources request** template, or
- ask MovaFlow in the GNX thread on Discord.

The zip holds `gml/` (every file GNX changes, with comments), `GNX_assets/`, `install_foundation.csx` and
`GNX_SOURCE_MAP.md`. Its sha256 is listed in the GitHub release notes of that version: check it before you
start.

Most of the code in `gml/` is BadColor's decompiled game code, which is not ours to share. Do not publish the zip
or the files in it, and do not commit them; only your changes go into the pull request, as a patch (section 7).

Set up your fork:

1. Clone your fork.
2. Unzip the zip's `gml/` folder twice: into `GNX/gml/` (you edit this one) and into `GNX/gml_base/` (you never
   touch it; it is the base of your patch).
3. Add `GNX/gml_base/` to `.git/info/exclude`. `GNX/gml/` is already in `.gitignore`.
4. Branch from the release tag the zip was made for (`git switch -c <feature> v<version>`), not from a later
   `main`, and check that `GNX/GNX_assets/` and `GNX/install_foundation.csx` match the zip.

## 3. Find your way in the code

- `docs/GNX_SOURCE_MAP.md` lists every GNX function and its file.
- GNX's own code lives in `gml_GlobalScript_s_gnx_<topic>.gml` (content, cells, props, mods, travel, raid,
  quests, items, tools, sound, draw, nest, util, art, tests, harness). Every other file is a vanilla script
  with GNX hooks in it.
- The decompiler removed the game's enum names: they read `UnknownEnum.Value_N`. Each file ends with its own
  copy of `enum UnknownEnum`; a file that uses a new value needs it in its own copy.

**Hotspots: talk first.** These functions have the most branches in GNX (cyclomatic complexity 50 to 106) and
most mods go through them, so a small change can break content far from your feature. Before changing one, say
so in your issue or Discord post; your pull request then needs a scenario that runs the branch you changed.

**Complexity ratchet.** `python tools/gml_complexity.py --check` counts the branches of every GNX function. A
new function may have at most 30; a function already over 30 (listed in `tools/gml_complexity_baseline.json`)
may not grow. If you need more, split the function into helpers. Making one smaller is welcome: run
`--update` to lock the lower number in.

| Function | File | What it does |
|----------|------|--------------|
| `scr_gnx_patch_cell` | `s_gnx_content` | applies a mod's patch to a vanilla or GNX cell |
| `gnx_resolve_sprite_raw` | `s_gnx_content` | turns a mod's sprite reference into a sprite |
| `gnx_floor_copy_down` | `s_gnx_nest` | the floor edit COPY DOWN |
| `scr_gnx_load_mod` | `s_gnx_mods` | loads one mod folder |
| `scr_gnx_eval_condition` | `s_gnx_quests` | every quest, unlock and map condition |
| `gnx_replace_one` | `s_gnx_draw` | sprite replacement and swaps |
| `scr_gnx_load_quests` | `s_gnx_quests` | reads quests.json |
| `scr_gnx_apply_map_start` | `s_gnx_travel` | a map's first visit (`map_start`) |

## 4. Rules for GML changes

These come from bugs that already happened once.

- **New functions** go in the topic file they belong to. A new file starts with `// GNX: <topic>` and ends with
  its own `enum UnknownEnum` copy.
- **Vanilla files:** change as few lines as you can, and mark each hook with a short comment that says what
  GNX does there. Every changed line ends up in the public patch.
- **Players without your feature** must see no change: same saves, same screens, same behaviour. Add new save
  fields only when they are used, and read old saves without them.
- **JSON:** `json_parse` turns `true` into the number 1. Read flags with `gnx_json_num(value, 0) != 0` and report
  a bad value with `gnx_report_mod_error`, never crash on it.
- **Optional arguments:** a named argument (`arg0`...) cannot be left out by a caller. Use `argument[]` and
  `argument_count`.
- **Sprites** are references: check them with `sprite_exists()`, never `is_real()`.
- **ds_map writes:** `map[? key] = value` crashes in this runtime. Use `ds_map_add` or `ds_map_replace`.
- **Struct keys:** the compiler has no `s[$ "key"]`. Use `variable_struct_get` and `variable_struct_set`.
- **Logging:** never open `gnx_debug.txt` per line. Use `gnx_log_open`, `gnx_log_write`, `gnx_log_writeln`,
  `gnx_log_close`. High-frequency traces go behind `global.gnx_debug_verbose`.
- **Tool actions:** each `tools.json` action type is one function, `gnx_tool_act_<type>(action, mod)` in
  `s_gnx_tools`; `scr_gnx_exec_tool_action` finds it by name. A new type also goes in the known list of test T37
  (`s_gnx_tests`), which fails the boot when a listed type has no function.
- **Quest conditions:** the same: each condition type is one function, `gnx_condition_<type>(condition, mod,
  quest, objective)` in `s_gnx_quests`, returning true or false. A new type also goes in `gnx_cond_required` (its
  required keys) and `gnx_cond_types`; test T28 fails the boot when a listed type has no function.
- **UI:** GNX buttons and windows use interact types 9000 and up. Low numbers belong to the game.
- **Singletons:** never destroy `obj_np.obj_raid` or the dungeon HUD button groups in a cleanup. Other code
  keeps references to them.
- **Text files:** UTF-8, LF line ends.

New images go in `GNX/GNX_assets/` as PNG; the patcher adds each one as a sprite named `spr_<file name>`. Its
origin is (0, 0) unless you add it to the origin rules in `install_foundation.csx` (they copy the origin of a
vanilla sprite).

## 5. Build and test

The test harness runs on **Windows only** (it drives the game's window and the Windows build of UTMT). You need:

- Python 3 with `psutil` (`py -m pip install psutil`);
- the UTMT CLI v0.9.2.0: download `UTMT_CLI_v0.9.2.0-Windows.zip` from the
  [UndertaleModTool 0.9.2.0 release](https://github.com/UnderminersTeam/UndertaleModTool/releases/tag/0.9.2.0)
  and unzip it into `UTMT_CLI_v0.9.2.0-Windows/` at the repo root (or pass `--utmt <path to UndertaleModCli.exe>`);
- an unpatched copy of Goblin Nest 1.40, Steam or itch. `--init` checks its `data.win` against the vanilla
  checksums the installer knows and refuses anything else (a GNX-patched game, an older version).

Set up the test copy of the game once (it copies the exe and `data.win` into `harness_game/`, which git ignores):

```powershell
py tools/gnx_test.py --init "D:\Games\Goblin Nest"
```

Then, after every GML change:

```powershell
py tools/gnx_test.py
```

It patches your `GNX/gml` into the test copy, boots the game minimized and prints a verdict: 0 is a pass, 2 is
a compile error (the UTMT error is printed), 4 is a crash (the game's error text is printed).

Scenarios play the game through scripted steps (`tools/scenarios/*.json`, test mods in
`tools/scenarios/mods/`). Run them with:

```powershell
py tools/gnx_test.py --all --quick
```

Some scenarios (27 at the time of writing) need save fixtures, and 15 need community mods, that are not in
the repository (they come from
players' saves and other people's mods). On your machine they report SKIP, not FAIL. So the bar for a pull
request is:

- **no FAIL** in `--all --quick`, and the PASS and SKIP counts written in the pull request;
- the maintainer runs the full suite, with the private fixtures and mods, before merging.

Your feature needs its own scenario, with its own small test mod when it adds JSON keys. Break your code on
purpose once and check that the scenario fails; a test that cannot fail proves nothing.

## 6. Document it

- `docs/GNX_MODDING.md`: every new key, with a short example, a table row per key and what happens with a bad
  value. Write for modders, not programmers.
- `CHANGELOG.md`: one line under `## Unreleased`, in `### New Features` or `### Bug Fixes`.
- `GNX/example_mod/` and `tools/schemas/` when you add JSON keys a modder can use.

## 7. Open the pull request

Make the patch of your GML changes, from `GNX/` (create the repo's `contrib/` folder first):

```powershell
git diff --no-index --output=../contrib/<feature>.patch gml_base gml
```

Use `--output` rather than `>`: Windows PowerShell 5.1 writes `>` as UTF-16, which no tool can apply.

Open the file and check that it holds only your changes. GitHub fills in a checklist when you open the pull
request: keep it and tick what you did. An automatic check rejects pull requests that add decompiled game
code, game data (`*.win`), saves, archives or binaries, that edit `GNX/diffs/` or `GNX/gnx.patch`, or whose
`contrib/*.patch` is not UTF-8 with LF line ends. You can run it yourself:
`python tools/check_pr.py --base origin/main`.

The pull request contains:

- `contrib/<feature>.patch`
- your changes to tracked files: docs, CHANGELOG, scenarios, test mods, `GNX_assets`, `install_foundation.csx`,
  tools
- in the description: what the feature does, the sources zip you started from, the scenarios you ran and their
  result

Do not edit `GNX/diffs/` or `GNX/gnx.patch`: they are made from the full sources. The maintainer applies your
patch to the commented sources, regenerates them, runs the whole suite and removes `contrib/` before the merge.

If GNX has a newer release by then, you may be asked to rebase: put the new sources zip's `gml/` into both
`GNX/gml/` and `GNX/gml_base/`, apply your patch from the repo root, fix the parts it could not place
(`*.rej` files) and make the patch again:

```powershell
git apply -p2 --directory=GNX/gml --reject contrib/<feature>.patch
```

## Reviewing pull requests (maintainers)

A pull request can change code that runs on the reviewer's machine (Python tools started by the harness, the
C# patcher `GNX/install_foundation.csx` run by UTMT with full .NET access, the installer build, `*.bat` files,
scenario `call` steps that run any GML function) and code that ships to every player (the GML patch, assets).
`.github/CODEOWNERS` requests the maintainer's review on all of it. Before running anything from the branch:

1. Wait for the `checks` workflow. A red `guard` job means the pull request carries files that must not be
   merged; ask for a fix, do not merge around it.
2. Read the whole diff of `tools/`, `GNX/install_foundation.csx`, `gnx-installer/`, `*.bat`, `.github/` and
   `contrib/*.patch`. Any network access, file access outside the repo or `harness_game/`, process start or
   obfuscated text is a stop.
3. Never take a binary from a pull request. Binaries in the repo (`tools/gnx_atlas_pack/dist/`) are rebuilt
   from source by the maintainer.
4. Run the harness on an outside branch only after steps 1 and 2, preferably under a separate Windows user or
   in a VM, never with the release signing or GitHub credentials in reach.
5. Apply `contrib/<feature>.patch` to the full commented sources
   (`git apply -p2 --directory=GNX/gml contrib/<feature>.patch`), run `py tools/gnx_test.py --all` with the
   private fixtures and mods, and regenerate `GNX/diffs/` and `GNX/gnx.patch` with `python tools/regen_patches.py`.
6. Merge locally, not with the GitHub merge button: bring the branch into `main` (`gh pr checkout <n>`, then
   merge or squash it into `main`), remove `contrib/`, commit the regenerated patches and push `main`. Then close
   the pull request with a link to the merge commit. Do not push the regenerated patches to the contributor's
   branch: the guard would see `GNX/diffs/` changed in a pull request opened by someone else and fail it.

## License

Contributions are accepted under the same terms as GNX: MPL 2.0 with the Commons Clause for code, tools and
docs, CC BY-NC-SA 4.0 for art in `GNX/GNX_assets/`. See the License section of the [README](../README.md).
Contributors are credited in [CREDITS.md](../CREDITS.md).
