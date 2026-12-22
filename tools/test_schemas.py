#!/usr/bin/env python3
"""Self-check of tools/schemas/ and tools/check_mod.py.

    python tools/test_schemas.py

1. Every mod under GNX/example_mod, tools/scenarios/mods and harness_game/test_mods (the local
   community mods, when present) checks clean, apart from the deliberately broken entries in EXPECTED.
2. A misspelled key is caught in each file type (one typo per type, in a temporary copy).
3. Each schema has a property for every key its loader reads (variable_struct_exists in the GNX GML,
   when GNX/gml is present), apart from GML_ONLY (internal fields that are not written in mod files).
Exit 0 = all good.
"""
import copy
import glob
import json
import os
import re
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import check_mod  # noqa: E402

# deliberately broken test-mod entries: (mod folder name, file name, path) -> they must be reported
EXPECTED = {
    ("ophelia", "quests.json", "triggers[1]"),  # a community mod writes a key GNX ignores
    ("harness_lang", "de.json", "LANG CELL"),
    ("harness_map_nocap", "manifest.json", "map_info.no_capture[3].stage"),
    ("harness_map_start", "manifest.json", "map_start.troops[3].type"),
    ("harness_map_typo", "manifest.json", "map_info.travel"),  # "nnone": a mod error on purpose
    ("harness_celldisable_bad", "manifest.json", "disabled_cells[3]"),  # a map with no list: a mod error on purpose
    ("harness_celldisable_notlist", "manifest.json", "disabled_cells"),  # a number, not a list: a mod error on purpose
    ("harness_props_bad", "props.json", "props[0].category"),
    ("harness_guide", "guide.json", "[13].pages[0]"),  # F82: a page without text, a mod error on purpose
    ("harness_music_drop", "sounds.json", "music.drop_vanilla[2]"),  # track 4: a mod error on purpose
    ("harness_ext_variants", "cells.json", "[0].extend"),  # extend by number with sprite_variants: a mod error on purpose
    ("harness_milker", "cells.json", "[0].triggers.every[1].frames"),  # a 30-frame timer: a mod error on purpose
    ("harness_quest_portrait", "quests.json", "events.talk.dialog[1].portrait"),
    ("harness_f92_shared", "cells.json", "[6].physical.shared_preg"),  # F92: an unknown shared_preg, a mod error on purpose  # an undeclared key: the Lilith fallback on purpose
    ("harness_bad_spr", "cells.json", "[0].human_spr.phase_1.spr_array"),
    ("harness_type_mav", "monsters.json", "mavbad"),  # an unknown key inside a type entry is still reported
    ("harness_type_voice_bad", "sounds.json", "ambience.species"),  # ambience.species as a list: a mod error on purpose
    ("harness_f3_lures_bad", "items.json", "items[0].tower_lure.chance"),  # broken on purpose: chance 150
    ("harness_f3_lures_bad", "items.json", "items[1].tower_lure.guaranteed"),  # guaranteed 7
    ("harness_f3_lures_bad", "items.json", "items[3].shop.charges"),  # charges 0
    ("harness_f4_tower", "quests.json", "events.every_frac.completion"),  # value 2.5
    ("harness_f4_tower", "quests.json", "events.climb_text.completion"),  # value "abc"
    ("harness_f4_tower", "quests.json", "events.climb_ok.completion"),  # "3": the game reads it, the schema wants a number
    ("harness_spawn_bad", "cells.json", "[0].spawn_info"),
    ("harness_itemcost", "cells.json", "[1].item_price[1].item"),  # broken on purpose: item 5 (a blueprint)
    ("harness_itemcost", "cells.json", "[2].item_price"),  # broken on purpose: an object, not a list
    ("harness_mav1505", "classes.json", "[2].milk_lvl"),
    ("harness_mav1515", "cells.json", "[1].h_type"),
    ("harness_mav1505", "quests.json", "events.count_no_h.completion"),
    ("harness_mav1505", "quests.json", "events.hook_object.completion_hook"),
    ("harness_mav1505", "quests.json", "events.text_cond.completion"),
    ("harness_mav1505", "quests.json", "triggers[0].conditions[0]"),
    ("harness_mav1505", "quests.json", "triggers[0].conditions[1]"),
    ("moan_mod", "manifest.json", "(top)"),  # community mod: "display_name", which GNX never reads
    ("harness_art_atlas_trip", "manifest.json", "monster_art.goblin.world.walk"),  # a world file named like an atlas entry: the warning, on purpose
    ("harness_art_replace_atlas", "manifest.json", "monster_art.goblin.world.walk"),
    ("harness_art_replace_atlas", "manifest.json", "monster_art.goblin.world.idle"),
    ("harness_art_bad", "cells.json", "[16].monster_art"),  # a monster_art that is a number: a mod error on purpose
    ("harness_art_bad", "cells.json", "[38].mon_types[0]"),  # a mon_types entry that is a text, on purpose
    ("harness_quest_keys", "quests.json", "events.no_type"),  # quest_missing_keys: an event without type, on purpose
    ("harness_quest_keys", "quests.json", "triggers[0].conditions[0]"),  # gold_gte without value, on purpose
    ("harness_quest_keys", "quests.json", "triggers[1].conditions[0].type"),  # misspelled condition type, on purpose
    # harness_type_bad: one break per bad entry the schema can see (goblin, wolf and hob are only seen by the loader)
    ("harness_type_bad", "monsters.json", "(top)"),  # 'Bad Name'
    ("harness_type_bad", "monsters.json", "nolike"),
    ("harness_type_bad", "monsters.json", "dragon.like"),
    ("harness_type_bad", "monsters.json", "glutton.food"),
    ("harness_type_bad", "monsters.json", "weak.stat"),
    ("harness_type_bad", "monsters.json", "slow.speed"),
    ("harness_type_bad", "monsters.json", "slow.speed[0]"),
    ("harness_type_bad", "monsters.json", "typo"),
    ("harness_type_bad", "monsters.json", "notobj"),
    ("harness_type_bad", "monsters.json", "badrange.range[1][0]"),
    ("harness_type_bad", "monsters.json", "badskill.skills[3]"),
    ("harness_type_bad", "monsters.json", "badart.icon"),
    ("harness_type_bad", "monsters.json", "badart.heads"),
    ("harness_type_bad", "monsters.json", "badart.infant_head"),
    ("harness_type_bad", "cells.json", "[0].mon_types[0]"),  # a mon_types number 4: custom types are named, on purpose
    # harness_cell_triggers_bad: one break per bad trigger key / side effect, each a mod error on purpose
    ("harness_cell_triggers_bad", "cells.json", "[0].triggers"),  # on_nope
    ("harness_cell_triggers_bad", "cells.json", "[0].triggers.on_mon_enter"),
    ("harness_cell_triggers_bad", "cells.json", "[0].triggers.harness_cell_triggers_bad:never[0].from"),
    ("harness_cell_triggers_bad", "cells.json", "[0].triggers.core:mon_exit[0].side_effects[0].event"),
    ("harness_cell_triggers_bad", "cells.json", "[0].triggers.core:mon_exit[0].side_effects[2].op"),
}
# real problems found in community mods, reported and waiting for their authors: exact paths, so a new
# problem in the same files still fails the test
KNOWN = {
    ('Emira', 'quests.json', 'triggers[2]'),
    ('Jezebel', 'classes.json', '[0]'),
    ('cowgirls', 'classes.json', '[0]'),
    ('cowgirls', 'classes.json', '[0].naked_standard.phase_1.leg_any'),
    ('cowgirls', 'classes.json', '[0].naked_standard.phase_2.leg_any'),
    ('cowgirls', 'classes.json', '[0].naked_tent.phase_1.leg_any'),
    ('cowgirls', 'classes.json', '[0].naked_tent.phase_2.leg_any'),
    ('cowgirls', 'classes.json', '[0].naked_tent.phase_4.leg_any'),
    ('heroine_conquest', 'cells.json', '[0]'),
    ('heroine_conquest', 'cells.json', '[1]'),
    ('heroine_conquest', 'classes.json', '[0]'),
    ('heroine_conquest', 'classes.json', '[1]'),
    ('heroine_conquest', 'quests.json', 'events.azure_intro.dialog[0]'),
    ('heroine_conquest', 'quests.json', 'events.azure_intro.dialog[1]'),
    ('heroine_conquest', 'quests.json', 'events.azure_intro.dialog[2]'),
    ('heroine_conquest', 'quests.json', 'events.azure_quest'),
    ('heroine_conquest', 'quests.json', 'events.azure_win.dialog[0]'),
    ('heroine_conquest', 'quests.json', 'events.azure_win.dialog[1]'),
    ('heroine_conquest', 'quests.json', 'events.mel_intro.dialog[0]'),
    ('heroine_conquest', 'quests.json', 'events.mel_intro.dialog[1]'),
    ('heroine_conquest', 'quests.json', 'events.mel_intro.dialog[2]'),
    ('heroine_conquest', 'quests.json', 'events.mel_quest'),
    ('heroine_conquest', 'quests.json', 'events.mel_win.dialog[0]'),
    ('heroine_conquest', 'quests.json', 'events.mel_win.dialog[1]'),
    ('py_more_cells_mod', 'cells.json', '[3].mon_spr_hob_p0.loop.body'),
    ('py_more_cells_mod', 'cells.json', '[3].mon_spr_hob_p0.start.body'),
    ('py_more_cells_mod', 'cells.json', '[3].mon_spr_hob_p1.loop.body'),
    ('py_more_cells_mod', 'cells.json', '[3].mon_spr_hob_p1.start.body'),
    ('py_more_cells_mod', 'cells.json', '[3].mon_spr_hob_p2.loop.body'),
    ('py_more_cells_mod', 'cells.json', '[3].mon_spr_hob_p2.start.body'),
    ('py_more_cells_mod', 'cells.json', '[3].mon_spr_p0.loop.body'),
    ('py_more_cells_mod', 'cells.json', '[3].mon_spr_p0.start.body'),
    ('py_more_cells_mod', 'cells.json', '[3].mon_spr_p1.loop.body'),
    ('py_more_cells_mod', 'cells.json', '[3].mon_spr_p1.start.body'),
    ('py_more_cells_mod', 'cells.json', '[3].mon_spr_p2.loop.body'),
    ('py_more_cells_mod', 'cells.json', '[3].mon_spr_p2.start.body'),
    ('shiny_cleric', 'classes.json', '[0].carry_base_spr'),
    ('shiny_cleric', 'classes.json', '[0].naked_standard.phase_1.leg_1'),
    ('shiny_cleric', 'classes.json', '[0].naked_standard.phase_1.leg_2'),
    ('shiny_cleric', 'classes.json', '[0].naked_standard.phase_2.leg_1'),
    ('shiny_cleric', 'classes.json', '[0].naked_standard.phase_2.leg_2'),
    ('shiny_cleric', 'classes.json', '[0].naked_tent.phase_1.leg_1'),
    ('shiny_cleric', 'classes.json', '[0].naked_tent.phase_1.leg_2'),
    ('shiny_cleric', 'classes.json', '[0].naked_tent.phase_2.leg_1'),
    ('shiny_cleric', 'classes.json', '[0].naked_tent.phase_2.leg_2'),
    ('shiny_cleric', 'classes.json', '[0].naked_tent.phase_4.leg_1'),
    ('shiny_cleric', 'classes.json', '[0].naked_tent.phase_4.leg_2'),
    ('shiny_knight', 'classes.json', '[0].carry_base_spr'),
    ('shiny_knight', 'classes.json', '[0].naked_standard.phase_1.leg_1'),
    ('shiny_knight', 'classes.json', '[0].naked_standard.phase_1.leg_2'),
    ('shiny_knight', 'classes.json', '[0].naked_standard.phase_2.leg_1'),
    ('shiny_knight', 'classes.json', '[0].naked_standard.phase_2.leg_2'),
    ('shiny_knight', 'classes.json', '[0].naked_tent.phase_1.leg_1'),
    ('shiny_knight', 'classes.json', '[0].naked_tent.phase_1.leg_2'),
    ('shiny_knight', 'classes.json', '[0].naked_tent.phase_2.leg_1'),
    ('shiny_knight', 'classes.json', '[0].naked_tent.phase_2.leg_2'),
    ('shiny_knight', 'classes.json', '[0].naked_tent.phase_4.leg_1'),
    ('shiny_knight', 'classes.json', '[0].naked_tent.phase_4.leg_2'),
    ('shiny_peasant', 'classes.json', '[0].carry_base_spr'),
    ('shiny_peasant', 'classes.json', '[0].naked_standard.phase_1.leg_1'),
    ('shiny_peasant', 'classes.json', '[0].naked_standard.phase_1.leg_2'),
    ('shiny_peasant', 'classes.json', '[0].naked_standard.phase_2.leg_1'),
    ('shiny_peasant', 'classes.json', '[0].naked_standard.phase_2.leg_2'),
    ('shiny_peasant', 'classes.json', '[0].naked_tent.phase_1.leg_1'),
    ('shiny_peasant', 'classes.json', '[0].naked_tent.phase_1.leg_2'),
    ('shiny_peasant', 'classes.json', '[0].naked_tent.phase_2.leg_1'),
    ('shiny_peasant', 'classes.json', '[0].naked_tent.phase_2.leg_2'),
    ('shiny_peasant', 'classes.json', '[0].naked_tent.phase_4.leg_1'),
    ('shiny_peasant', 'classes.json', '[0].naked_tent.phase_4.leg_2'),
    ('harness_raid_badpos', 'raids.json', 'stages[5].levels'),  # 10 levels on purpose (the loader keeps 9)
}

