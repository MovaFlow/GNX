"""Writes cells.schema.json. See gen_quests.py."""
import json, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
U = 'https://raw.githubusercontent.com/MovaFlow/GNX/main/tools/schemas/'
C = 'common.schema.json#/definitions/'
OPEN = {"patternProperties": {"^_": {}}, "additionalProperties": False}


def obj(props, desc=None, **extra):
    o = {"type": "object", "properties": props}
    o.update(OPEN)
    if desc:
        o["description"] = desc
    o.update(extra)
    return o


N = {"type": "number"}
INT = {"type": "integer"}
S = {"type": "string"}
B = {"type": ["boolean", "integer"]}
L = {"type": "array"}
SPR = {"$ref": "#/definitions/spr"}
NUM_OR_LIST = {"type": ["number", "array"]}


def d(x, desc):
    y = dict(x)
    y["description"] = desc
    return y


CATS = ["breed", "utility", "pleasure", "b_breed", "b_utility", "b_other", "t_breed", "t_utility", "xl_breed", "ug_breed"]
PHASE_KEYS = r"^phase_([0-5]|idle_start|start_loop|loop_ej|ej_birth|birth_ej)$"

# underground class_map entries: own milk / newborn strips, written as the cell's own (guide 24)
UG_ART = {"description": "Underground cells: this class's own strips, written as the cell's own.", "type": ["object", "string", "integer"]}
# a class_map entry (default, classes.<class>, or a leg entry of one): phase tables plus its own underground strips
CM_PROPS = {"milk_spr": UG_ART, "infant_spr": UG_ART, "tent_spr": UG_ART}
CM_LEGS = {k: {"$ref": "#/definitions/cm_leg"} for k in ("leg_1", "leg_2", "leg_0", "leg_any")}
CM_REPLACE = {"replace": {"type": ["boolean", "integer"], "description": "extend only: replace the art of a class the cell already has (a recolour)."}}

# per phase of a fixed / class_map human_spr: special-class style tables, optional by_class (fixed mode)
hum_phase = obj({
    "spr_array": d(L, "The captive's body, slot by slot (guide 10.3)."),
    "spr_c_array": d(L, "Her clothes, slot by slot. A slot can be a list: the clothing, then variants the cell's clothing button cycles through (guide 7.7a)."),
    "by_class": d({"type": "object"}, "Fixed mode: some classes get their own sprites (guide 10.4)."),
    "by_mon_type": d({"type": "object"}, "Per monster type: inside a by_class entry (fixed mode), or in a class_map entry's phase (guide 10.4, 10.5)."),
})
human_spr = {
    "type": "object",
    "description": "How the captive is drawn (guide 10.1): mode base+class (with base_body), fixed (phase tables) or class_map (default + classes).",
    "properties": {
        "mode": {"enum": ["base+class", "fixed", "class_map"]},
        "base_body": {"enum": ["standard", "big", "tent"]},
        "default": {"type": "object", "description": "class_map: the phases for classes not listed.",
                    "properties": dict(CM_PROPS, **CM_LEGS),
                    "patternProperties": {PHASE_KEYS: {"$ref": "#/definitions/hum_phase"}, "^_": {}}, "additionalProperties": False},
        "classes": {"type": "object", "description": "class_map: class ID or reference -> phases (guide 10.5).",
                    "additionalProperties": {"type": "object", "properties": dict(CM_PROPS, **CM_LEGS, **CM_REPLACE), "patternProperties": {PHASE_KEYS: {"$ref": "#/definitions/hum_phase"}, "^_": {}}, "additionalProperties": False}},
    },
    "patternProperties": {PHASE_KEYS: {"$ref": "#/definitions/hum_phase"}, "^_": {}},
    "additionalProperties": False,
}
PAIR = {"description": "A sprite, or a pair { alpha (fill), line (outline, optional) } (guide C.2).",
        "if": {"type": "object"}, "then": obj({"alpha": SPR, "line": SPR}), "else": SPR}
VARIANTS = obj({k: PAIR for k in ("leg_any", "leg_1", "leg_2", "cow", "lilith")},
               "Variants: the class (cow, lilith), then the captive's leg (leg_1, leg_2), then leg_any (guide C.2). A pair directly here is ignored.")
HEAD = {"description": "One pair, or a list of which the first two are used 50/50.",
        "if": {"type": "array"}, "then": {"items": PAIR}, "else": PAIR}
