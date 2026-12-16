"""Self-check for build_mod.check_map. Run: python tools/test_build_mod.py"""
import json
from pathlib import Path
from build_mod import check_map

ROOT = Path(__file__).resolve().parent.parent
for mod in ("tools/scenarios/mods/harness_map", "tools/scenarios/mods/harness_map_b",
            "tools/scenarios/mods/harness_map_gated", "GNX/example_mod"):
    d = ROOT / mod
    probs = check_map(json.loads((d / "manifest.json").read_text(encoding="utf-8-sig")), d)
    assert not [p for p in probs if p[0] == "ERROR"], (mod, probs)

here = ROOT / "tools/scenarios/mods/harness_map"
errs = lambda m: [msg for lvl, msg in check_map(m, here) if lvl == "ERROR"]
assert check_map({"name": "plain content mod"}, here) == []
# "map" as a list: content for each listed map; map_info needs exactly one mod map in it
assert check_map({"map": ["vanilla", "harness_map"]}, here) == []
assert not errs({"map": ["vanilla", "harness_map"], "map_info": {"label": "X"}})
assert errs({"map": ["harness_map", "harness_map_b"], "map_info": {"label": "X"}})
assert errs({"map": ["vanilla", "all"], "map_start": {}})
assert errs({"map": []}) and errs({"map": ["vanilla", 3]})
assert errs({"map": "m", "map_button": {"travel": "huge"}}) and not errs({"map": "m", "map_button": {"travel": "complex"}})
assert errs({"map_button": {}}) and "need a" in errs({"map_button": {}})[0]
assert errs({"map": "vanilla", "map_start": {}})
assert not errs({"map": "m", "map_button": {"map_sprite": "nope.png"}}) and check_map({"map": "m", "map_button": {"map_sprite": "nope.png"}}, here)
assert errs({"map": "m", "map_button": {"unlock": {"type": "gold_more_than", "value": 1}}})
assert not errs({"map": "m", "map_button": {"unlock": [{"type": "gold_gte", "value": 1}, {"type": "floor_gte", "value": 2}]}})
assert errs({"map": "m", "map_button": {}, "map_start": {"floors": 1, "cells": [{"h_type": 9001, "floor": 2}]}})
assert not errs({"map": "m", "map_button": {}, "map_start": {"cells": [{"h_type": "my_mod.MY CELL"}]}})
assert errs({"map": "m", "map_button": {}, "map_start": {"cells": [{"h_type": [1]}]}})
assert not errs({"map": "m", "map_button": {}, "map_start": {"troops": [{"type": "ogre", "kind": 1, "num": 2}],
                 "prisoners": [{"class": "my_mod.WITCH", "level": 2}], "unlock_cells": [2, "my_mod.MY CELL"]}})
assert errs({"map": "m", "map_button": {}, "map_start": {"troops": [{"type": "dragon", "num": 1}]}})
assert errs({"map": "m", "map_button": {}, "map_start": {"troops": [{"type": "goblin"}]}})
assert errs({"map": "m", "map_button": {}, "map_start": {"prisoners": [{"level": 2}]}})
assert any("ignored" in msg for lvl, msg in check_map({"map": "m", "map_button": {"x": 150}}, here))
# map_info is the current name; map_button (old name) is still read; both = warning, map_info wins
assert errs({"map": "m", "map_info": {"travel": "huge"}}) and not errs({"map": "m", "map_info": {"travel": "complex"}})
assert not [p for p in check_map({"map": "m", "map_info": {}}, here) if "no map_info" in p[1]]
assert any("both" in msg for lvl, msg in check_map({"map": "m", "map_info": {}, "map_button": {}}, here))
assert not errs({"map": "m", "map_info": {"travel": "simple"}, "map_button": {"travel": "huge"}})
print("ok")