# one typo per file type: (file kind, json path to an object in a known-good file, key to misspell)
TYPOS = [
    ("manifest", "GNX/example_mod/manifest.json", [], "compatible_game_versions"),
    ("sounds", "tools/scenarios/mods/harness_music/sounds.json", ["music"], "tracks"),
    ("props", "tools/scenarios/mods/harness_props/props.json", ["props", 0], "position"),
    ("items", "tools/scenarios/mods/harness_items/items.json", ["loot", 0], "stage"),
    ("raids", "tools/scenarios/mods/harness_raid_a/raids.json", ["stages", 0], "raid_time"),
    ("quests", "tools/scenarios/mods/harness_quests/quests.json", ["events", "q_gold"], "completion_hook"),
    ("tools", "GNX/example_mod/tools.json", ["categories", 0], "label"),
    ("classes", "GNX/example_mod/classes.json", [0], "has_hair"),
    ("classes", "GNX/example_mod/classes.json", [0, "clothing_standard", "phase_1"], "leg_1"),
    ("cells", "GNX/example_mod/cells.json", [0], "category"),
    ("cells", "GNX/example_mod/cells.json", [0, "physical"], "max_mon_num"),
    ("cells", "GNX/example_mod/cells.json", [0, "mon_spr", "loop"], "body"),
    ("monsters", "tools/scenarios/mods/harness_type_a/monsters.json", ["wolf"], "like"),
]