CLASS_V = {"description": "One sprite, or class variants default / cow / nyx / lilith / morrigan / cat (guide C.2).",
           "if": {"type": "object"}, "then": obj({k: SPR for k in ("default", "cow", "nyx", "lilith", "morrigan", "cat")}), "else": SPR}
mon_start = obj({"body": VARIANTS, "hand": PAIR, "pen": SPR, "touch": CLASS_V,
                 "hand_xscale": {"const": "random", "description": "Mirror the hand at random (start only)."}},
                "Monster sprites of the start step (guide C.2): no head or enter here.")
mon_phase = obj({"head": HEAD, "body": VARIANTS, "hand": VARIANTS, "pen": SPR, "touch": CLASS_V, "enter": CLASS_V},
                "Monster sprites of a loop / ej / intermission phase (guide C.2).")
mon_spr = {"type": "object", "description": "Monster sprites per phase (guide C.1).",
           "properties": dict({"start": {"$ref": "#/definitions/mon_start"}},
                              **{k: {"$ref": "#/definitions/mon_phase"} for k in ("loop", "ej", "idle_start", "start_loop", "loop_ej", "ej_birth", "ej_end", "loop_solo")}),
           **OPEN}

monster_art = {"type": "object", "description": "This cell's monster sprites, per monster and phase (guide 10.8 and 10.9)."}

physical = obj({
    "allow_preg": d(B, "Captives can get pregnant here."),
    "max_mon_num": d(INT, "How many monsters fit."),
    "anal": d({"type": ["boolean", "integer"]}, "-1 = never, or true / false (guide 9.2)."),
    "slot_dirt_init": N,
    "layers": d(L, "What gets drawn (guide 9.4)."),
    "scr_idle": d(S, "Idle scene script (guide 9.5)."),
    "scr_h": d({"type": "array", "items": S}, "Scene scripts in order (guide 9.5)."),
    "scr_draw": d(S, "Draw script (guide 9.6)."),
    "hand_x": L, "hand_y": L, "hand_xscale": L, "hand_angle": L,
    "hand_frames": d({"type": "object"}, "Hand frames per phase (guide 9.7)."),
    "sq_x": N, "sq_y": L, "sp_x": N, "sp_y": L, "sp_anim_x": N, "sp_anim_y": N,
    "sp_spr": SPR,
    "fx_floor": N,
    "character_row": d(N, "Row of the captive's strips (guide 9.3)."),
    "required_class": d({"type": ["number", "string", "array"]}, "Classes allowed in (guide 9.9)."),
    "slot_range": N, "range_draw_func": S, "scr_unoccupy": S,
    "sign_y_base": N, "sign_y_jitter": N,
    "mon_placements": d(L, "Places for several monsters (guide 11.1)."),
    "mon_positions": d(L, "Where each place is drawn (guide 11.3)."),
    "transfer": B,
    "frames": d({"type": ["object", "number", "array"]}, "Frame counts per phase (guide 22.1)."),
    "start_loops": NUM_OR_LIST, "ej_start": N, "ej_hold": N, "ej_holds": NUM_OR_LIST,
    "ej_return": d(N, "Frame the ej goes back to for its next hold (default ej_start), counted from 0."),
    "join_skip": d(B, "Independent places: a monster coming in later starts where the captive is."),
    "place_fx": {"type": "array", "description": "Squirt and splash per monster place (guide 11.5, new in 1.6.1): one entry per place, an object with sq_x/sq_y/sp_x/sp_y/sp_anim_x/sp_anim_y (left-out keys = the cell's) or false = none there.",
                 "items": {"anyOf": [{"type": "object", "properties": dict(sq_x=N, sq_y={"type": ["number", "array"]}, sp_x=N, sp_y={"type": ["number", "array"]}, sp_anim_x=N, sp_anim_y=N),
                                      "patternProperties": {"^_": {}}, "additionalProperties": False},
                                     {"enum": [False, None, -1]}]}},
    "loop_scale": B,
    "intermissions": d({"type": "object"}, "One-shot sub-phases (guide 23)."),
    "underground": N, "underground_gap": N,
    "speed": d({"type": ["object", "number"]}, "Frames per second per phase (guide 24.3)."),
    "milk_items": N, "milk_interval": N, "milk_step": N, "milk_num": N,
    "birth_rounds": N, "birth_rest": N,
    "infant_labour_frames": N, "infant_speed": N, "infant_time": N,
    "bar_glow_rep": N, "drink_num": N, "mon_index": L,
    "blink_spr": SPR, "anim_struct_overrides": {"type": "object"},
    "visual": B, "slot_front": SPR, "sp_place_init": B, "set_timer": N, "slot_h": B,
    "scr_slot_step": S, "scr_slot_base": S,
    "candle_index": N, "clone_wait": N, "extra_spawn_part": B, "dirt_fix_inc": B, "death_fix_inc": B, "del_item_type": N,
    "monsters_join": B,
    "join_preg": {"enum": ["tentacle", "monsters", "both"]},
    "remove_spent": B,
    "scene_repeat": {"description": "Rounds of loop and ejaculation a monster stays for, each paid (guide 9.9): a number or [min, max], 1-20.", "type": ["integer", "array"]},
    "remove_bosses": B,
    "shared_preg": {"enum": ["each", "one", "none"], "description": "In a cell whose seats share a monster place (guide 11.6.1, next release): who may get pregnant when that monster leaves: each captive of its place (default), one of them at random, or none."},
    "prisoners": {"type": "array", "minItems": 2, "maxItems": 3,
                  "description": "Several captives in this cell (guide 11.6, new in 1.6): one object per seat; seat n plays with the monster of place n, or of its place key (or of each of its places). Needs scr_h [\"scr_slot_h_gnx_places\"] and max_mon_num = the number of places the seats use.",
                  "items": {"type": "object", "properties": dict(
                      {k: SPR for k in ("idle", "start", "loop", "loop_solo", "ej", "idle_start", "start_loop", "loop_ej", "ej_end")},
                      human_spr={"type": "object", "description": "Her own captive tables, as a cell's human_spr (fixed or class_map), plus phase_loop_solo and phase_ej_end."},
                      sq_x=N, sq_y={"type": "array", "items": N}, sp_x=N, sp_y={"type": "array", "items": N}, sp_anim_x=N, sp_anim_y=N,
                      tent_loop=dict(SPR, description="A tentacle seat (guide 11.6): her own tentacles, drawn over her loop art while they play; frames.loop frames."),
                      tent_ej=dict(SPR, description="Her tentacles' ejaculation (default tent_loop); frames.loop frames."),
                      place={"type": "integer", "minimum": 0, "maximum": 2, "description": "The monster place she plays with (guide 11.6.1, next release); default her own number. Seats with the same place share its one monster; each seat takes the place of the seat before her or the next one."},
                      places={"type": "array", "items": {"type": "integer", "minimum": 0, "maximum": 2}, "minItems": 1, "description": "Several monster places for her alone (guide 11.6.2, next release): the next places in order, nobody shares them; she follows the first one with a monster in it. Not with place."},
                      preg_places={"type": "array", "items": {"type": "integer", "minimum": 0, "maximum": 2}, "description": "Which of her places' monsters can make her pregnant (guide 11.6.2, next release); default all, [] none."}),
                      "patternProperties": {"^_": {}}, "additionalProperties": False}},
}, "How the cell behaves (guide 9).")