# deploy: every file a mod can use reaches GNX_mods/<mod_id>/ (json files from the manifest, the map image,
# and the strips/atlas/sounds/portraits folders). Run on a temp copy of the full test map mod.
import shutil, subprocess, sys, tempfile
with tempfile.TemporaryDirectory() as tmp:
    src = Path(tmp) / "src" / "harness_map_full"
    shutil.copytree(ROOT / "tools/scenarios/mods/harness_map_full", src)
    for rel in ("sounds/snd_fmoan0_1.ogg", "portraits/face.png", "atlas/uv.json", "strips/spr_x.png"):
        (src / rel).parent.mkdir(parents=True, exist_ok=True)
        (src / rel).write_bytes(b"test")
    game = Path(tmp) / "game"
    game.mkdir()
    r = subprocess.run([sys.executable, str(ROOT / "tools/build_mod.py"), str(src), str(game), "--skip-pack"],
                       capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr
    dep = game / "GNX_mods" / "harness_map_full"
    for rel in ("manifest.json", "quests.json", "tools.json", "sounds.json", "sprites/full_map.png",
                "sounds/snd_fmoan0_1.ogg", "portraits/face.png", "atlas/uv.json", "strips/spr_x.png"):
        assert (dep / rel).is_file(), f"build_mod did not deploy {rel}"
    assert "OK - map 'harness_full'" in r.stdout, r.stdout
print("deploy ok")
assert not errs({"map": "m", "map_info": {"travel_cost": {"gold": 50, "food": 10, "days": 1}}})
assert errs({"map": "m", "map_info": {"travel_cost": {"gold": -5}}}) and errs({"map": "m", "map_info": {"travel_cost": 50}})


# monster_art and sprite_replace art lives in free folders: the deploy must copy it, for a file name or an inline object, and for every
# value form the loader reads (gnx_resolve_sprite_raw): a file, a folder, strip, path, folder, a frames list of files
from build_mod import art_paths

with tempfile.TemporaryDirectory() as tmp:
    d = Path(tmp) / "mod"  # outside.png below lands in tmp, not in the system temp folder
    d.mkdir()
    for rel in ("world/walk.png", "world/idle.png", "world/p.png", "world/f1.png", "world/f2.png", "art/x.png", "art/frames/1.png", "art/frames/2.png",
                "art/s.png", "art/y1.png", "fold/0.png", "fold/1.png", "unrelated/other.png"):
        (d / rel).parent.mkdir(parents=True, exist_ok=True)
        (d / rel).write_bytes(b"x")
    (d.parent / "outside.png").write_bytes(b"x")
    (d / "ma.json").write_text(json.dumps({
        "_note": "x",
        "sprites": {"s1": {"strip": "art/s.png", "frames": 2}, "s2": {"frames": ["art/y1.png"]}},
        "goblin": {"world": {"walk": "world/walk.png", "idle": {"strip": "world/idle.png", "frames": 8}, "walk_back": {"path": "world/p.png"},
                             "milk_walk_empty": {"frames": ["world/f1.png", "world/f2.png"]}, "milk_walk_full": {"folder": "fold"}}},
        "ogre": {"world": {"walk": "world/walk.png", "idle": "world/missing.png", "walk_carry": "../outside.png"}}}), encoding="utf-8")
    rel = lambda ps: sorted(str(p.relative_to(d)).replace("\\", "/") for p in ps)
    m = {"monster_art": "ma.json", "sprite_replace": {"spr_a": "art/x.png", "spr_b": "art/frames", "_c": "art/s.png", "spr_d": {"strip": "art/x.png"}}}
    got = rel(art_paths(m, d))
    want = ["art/frames/1.png", "art/frames/2.png", "art/s.png", "art/x.png", "art/y1.png", "fold/0.png", "fold/1.png", "ma.json", "world/f1.png",
            "world/f2.png", "world/idle.png", "world/p.png", "world/walk.png"]
    assert got == want, got
    # inline object: no ma.json; a sprite_replace file name that holds the object
    assert art_paths({"monster_art": {"goblin": {"world": {"walk": "world/walk.png"}}}}, d) == [d / "world" / "walk.png"]
    (d / "sr.json").write_text(json.dumps({"spr_a": "art/x.png", "spr_z": {"folder": "art/frames"}}), encoding="utf-8")
    assert rel(art_paths({"sprite_replace": "sr.json"}, d)) == ["art/frames/1.png", "art/frames/2.png", "art/x.png", "sr.json"]
    # nothing, a missing file, a file that is not JSON, wrong types: no files and no crash
    assert art_paths({}, d) == []
    assert art_paths({"monster_art": "nope.json", "sprite_replace": 5}, d) == []
    (d / "bad.json").write_text("{not json", encoding="utf-8")
    assert rel(art_paths({"monster_art": "bad.json"}, d)) == ["bad.json"]
    assert art_paths({"monster_art": {"goblin": 5, "ogre": {"world": 5}, "sprites": 5}}, d) == []
    # monsters.json: the six sprite keys of each type, in any folder; a text (a game sprite's name) and "_" entries name no files
    (d / "mon.json").write_text(json.dumps({
        "_note": {"walk": {"strip": "art/x.png"}},
        "wolf": {"like": "goblin", "walk": {"folder": "fold"}, "icon": {"strip": "art/s.png", "frames": 1}, "heads": {"frames": ["world/f1.png"]},
                 "infant_head": {"path": "world/p.png"}, "idle": "spr_hobgoblin_idle", "b_walk": {"strip": "world/missing.png"}}}), encoding="utf-8")
    assert rel(art_paths({"monsters": "mon.json"}, d)) == ["art/s.png", "fold/0.png", "fold/1.png", "mon.json", "world/f1.png", "world/p.png"], rel(art_paths({"monsters": "mon.json"}, d))
    # sprite_replace as a list of blocks (guide 5.10): each block's sprites, inline or in a JSON file; a "_" key, a block that is no
    # object and a missing sprites file name no art
    (d / "blk.json").write_text(json.dumps({"spr_b": {"folder": "fold"}, "_n": "art/y1.png"}), encoding="utf-8")
    blocks = [{"name": "a", "conditions": [{"type": "day_gte", "value": 2}], "sprites": {"spr_a": "art/x.png", "_n": "art/s.png"}},
              {"sprites": "blk.json"}, {"sprites": "nope.json"}, 5]
    got = rel(art_paths({"sprite_replace": blocks}, d))
    assert got == ["art/x.png", "blk.json", "fold/0.png", "fold/1.png"], got
    (d / "srl.json").write_text(json.dumps(blocks[:1]), encoding="utf-8")
    assert rel(art_paths({"sprite_replace": "srl.json"}, d)) == ["art/x.png", "srl.json"]
    # classes and cells: the files their sprite_variants name, from a file name, a list of them or inline data
    (d / "cl.json").write_text(json.dumps([{"name": "C", "sprites": {"head": {"strip": "strips/h.png", "frames": 1}},
                                            "sprite_variants": [{"sprites": {"head": "art/s.png"}}, {"sprites": {"head": {"frames": ["world/f1.png"]}}}]}]),
                               encoding="utf-8")
    assert rel(art_paths({"classes": "cl.json"}, d)) == ["art/s.png", "world/f1.png"]
    assert rel(art_paths({"cells": ["cl.json", "nope.json"]}, d)) == ["art/s.png", "world/f1.png"]
    assert rel(art_paths({"cells": [{"sprite_variants": [{"sprites": {"wall": {"atlas": "spr_x"}}}, {"sprites": {"wall": "world/p.png"}}]}]}, d)) == ["world/p.png"]
    assert art_paths({"classes": [{"sprite_variants": {"sprites": {"head": "art/s.png"}}}]}, d) == []  # an object, not a list: GNX leaves it out too
print("art_paths ok")

# the deploy itself, on real test mods: every art file the manifest names is in GNX_mods/<mod>/ with the same bytes, and a file nothing
# names is not. (harness_replace: sprite_replace from a JSON file, folder and strip forms; the others: monster_art inline, world files)
DEPLOY_ART = {
    "harness_replace": ["sprite_replace.json", "art/red_birth.png", "art/pillar/spr_slot_giant_pillar_1.png", "art/giant_head/spr_giant_idle_head_4.png",
                        "art/small.png", "art/box_same.png", "art/idle_half.png"],
    "harness_art_world": ["world/walk.png", "world/ogre.png", "world/log2.png"],
    "harness_art_world_folder": ["art/walk_same.png", "world/frames/0.png", "world/frames/1.png"],
    "harness_art_world_forms": ["world/walk_same.png", "world/big.png"],
}
for mod, files in DEPLOY_ART.items():
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / "src" / mod
        shutil.copytree(ROOT / "tools/scenarios/mods" / mod, src)
        (src / "notes_not_art.png").write_bytes(b"x")  # in no manifest entry: stays behind
        game = Path(tmp) / "game"
        game.mkdir()
        r = subprocess.run([sys.executable, str(ROOT / "tools/build_mod.py"), str(src), str(game), "--skip-pack", "--deploy-anyway"], capture_output=True, text=True)
        assert r.returncode == 0, r.stdout + r.stderr
        dep = game / "GNX_mods" / mod
        for f in files:
            assert (dep / f).is_file(), f"build_mod did not deploy {mod}/{f}"
            assert (dep / f).read_bytes() == (src / f).read_bytes(), f"{mod}/{f} differs"
        assert not (dep / "notes_not_art.png").exists(), f"{mod}: a file no manifest entry names was deployed"
print("art deploy ok")

# an inline object where a role names a file (classes, cells, quests...): the packer and the verify step skip it, no crash
try:
    import gnx_pack_strips  # exits when Pillow is missing (python without it: that one check is skipped, run with py)
    assert gnx_pack_strips.find_json_files(ROOT, {"classes": {"inline": 1}, "cells": ["x"]}) == {}
except SystemExit as e:
    print("skipped the packer check:", e)
with tempfile.TemporaryDirectory() as tmp:
    src = Path(tmp) / "src" / "inline_roles"
    src.mkdir(parents=True)
    (src / "manifest.json").write_text(json.dumps({"mod_id": "inline_roles", "name": "x", "version": "1", "compatible_game_versions": ["1.40"],
                                                   "quests": {"events": {}}, "props": {"props": []}}), encoding="utf-8")
    game = Path(tmp) / "game"
    game.mkdir()
    r = subprocess.run([sys.executable, str(ROOT / "tools/build_mod.py"), str(src), str(game), "--skip-pack", "--deploy-anyway"], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr
    assert (game / "GNX_mods" / "inline_roles" / "manifest.json").is_file()
print("inline roles ok")

# props.json and items.json sprites are packed too (B-Imp: only cells/classes were, a props sprite folder stayed unpacked)
try:
    from PIL import Image
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / "props_pack"
        (src / "sprites" / "potion").mkdir(parents=True)
        for i in range(2):
            Image.new("RGBA", (20, 20), (255, 0, 0, 255)).save(src / "sprites" / "potion" / f"{i}.png")
        (src / "manifest.json").write_text(json.dumps({"mod_id": "props_pack", "name": "x", "version": "1", "compatible_game_versions": ["1.40"],
                                                       "cells": "cells.json", "props": "props.json"}), encoding="utf-8")
        (src / "cells.json").write_text("[]", encoding="utf-8")  # a cells file, so the packer does not fall back to scanning
        (src / "props.json").write_text(json.dumps({"sprites": {"potion": {"folder": "potion"}},
                                                    "props": [{"id": "potion", "sprite": "gnx:potion", "position": "bot"}]}), encoding="utf-8")
        r = subprocess.run([sys.executable, str(ROOT / "tools/gnx_pack_strips.py"), str(src)], capture_output=True, text=True)
        assert r.returncode == 0, r.stdout + r.stderr
        spr = json.loads((src / "props.json").read_text(encoding="utf-8"))["sprites"]["potion"]
        assert spr.get("frames") == 2 and "strip" in spr, f"props.json sprite not packed: {spr}"
        assert Image.open(src / spr["strip"]).size == (40, 20), "the strip should be 2 frames of 20 px"
    print("props pack ok")
except ImportError:
    print("skipped the props pack check: no Pillow")

# F52: "cells" may be a list of files; each one is checked and deployed
with tempfile.TemporaryDirectory() as tmp:
    src = Path(tmp) / "src" / "cells_list"
    src.mkdir(parents=True)
    (src / "manifest.json").write_text(json.dumps({"mod_id": "cells_list", "name": "x", "version": "1", "compatible_game_versions": ["1.40"],
                                                   "cells": ["cells_a.json", "more/cells_b.json"]}), encoding="utf-8")
    (src / "more").mkdir()
    for f in ("cells_a.json", "more/cells_b.json"):
        (src / f).write_text("[]", encoding="utf-8")
    game = Path(tmp) / "game"
    game.mkdir()
    r = subprocess.run([sys.executable, str(ROOT / "tools/build_mod.py"), str(src), str(game), "--skip-pack", "--deploy-anyway"], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr
    for f in ("cells_a.json", "more/cells_b.json"):
        assert (game / "GNX_mods" / "cells_list" / f).is_file(), f"cells list: {f} not deployed"
print("cells list ok")

# a source mod that already is GNX_mods/<mod_id> is checked (and packed) in place, never deleted; one inside it is refused
with tempfile.TemporaryDirectory() as tmp:
    game = Path(tmp) / "game"
    src = game / "GNX_mods" / "harness_map_full"
    shutil.copytree(ROOT / "tools/scenarios/mods/harness_map_full", src)
    (src / "sprites" / "keep.png").parent.mkdir(parents=True, exist_ok=True)
    (src / "sprites" / "keep.png").write_bytes(b"x")
    for extra in ([], ["--dry-run"]):
        r = subprocess.run([sys.executable, str(ROOT / "tools/build_mod.py"), str(src), str(game), "--skip-pack"] + extra,
                           capture_output=True, text=True)
        assert r.returncode == 0 and "nothing to copy" in r.stdout and "OK - map" in r.stdout, r.stdout + r.stderr
        assert (src / "sprites" / "keep.png").is_file() and (src / "manifest.json").is_file(), "build_mod deleted its own source"
    inner = src / "work" / "harness_map_full"
    shutil.copytree(ROOT / "tools/scenarios/mods/harness_map_full", inner)
    r = subprocess.run([sys.executable, str(ROOT / "tools/build_mod.py"), str(inner), str(game), "--skip-pack"], capture_output=True, text=True)
    assert r.returncode != 0 and "inside GNX_mods" in (r.stdout + r.stderr), r.stdout + r.stderr
    assert (inner / "manifest.json").is_file() and (src / "sprites" / "keep.png").is_file()
print("in-place deploy ok")

# monsters.json (custom monster types) is a manifest data file like the others: the reference mod's one is deployed
with tempfile.TemporaryDirectory() as tmp:
    src = Path(tmp) / "src" / "example_mod"
    shutil.copytree(ROOT / "GNX/example_mod", src)
    game = Path(tmp) / "game"
    game.mkdir()
    r = subprocess.run([sys.executable, str(ROOT / "tools/build_mod.py"), str(src), str(game), "--skip-pack", "--deploy-anyway"], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr
    dep = game / "GNX_mods" / "example_mod" / "monsters.json"
    assert dep.is_file() and dep.read_bytes() == (src / "monsters.json").read_bytes(), "build_mod did not deploy monsters.json"
print("monsters deploy ok")