def corpus():
    dirs = ["GNX/example_mod"] + glob.glob("tools/scenarios/mods/*") + glob.glob("harness_game/test_mods/*") + glob.glob("harness_game/test_mods/*/*")
    return [Path(d) for d in dirs if (ROOT / d / "manifest.json").exists()]


def test_corpus(js):
    got = []
    for mod in corpus():
        check_mod.check_mod(ROOT / mod, js, lambda p, where, msg, b: got.append((Path(p), where, msg)))
    seen = set()
    bad = []
    for p, where, msg in got:
        key = (p.parent.name if p.parent.name != "lang" else p.parent.parent.name, p.name, where)
        if key in EXPECTED:
            seen.add(key)
        elif key in KNOWN:
            pass
        else:
            bad.append(f"  unexpected: {p}: {where}: {msg}")
    present = {m.name for m in corpus()}  # community mods (harness_game/test_mods) are local only, e.g. in CI
    missing = [k for k in EXPECTED - seen if k[0] in present]
    bad += [f"  not reported any more: {k}" for k in missing]
    print(f"corpus: {len(corpus())} mods, {len(got)} problem(s), {len(bad)} unexpected")
    return bad


def test_typos(js):
    bad = []
    for kind, rel, path, key in TYPOS:
        data = json.loads((ROOT / rel).read_text(encoding="utf-8-sig"))
        obj = data
        for part in path:
            obj = obj[part]
        assert key in obj, (rel, path, key)
        obj[key[:-1] + key[-1] * 2] = obj.pop(key)  # "stage" -> "stagee"
        with tempfile.TemporaryDirectory() as tmp:
            f = Path(tmp) / Path(rel).name
            f.write_text(json.dumps(data), encoding="utf-8")
            got = []
            check_mod.check_file(f, kind, js, lambda p, where, msg, b: got.append(msg))
        if not any("unknown key" in m for m in got):
            bad.append(f"  typo not caught: {kind} {rel} {key}")
    print(f"typos: {len(TYPOS)} file types, {len(bad)} missed")
    return bad