# GNX-EVENT: the cell's triggers: "on_<action>" (core:<action>, from defaults to self), a hook or an event id
# (from defaults to any); each holds a list of cell_trigger
TRIGLIST = {"type": "array", "items": {"$ref": "#/definitions/cell_trigger"}}
ACTIONS = ["scene_start", "scene_end", "mon_enter", "mon_exit", "ej", "birth", "milk", "start_start", "start_end", "idle_start", "idle_end", "loop_start", "loop_end", "ej_start", "ej_end", "birth_start", "birth_end", "idle_start_start", "idle_start_end", "start_loop_start", "start_loop_end", "loop_ej_start", "loop_ej_end", "ej_birth_start", "ej_birth_end"]
TRIGGERS = {"type": "object", "description": "Cell triggers (guide, cell triggers): on_<action> keys (from defaults to self), hook names or event ids with a colon (from defaults to any).",
            "properties": dict([("on_" + a, TRIGLIST) for a in ACTIONS] + [(h, TRIGLIST) for h in ["post_raid_win", "post_raid", "post_raid_loss", "cell_built", "day_start", "map_arrive"]]
                               + [("every", {"type": "array", "description": "Timers: each entry runs every \"frames\" frames of game time (60 or more) for each built cell of this type (guide 29.1).",
                                             "items": {"type": "object", "required": ["frames", "side_effects"], "properties": {"frames": {"type": "integer", "minimum": 60}}}})]
                               + [("on_work_start", TRIGLIST), ("on_work", TRIGLIST)]),  # F76: worker cells
            "patternProperties": {":": TRIGLIST, "^_": {}}, "additionalProperties": False}