def test_art_checks(js):
    """check_mod: a monster_art file name that names no file; a world file with the name of an atlas entry"""
    bad = []

    def run(manifest, files=None, atlas=("spr_atlas_case",)):
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            (d / "manifest.json").write_text(json.dumps(dict({"name": "t", "version": "1", "compatible_game_versions": ["1.40"]}, **manifest)), encoding="utf-8")
            for name, data in (files or {}).items():
                (d / name).write_text(json.dumps(data), encoding="utf-8")
            if atlas is not None:
                (d / "atlas").mkdir()
                (d / "atlas" / "uv.json").write_text(json.dumps({"entries": {n: {} for n in atlas}}), encoding="utf-8")
            got = []
            check_mod.check_mod(d, js, lambda p, where, msg, b: got.append((where, msg, b)))
            return got

    def world(**parts):
        return {"goblin": {"world": parts}}

    got = run({"monster_art": "nope.json"})
    if not any(w == "monster_art" and "does not exist" in m and not b for w, m, b in got):
        bad.append(f"  monster_art naming a missing file not reported: {got}")
    # a monster_art file that is not JSON, or JSON that is not an object: blocking, as check_file does for the data files
    with tempfile.TemporaryDirectory() as tmp:
        d = Path(tmp)
        (d / "manifest.json").write_text(json.dumps({"name": "t", "version": "1", "compatible_game_versions": ["1.40"], "monster_art": "ma.json"}), encoding="utf-8")
        for label, text, want in (("invalid JSON", "{not json", "cannot be read as JSON"), ("a list", "[1, 2]", "must be a JSON object")):
            (d / "ma.json").write_text(text, encoding="utf-8")
            got = []
            check_mod.check_mod(d, js, lambda p, where, msg, b: got.append((Path(p).name, msg, b)))
            if not any(n == "ma.json" and want in m and b for n, m, b in got):
                bad.append(f"  monster_art file with {label} not reported as blocking: {got}")
        (d / "ma.json").write_text('{"goblin": {"world": {},},}', encoding="utf-8")  # trailing commas are legal
        got = []
        check_mod.check_mod(d, js, lambda p, where, msg, b: got.append(msg))
        if got:
            bad.append(f"  a monster_art file with trailing commas was reported: {got}")
    if run({"monster_art": "ma.json"}, {"ma.json": world(walk="x/other.png")}):
        bad.append("  a monster_art file that exists was reported")
    forms = {"string": "world/spr_atlas_case.png", "strip": {"strip": "a/SPR_Atlas_Case.png", "frames": 1}, "path": {"path": "spr_atlas_case.png"},
             "frames": {"frames": ["f/spr_atlas_case.png", "f/b.png"]}, "folder": {"folder": "x/spr_atlas_case"}}
    for name, v in forms.items():
        got = run({"monster_art": world(walk=v)})
        if not any(w == "monster_art.goblin.world.walk" and "spr_atlas_case" in m and "atlas" in m and not b for w, m, b in got):
            bad.append(f"  world {name} form named like an atlas entry not warned: {got}")
    got = run({"monster_art": world(walk="world/spr_atlas_case.png")}, atlas=("Spr_Atlas_Case",))  # the atlas entry has capitals, the file does not
    if not any("atlas" in m for w, m, b in got):
        bad.append(f"  an atlas entry and a world file that differ only in case not warned: {got}")
    got = run({"monster_art": "ma.json"}, {"ma.json": world(walk="world/spr_atlas_case.png")})
    if not any(w == "monster_art.goblin.world.walk" and "atlas" in m for w, m, b in got):
        bad.append(f"  the atlas clash in a monster_art file not warned: {got}")
    for label, manifest, atlas in (("another name", {"monster_art": world(walk="world/walk.png")}, ("spr_atlas_case",)),
                                   ("no atlas", {"monster_art": world(walk="world/spr_atlas_case.png")}, None),
                                   ("comment key", {"monster_art": world(_note="spr_atlas_case.png")}, ("spr_atlas_case",)),
                                   ("not world", {"monster_art": {"sprites": {"s": {"strip": "strips/spr_atlas_case.png", "frames": 1}, "world": {"strip": "strips/spr_atlas_case.png", "frames": 1}}}}, ("spr_atlas_case",)),
                                   ("odd values", {"monster_art": {"goblin": 5, "ogre": {"world": 7}, "hobgoblin": {"world": {"walk": 5, "idle": [1]}}}}, ("spr_atlas_case",))):
        got = run(manifest, atlas=atlas)
        if any("atlas" in m for w, m, b in got):
            bad.append(f"  warned for {label}: {got}")
    print(f"art checks: {len(bad)} problem(s)")
    return bad


def test_type_names(js):
    """classes.json: monster types named in preg_mon_type_override, birth_class and birth_spr (custom types P2)"""
    base = {"name": "T", "override": False, "is_special": False, "has_hair": False}
    cases = [  # (class keys, clean?)
        ({"preg_mon_type_override": "wolf"}, True),
        ({"preg_mon_type_override": 2}, True),
        ({"preg_mon_type_override": 4}, False),
        ({"preg_mon_type_override": "Wolf"}, False),
        ({"preg_mon_type_override": 1.5}, False),
        ({"birth_class": {"goblin": 1, "wolf": 2, "_note": "x"}}, True),
        ({"birth_class": {"wolf": 4}}, False),
        ({"birth_class": {"Wolf": 1}}, False),
        ({"birth_spr": {"birth_1": {"wolf": "spr_h_ogre_giant_birth"}, "birth_2": {"ogre": -1, "wolf_b": "gnx:x"}}}, True),
        ({"birth_spr": {"birth_2": {"Wolf": "spr_x"}}}, False),
    ]
    bad = []
    with tempfile.TemporaryDirectory() as tmp:
        f = Path(tmp) / "classes.json"
        for keys, clean in cases:
            f.write_text(json.dumps([dict(base, **keys)]), encoding="utf-8")
            got = []
            check_mod.check_file(f, "classes", js, lambda p, where, msg, b: got.append(f"{where}: {msg}"))
            if clean == bool(got):
                bad.append(f"  type names: {keys} should be {'clean' if clean else 'reported'}: {got}")
    print(f"type names: {len(cases)} cases, {len(bad)} wrong")
    return bad