CELL_TRIGGER = obj({
    "from": {"enum": ["self", "any", "other"], "description": "Whose events count: self = this cell's, other = any other cell's, any = all."},
    "mode": {"const": "broadcast", "description": "Every built cell of this type runs it (the only mode)."},
    "conditions": {"$ref": C + "conditions"},
    "side_effects": {"type": "array", "items": {"$ref": "quests.schema.json#/definitions/side_effect"}},
}, "One trigger: when its conditions hold, its side effects run, once per built cell of this type.", required=["side_effects"])

# F76: worker cells (guide 29.8)
SPR_BY_TYPE = {"type": "object", "additionalProperties": S}
WORKER = {
    "description": "F76: the cell calls monsters to work in it, one per place, in an empty cell or beside a scene (guide 29.8).",
    "type": "object",
    "additionalProperties": False,
    "properties": {
        "mon_types": {"description": "Monster types that come, in order: names (goblin, hobgoblin, ogre, a custom type) or numbers 0-3. Default [\"goblin\"].",
                      "type": "array", "minItems": 1, "items": {"type": ["string", "integer"]}},
        "every": {"description": "Frames between calls while nobody works (60-36000). Default 600.", "type": "number", "minimum": 60, "maximum": 36000},
        "work_frames": {"description": "How long the monster works (30-36000). Default 300.", "type": "number", "minimum": 30, "maximum": 36000},
        "fps": {"description": "Speed of the work art (1-60). Default 8.", "type": "number", "minimum": 1, "maximum": 60},
        "art": {"description": "Drawn at a place while its monster works: a sprite, an object by monster type name with \"any\" for the rest, or a list of those, one per place.",
                "oneOf": [S, SPR_BY_TYPE, {"type": "array", "minItems": 1, "items": {"oneOf": [S, SPR_BY_TYPE]}}]},
        "places": {"description": "Where the workers are: 1 to 8 [x, y] offsets from the cell, one worker per place. Default [[0, 0]].",
                   "type": "array", "minItems": 1, "maxItems": 8, "items": {"type": "array", "minItems": 2, "maxItems": 2, "items": N}},
        "when": {"description": "empty (default): the cell takes no captive; captive: workers only while a captive is in, beside her scene; always.",
                 "enum": ["empty", "captive", "always"]},
        "behind": {"description": "true: workers drawn behind the cell. Default false.", "type": "boolean"},
    },
}
ART = {"description": "One sprite or an object of sprites (guide 24).", "type": ["object", "string", "integer"]}
cell = obj({
    "h_type": {"description": "The cell's ID, a whole number of 0 or more (text of digits counts); a vanilla number makes the entry a patch (guide 8.3, 12). true / false read as 1 / 0.", "oneOf": [{"type": "integer", "minimum": 0}, {"type": "string", "pattern": "^[0-9]+$"}]},
    "extend": d(S, "Adds this entry's human_spr.classes to another mod's class_map cell, \"<folder>.<cell name>\" (guide 12.4a)."),
    "name": d(S, "Cell name: references (\"my_mod.ALTAR\"), the hash ID, the build menu."),
    "category": {"enum": CATS, "description": "Build menu tab and cell size (guide 8.4)."},
    "locked": d(B, "Not in the build menu until unlocked."),
    "mon_types": {"type": "array", "items": {"oneOf": [{"type": "integer", "minimum": 0, "maximum": 3}, {"type": "string", "pattern": "^[a-z][a-z0-9_]*$"}]}, "description": "Which monsters come: 0 goblin, 1 hobgoblin, 2 tentacle, 3 ogre, or a type name (\"goblin\", \"hobgoblin\", \"tentacle\", \"ogre\", or a custom type from a monsters.json, e.g. \"wolf\"); a number 4 or more is a mod error (guide 8.5)."},
    "tentacle_type": {"oneOf": [{"type": "string", "pattern": "^[a-z][a-z0-9_]*$"}, {"const": 2}], "description": "A tentacle cell's tentacle: a monster type whose monsters.json \"like\" is \"tentacle\". Births in the cell are of that type and its moving tentacle is drawn with the type's tent / tent_ej art (tinted without). Works on vanilla tentacle cells through a patch (since 1.5.4, guide 28)."},
    "slot_type": d(INT, "Only affects the default base_body (guide 8.4)."),
    "price": N,
    "item_price": {"type": "array", "items": obj({"item": {"oneOf": [{"type": "string", "minLength": 1}, {"enum": [2, 3, 4]}]}, "num": {"type": "integer", "minimum": 1}, "lvl": {"type": "integer", "minimum": 0, "maximum": 4}, "refund": {"type": "integer", "minimum": 0}}, required=["item", "num"]), "description": "Items the build costs on top of the gold: a mod item name (\"Minotaur\", \"other_mod.Minotaur\") or 2 COW BELL, 3 HELL ORB, 4 MILK; lvl is the MILK grade; refund (default num) comes back on a sale (guide 8.8)."},
    "code_text": S,
    "spawn_info": obj({"coin": N, "mood": N, "coin_mul": B, "mood_mul": B}, "Gold and mood (guide 8.6)."),
    "physical": physical,
    "human_spr": human_spr,
    "mon_spr": mon_spr, "mon_spr_hob": mon_spr, "mon_spr_ogr": mon_spr,
    "monster_art": monster_art,
    "loop_variants": {"type": "array", "description": "Other loop poses, one picked at random at each loop start (guide 10.11).",
                      "items": {"type": "object", "properties": {
                          "weight": {"type": "number", "minimum": 0},
                          "human_spr": {"type": "object", "description": "phase_2 / phase_3 tables, or default and classes entries holding them."},
                          "monster_art": {"type": "object", "description": "Per monster type, loop and ej blocks."},
                          "prisoners": {"type": "array", "items": {"type": "object"}, "description": "In a cell with physical.prisoners: one object per seat, its loop, loop_solo and ej strips (or human_spr phase_2 / phase_3 / phase_loop_solo when the seat has human_spr); {} keeps a seat (guide 10.11)."}},
                          "patternProperties": {"^_": {}}, "additionalProperties": False}},
    "sprite_variants": {"$ref": C + "sprite_variants"},
    "food_every": {"type": "object", "description": "Food every that many frames of game time while the cell is built, like R.SHRINE (guide 9.10).", "properties": {"frames": {"type": "integer", "minimum": 60}, "amount": {"type": "integer"}}, "required": ["frames"], "additionalProperties": False},
    "like": {"enum": ["DRINK"], "description": "The game's drink code treats the cell as DRINK (standard-size cells only; guide 9.10)."},
    "ug_size": {"enum": ["standard", "big", "xl"], "description": "Underground cells (ug_breed): the cell size, default big; standard and XL bring their own wall, floor and tentacle (guide 24.8)."},
    "loop_base_weight": {"type": "number", "minimum": 0, "description": "How often the cell's own loop art is picked against its loop_variants; 0 = always a variant."},
    "sfx_type": d(S, "Sound type: \"bj\" (oral pools), \"none\" (no captive voice) or a sounds.json sfx_sets name (guide 18.5)."),
    "tent_spr": ART, "milk_spr": ART, "infant_spr": ART, "band_spr": ART,
    "sprites": {"$ref": C + "sprites"},
    "triggers": TRIGGERS,
    "scene_requires": {"description": "Conditions (one or a list) that must all hold for the cell to call a monster, so a scene starts. event_equals is refused.", "oneOf": [{"$ref": C + "condition"}, {"type": "array", "items": {"$ref": C + "condition"}, "minItems": 1}]},
    "worker": WORKER,
}, "One cell, or a patch of a vanilla cell (guide 8, 12).",
    patternProperties={"^mon_spr_[a-z][a-z0-9_]*$": mon_spr, "^_": {}})  # _hob/_ogr/_pN, mon_spr_<type name> and its _pN

cells = {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "$id": U + "cells.schema.json",
    "title": "GNX cells.json",
    "description": "New cells and patches of vanilla cells. Modding guide sections 8-12, 22-24.",
    "if": {"type": "array"},
    "then": {"items": {"$ref": "#/definitions/cell"}},
    "else": obj({"$schema": S, "cells": {"type": "array", "items": {"$ref": "#/definitions/cell"}}}),
    "definitions": {
        "spr": {"type": ["string", "integer"], "description": "\"gnx:<key>\", a vanilla sprite name, or -1 for none."},
        "cell": cell,
        "hum_phase": hum_phase,
        "cm_leg": {"type": "object", "description": "A leg entry of a class_map entry: built like the entry, for captives of that leg variant (guide 10.5).", "properties": CM_PROPS, "patternProperties": {PHASE_KEYS: {"$ref": "#/definitions/hum_phase"}, "^_": {}}, "additionalProperties": False},
        "mon_phase": mon_phase,
        "mon_start": mon_start,
        "cell_trigger": CELL_TRIGGER,
    },
}
json.dump(cells, open('cells.schema.json', 'w', encoding='utf-8', newline='\n'), indent=2, ensure_ascii=False)
print('ok')