# loader function -> (schema, json pointer of the object schema whose properties must cover the keys read
# from GML variable `var`)
SYNC = [
    ("s_gnx_mods", "_manifest", "manifest", []),
    ("s_gnx_mods", "_m", "manifest", []),
    ("s_gnx_travel", "_mb", "manifest", ["definitions", "map_info"]),
    ("s_gnx_travel", "_ms", "manifest", ["definitions", "map_start"]),
    ("s_gnx_items", "_it", "items", ["definitions", "item"]),
    ("s_gnx_items", "_l", "items", ["definitions", "loot"]),
    ("s_gnx_sound", "_data", "sounds", []),
    ("s_gnx_sound", "_bank_def", "sounds", ["properties", "voice_banks", "additionalProperties"]),
    ("s_gnx_sound", "_sd", "sounds", ["properties", "settings_defaults"]),
    ("s_gnx_sound", "_amb", "sounds", ["properties", "ambience"]),
    ("s_gnx_sound", "_mu", "sounds", ["properties", "music"]),
    ("s_gnx_quests", "_data", "quests", []),
    ("s_gnx_quests", "_edef", "quests", ["definitions", "event"]),
    ("s_gnx_quests", "_evt", "quests", ["definitions", "event"]),
    ("s_gnx_quests", "_tdef", "quests", ["definitions", "trigger"]),
    ("s_gnx_quests", "_pdef", "quests", ["properties", "portraits", "additionalProperties"]),
]
# (topic, var, schema, pointer, function): when the variable name is generic (arg0), only that function's code is read
SYNC += [
    ("s_gnx_tools", "_data", "tools", [], "scr_gnx_load_tools"),
    ("s_gnx_raid", "_json", "raids", [], "scr_gnx_load_raids"),
    ("s_gnx_raid", "_s", "raids", ["definitions", "stage"], "scr_gnx_load_raids"),
    ("s_gnx_tools", "_kb", "tools", ["definitions", "keybind"], "scr_gnx_load_tools"),
    ("s_gnx_tools", "arg0", "tools", ["definitions", "button"], "scr_gnx_parse_tool_button"),
    ("s_gnx_tools", "arg0", "tools", ["definitions", "category"], "scr_gnx_parse_tool_category"),
    ("s_gnx_content", "arg0", "classes", ["definitions", "class"], "gnx_resolve_class"),
    ("s_gnx_content", "_rs_e", "classes", ["definitions", "class", "properties", "raid_spawns", "items"], "gnx_resolve_class"),
    ("s_gnx_content", "_ce", "classes", ["definitions", "class", "properties", "post_raid", "properties", "cage_escape"], "gnx_resolve_class"),
    ("s_gnx_content", "_cbs_def", "classes", ["definitions", "class", "properties", "carry_base_spr", "else"], "gnx_resolve_class"),
    ("s_gnx_content", "arg0", "classes", ["definitions", "phase_std"], "gnx_resolve_class_phase"),
    ("s_gnx_content", "arg0", "classes", ["definitions", "phase_big"], "gnx_resolve_class_big_phase"),
    ("s_gnx_content", "arg0", "cells", ["definitions", "cell"], "scr_gnx_register_cell"),
    ("s_gnx_content", "_phys", "cells", ["definitions", "cell", "properties", "physical"], "scr_gnx_register_cell"),
    ("s_gnx_content", "arg1", "cells", ["definitions", "cell"], "scr_gnx_patch_cell"),
    ("s_gnx_content", "_phys", "cells", ["definitions", "cell", "properties", "physical"], "scr_gnx_patch_cell"),
    ("s_gnx_content", "_hspr", "cells", ["definitions", "cell", "properties", "human_spr"], "scr_gnx_register_cell"),
    ("s_gnx_content", "_s", "cells", ["definitions", "mon_start"], "gnx_resolve_mon_spr"),
    ("s_gnx_content", "_lo", "cells", ["definitions", "mon_phase"], "gnx_resolve_mon_spr"),
    ("s_gnx_content", "_d", "monsters", ["definitions", "monster"], "scr_gnx_load_monsters"),
    ("s_gnx_content", "arg0", "cells", ["definitions", "cell", "properties", "mon_spr"], "gnx_resolve_mon_spr"),
]
GML_ONLY = {"mod_name"}  # filled in by the loader


def test_sync():
    gml = ROOT / "GNX/gml"
    if not gml.exists():
        print("sync: GNX/gml not present, skipped")
        return []
    bad = []
    for topic, var, kind, ptr, *fn in SYNC:
        src = "".join(open(f, encoding="utf-8").read() for f in glob.glob(str(gml / f"gml_GlobalScript_{topic}.gml")))
        if fn:
            src = re.search(r"function " + fn[0] + r"\(.*?\n}\n", src, re.S).group(0)
        keys = set(re.findall(r"variable_struct_exists\(" + re.escape(var) + r', "([A-Za-z_0-9]+)"\)', src))
        node = check_mod.schema_for(kind)
        for part in ptr:
            node = node[part]
        props = set(node.get("properties", {}))
        if "else" in node:
            props |= set(node["else"].get("properties", {}))
        pats = list(node.get("patternProperties", {}))
        for k in sorted(k for k in keys - props - GML_ONLY if not any(re.search(p, k) for p in pats)):
            bad.append(f"  {kind} {'/'.join(map(str, ptr)) or '(top)'}: the loader reads '{k}' ({topic} {var}), the schema does not list it")
    print(f"sync: {len(SYNC)} loader objects, {len(bad)} key(s) missing from the schemas")
    return bad


def test_portrait_keys(js):
    """check_mod: a dialog line or guide page naming a portrait key that quests.json "portraits" does not declare"""
    bad = []
    quests = {"portraits": {"a": {"strip": "a.png"}},
              "events": {"e": {"type": "notification", "dialog": [{"speaker": "x", "portrait": "a", "text": "ok"},
                                                                  {"speaker": "x", "portrait": "b", "text": "missing"},
                                                                  {"speaker": "x", "portrait": -1, "text": "vanilla"}]}}}
    guide = [{"label": "g", "pages": [{"speaker": "x", "portrait": "c", "text": "missing"}]}]
    with tempfile.TemporaryDirectory() as tmp:
        d = Path(tmp)
        (d / "manifest.json").write_text(json.dumps({"name": "t", "version": "1", "compatible_game_versions": ["1.40"], "quests": "q.json", "guide": "g.json"}), encoding="utf-8")
        (d / "q.json").write_text(json.dumps(quests), encoding="utf-8")
        (d / "g.json").write_text(json.dumps(guide), encoding="utf-8")
        got = []
        check_mod.check_mod(d, js, lambda p, where, msg, b: got.append(msg) if "portrait '" in msg else None)
        keys = sorted(m.split("'")[1] for m in got)
        if keys != ["b", "c"]:
            bad.append(f"  undeclared portrait keys: want ['b', 'c'], got {keys}")
    return bad


def main():
    os.chdir(ROOT)
    import jsonschema
    bad = test_corpus(jsonschema) + test_typos(jsonschema) + test_sync() + test_art_checks(jsonschema) + test_portrait_keys(jsonschema) + test_type_names(jsonschema)
    for b in bad:
        print(b)
    print("test_schemas: " + ("OK" if not bad else f"{len(bad)} FAIL"))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
