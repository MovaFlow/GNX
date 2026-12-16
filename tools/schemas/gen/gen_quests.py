"""Writes the quest conditions (into common.schema.json), quests.schema.json, and the manifest's map_info.unlock.
The schemas are generated where they repeat a lot (one block per condition / action / phase type); manifest,
items, sounds, lang, props and the rest of common are edited by hand. Run order: gen_quests, gen_tools,
gen_classes, gen_cells (tools reads the conditions written by gen_quests). Then run tools/test_schemas.py.
"""
import json, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
U = 'https://raw.githubusercontent.com/MovaFlow/GNX/main/tools/schemas/'
C = 'common.schema.json#/definitions/'


def typed(types, desc):
    """A discriminated union on "type": the enum, then one if/then per type with its own keys."""
    allof = []
    for t, (params, req, tdesc) in types.items():
        props = {"type": {"const": t}}
        props.update(params)
        allof.append({"if": {"properties": {"type": {"const": t}}, "required": ["type"]},
                      "then": {"description": tdesc, "properties": props, "required": ["type"] + req,
                               "patternProperties": {"^_": {}}, "additionalProperties": False}})
    return {"type": "object", "description": desc, "required": ["type"],
            "properties": {"type": {"enum": list(types)}}, "allOf": allof}


N = {"type": "number"}
S = {"type": "string"}
REF = {"$ref": "#/definitions/ref"}
ANY = {"type": ["number", "string", "boolean"]}
LABEL = {"type": "string", "description": "Shown before this objective's progress in the quest log, e.g. \"DRINK\" in (DRINK 1/3)."}
CELLS = {"description": "A cell type, or a list of them (every cell they name counts).", "oneOf": [REF, {"type": "array", "items": REF, "minItems": 1}]}
CATEGORY = {"description": "A build tab of cells.json (breed, utility, ...), or a list of them: every cell of the tab counts.", "oneOf": [{"type": "string"}, {"type": "array", "items": {"type": "string"}, "minItems": 1}]}
UNIT = ({"class": {"$ref": C + "ref"}, "level": {"type": "integer", "minimum": 0, "maximum": 7}, "lvl": {"type": "integer", "minimum": 0, "maximum": 7}}, ["class"])
STAGE = {"description": "A raid stage: 0-4, \"vanilla.VILLAGE\" / MOUNTAIN / FOREST / CASTLE / TOWER, a mod stage \"folder.ID\", or a bare ID of your own mod (raids.json).", "oneOf": [{"type": "integer", "minimum": 0}, {"type": "string", "minLength": 1}]}

common = json.load(open('common.schema.json', encoding='utf-8'))
d = common['definitions']
d['ref'] = {"type": ["integer", "string"], "description": "A number, or a reference such as \"my_mod.NAME\" (\"NAME\" alone for your own mod)."}
d['condition'] = typed({
    "state_equals": ({"key": S, "value": ANY}, ["key", "value"], "The mod's save state key == value."),
    "state_gte": ({"key": S, "value": N}, ["key", "value"], "The mod's save state key >= value."),
    "state_lte": ({"key": S, "value": N}, ["key", "value"], "The mod's save state key <= value."),
    "unit_count": ({"class": REF, "value": N, "label": LABEL}, [], "Units of that class (all units without class) >= value (default 1)."),
    "gold_gte": ({"value": N}, ["value"], "Gold >= value."),
    "food_gte": ({"value": N}, ["value"], "Food >= value."),
    "milk_gte": ({"value": N, "grade": {"type": "integer", "minimum": 0, "maximum": 4}}, ["value"], "Milk of that grade (0-4) in the inventory >= value; without grade, every grade counts."),
    "day_gte": ({"value": N}, [], "The day counter >= value (default 1)."),
    "day_every": ({"value": {"type": "integer", "minimum": 1}, "offset": {"type": "integer"}}, [], "The day is a multiple of value (default 1: every day) (after subtracting offset). Meant for the day_start hook."),
    "has_item": ({"item": S, "value": N, "label": LABEL}, ["item"], "The inventory holds at least value (default 1) of that mod item."),
    "floor_gte": ({"value": N}, ["value"], "Floors >= value."),
    "tower_floor_gte": ({"value": N}, ["value"], "The highest Tower floor reached >= value."),
    "tower_floor_every": ({"value": {"type": "integer", "minimum": 1}}, ["value"], "The last raid took the Tower to a floor that is a multiple of value. True until the next raid: meant for the post_raid_win hook."),
    "tower_climbed_gte": ({"value": {"type": "integer", "minimum": 1}}, ["value"], "Tower floors climbed >= value; in a quest's completion counted from when the quest appeared."),
    "cell_count": ({"h_type": CELLS, "category": CATEGORY, "value": N, "label": LABEL}, [], "Built cells of those types or tabs >= value (default 1). Needs h_type or category."),
    "build_count": ({"h_type": CELLS, "category": CATEGORY, "value": N, "label": LABEL}, [], "Cells of that type (any type without h_type) the player built >= value; in a quest's completion counted from when the quest appeared."),
    "cell_built": ({"h_type": CELLS, "category": CATEGORY}, [], "At least one cell of those types or tabs is built. Needs h_type or category."),
    "cell_occupied": ({"h_type": CELLS, "category": CATEGORY, "value": N, "label": LABEL}, [], "At least value (default 1) cells of those types or tabs hold a captive. Needs h_type or category."),
    "stage_discovered": ({"stage": STAGE}, ["stage"], "That raid stage is discovered."),
    "stage_cleared": ({"stage": STAGE, "min_level": {"type": "integer", "minimum": 0}}, ["stage", "min_level"], "That raid stage's highest cleared level >= min_level."),
    "boss_captured": ({"class": REF}, ["class"], "A unit of that class is in the cage."),
    "last_raid": ({"stage": STAGE, "level": {"type": "integer", "minimum": 0}, "won": {"type": "boolean"}}, [], "The last raid on this map went to that stage, at that level, and was won or lost (keys left out match anything)."),
    "class_unlocked": ({"class": REF}, ["class"], "A quest side effect unlock_class has unlocked that class in this save."),
    "raid_won": ({}, [], "Always true (meaningful at the post_raid_win hook)."),
    "on_map": ({"map": S}, ["map"], "The player is on that map (\"vanilla\" = the village)."),
    "map_visited": ({"map": S}, ["map"], "The player has been on that map."),
    "map_unlocked": ({"map": S}, ["map"], "That map can be travelled to."),
    # GNX-EVENT
    "event_equals": ({"path": {"type": "string", "pattern": "^(source|observer|payload|mon)(\\.|$)", "description": "Dotted path from source (the cell the event came from), observer (the cell running a cell trigger), payload or mon (the event's monster, on_mon_enter / on_mon_exit), e.g. \"source.slot_data.h_type\"."}, "value": ANY}, ["path", "value"], "Event triggers only: the value at path equals value (number with number, text with text). A path ending in h_type takes a cell name."),
    "and": ({"conditions": {"$ref": "#/definitions/conditions"}}, ["conditions"], "All of the listed conditions hold (an empty list holds). Nests."),
    "or": ({"conditions": {"$ref": "#/definitions/conditions"}}, ["conditions"], "At least one of the listed conditions holds (an empty list does not). Nests."),
    "chance": ({"value": {"type": "number", "minimum": 0, "maximum": 100}}, ["value"], "Holds value % of the times it is checked (each cell of a cell trigger rolls on its own)."),
}, "A quest condition (QUESTS_SCHEMA.md, Condition types).")
# a cell condition names its cells by h_type or category (one of them is required)
for _a in d['condition']['allOf']:
    if _a['if']['properties']['type']['const'] in ('cell_count', 'cell_built', 'cell_occupied'):
        _a['then']['anyOf'] = [{"required": ["h_type"]}, {"required": ["category"]}]
d['conditions'] = {"type": "array", "items": {"$ref": "#/definitions/condition"}}
json.dump(common, open('common.schema.json', 'w', encoding='utf-8', newline='\n'), indent=2, ensure_ascii=False)

AMOUNT = {"type": "number"}
TARGET = {"enum": ["slot", "source", "mon"], "description": "Cell triggers: slot (default) = the cell running the trigger, source = the cell the event came from, mon = the event's monster."}
side_effect = typed({
    "set_state": ({"key": S, "value": ANY}, ["key", "value"], "Sets the mod's save state key to value."),
    "add_gold": ({"amount": AMOUNT}, ["amount"], "Adds gold."),
    "add_food": ({"amount": AMOUNT}, ["amount"], "Adds food (a negative amount takes food, never below 0)."),
    "add_milk": ({"grade": {"type": "integer", "minimum": 0, "maximum": 4}, "amount": {"type": "integer"}}, ["grade"], "Adds that many (default 1) milk of that grade; a negative amount takes milk, at most what there is."),
    "unlock_prop": ({"prop_id": S}, ["prop_id"], "Unlocks a prop in the customization menu, like the reward prop."),
    "send_captive": ({"to": {"oneOf": [{"$ref": C + "ref"}, {"type": "array", "items": {"$ref": C + "ref"}, "minItems": 1}]}, "any_floor": {"type": "boolean"}, "target": S}, ["to"], "Cell triggers: moves the cell's captive into the nearest empty cell of that type that takes her (the game's drop rules), on the next frame."),
    "milk_nearby": ({"range": {"type": "integer", "minimum": 1}, "max": {"type": "integer", "minimum": 0}, "target": S}, [], "Cell triggers: the cell takes the milk of the captives in the cells up to range (default 3) slots away on its floor, at most max (0 = all), paid as MILK 1; milk cells keep theirs."),
    "give_item": ({"item": S, "amount": {"type": "integer", "minimum": 1}}, ["item"], "Puts that many (default 1) of a mod item into the inventory."),
    "lock_class": ({"class": REF}, ["class"], "Undoes unlock_class: class_unlocked is false again (saved, shared by every map)."),
    "raise_travel": ({"map": S, "travel": {"enum": ["simple", "advanced", "complex"]}}, ["map", "travel"], "Raises a mod map's travel tier for good (never lowers it; \"simple\" lifts a \"none\" map, \"none\" is no raise)."),
    "take_item": ({"item": S, "amount": {"type": "integer", "minimum": 1}}, ["item"], "Takes that many (default 1) out."),
    "unlock_cell": ({"h_type": {"$ref": C + "ref"}}, ["h_type"], "Unlocks a cell in the build menu."),
    "unlock_class": ({"class": {"$ref": C + "ref"}}, ["class"], "Unlocks a class (saved, shared by every map); gate raid_spawns entries or quests on it with the condition class_unlocked."),
    "unlock_map": ({"map": S}, ["map"], "Opens a mod map in the travel menu for good."),
    "create_unit": UNIT + ("Puts a new captive of that class and level (default 1) into the prison.",),
    # GNX-EVENT
    "pop_up": ({"text": {"type": "string", "description": "A key of the mod's popups, or the text itself."}, "icon": {"type": "integer", "description": "spr_icon frame after the text (-1 = none)."}, "target": TARGET}, ["text"], "Cell triggers: text floating over the target; elsewhere (or no such target) the top banner."),
    "modify": ({"path": {"type": "string", "description": "A variable of the target, then struct fields, e.g. \"mon_data.spd\"."}, "op": {"enum": ["add", "subtract", "multiply", "set"]}, "value": {"type": ["number", "string"], "description": "A number; text only with set (on a text field)."}, "target": TARGET}, ["path", "op", "value"], "Cell triggers only: changes an existing field of the same kind on the target (a missing field is never made). Saved with the target."),
    "emit": ({"event": {"type": "string", "pattern": "^[^:]+:.+", "description": "An event id with a colon, e.g. \"my_mod:alarm\" (core: is GNX's own)."}}, ["event"], "Sends that event: triggers keyed by it run. In a cell trigger its source is the trigger's cell and the event's payload goes along."),
    "fire_event": ({"event": {"type": "string", "description": "A quests.json event: \"id\" of this mod or \"other_mod.id\"."}}, ["event"], "Fires that quests.json event, as a trigger would."),
    "mood": ({"value": {"type": "number", "description": "The game's scale: a dirty cell costs -0.18 to -0.54, a monster turned away -0.7."}, "target": TARGET}, ["value"], "Changes the nest's mood; a monster target (cell triggers) also shows its mood bubble."),
    "play_sound": ({"sound": {"type": "string", "description": "A file in the mod's sounds/ folder (.ogg)."}}, ["sound"], "Plays that sound at the game's sound volume."),
    "one_of": ({"options": {"type": "array", "minItems": 1, "items": {"type": "object", "required": ["side_effects"], "properties": {"weight": {"type": "number", "minimum": 0, "description": "Default 1."}, "side_effects": {"type": "array", "items": {"$ref": "#/definitions/side_effect"}}}, "patternProperties": {"^_": {}}, "additionalProperties": False}}}, ["options"], "Runs the side effects of one option, picked at random by weight."),
}, "A side effect, applied when the event fires (QUESTS_SCHEMA.md, Side effect types).")
for a in side_effect['allOf']:
    for k, v in a['then']['properties'].items():
        if v == REF:
            a['then']['properties'][k] = {"$ref": C + "ref"}
reward = typed({
    "gold": ({"amount": AMOUNT}, ["amount"], "Adds gold."),
    "food": ({"amount": AMOUNT}, ["amount"], "Adds food."),
    "blueprint": ({"h_type": {"$ref": C + "ref"}, "fragment": {"type": ["boolean", "integer"]}, "lvl": {"type": "integer", "minimum": 0, "maximum": 3}}, ["h_type"], "A complete blueprint (unlocks the cell), or with fragment: true one piece."),
    "prop": ({"prop_id": {"type": ["integer", "string"]}}, ["prop_id"], "Unlocks a prop in the customization menu."),
    "item": ({"item": S, "amount": {"type": "integer", "minimum": 1}}, ["item"], "A mod item (items.json)."),
    "unit": UNIT + ("A captive of that class and level (default 1), put into the prison when claimed; with the prison full the reward stays.",),
}, "A quest reward (QUESTS_SCHEMA.md, Reward types).")

HOOKS = ["post_raid_win", "post_raid", "post_raid_loss", "cell_built", "day_start", "map_arrive"]
quests = {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "$id": U + "quests.schema.json",
    "title": "GNX quests.json",
    "description": "Portraits, popups, events (notifications and quests) and triggers. See docs/QUESTS_SCHEMA.md.",
    "type": "object",
    "properties": {
        "$schema": S,
        "portraits": {
            "type": "object",
            "description": "Portrait key -> PNG in the mod's portraits/ folder (133 x 113 per frame).",
            "additionalProperties": {
                "type": "object", "required": ["strip"],
                "properties": {"strip": {"type": "string", "description": "File name inside portraits/."}, "frames": {"type": "integer", "minimum": 1}},
                "patternProperties": {"^_": {}}, "additionalProperties": False}},
        "popups": {"type": "object", "description": "Popup key -> text.", "additionalProperties": {"type": "string"}},
        "events": {"type": "object", "description": "Event ID -> notification or quest.", "additionalProperties": {"$ref": "#/definitions/event"}},
        "triggers": {"type": "array", "items": {"$ref": "#/definitions/trigger"}},
    },
    "patternProperties": {"^_": {}},
    "additionalProperties": False,
    "definitions": {
        "side_effect": side_effect,
        "reward": reward,
        "dialog_line": {
            "type": "object", "required": ["text"],
            "properties": {
                "speaker": S,
                "portrait": {"type": ["string", "integer"], "description": "A key of portraits, -1 = the vanilla Lilith portrait, or 0-94 = a vanilla portrait frame."},
                "text": S},
            "patternProperties": {"^_": {}}, "additionalProperties": False},
        "event": {
            "type": "object", "required": ["type"],
            "properties": {
                "type": {"enum": ["notification", "quest"]},
                "dialog": {"type": "array", "items": {"$ref": "#/definitions/dialog_line"}, "description": "Without dialog, a notification fires silently."},
                "side_effects": {"type": "array", "items": {"$ref": "#/definitions/side_effect"}},
                "next_event": {"type": ["string", "null"], "description": "The event that follows (null = the chain ends)."},
                "quest_text": S,
                "music": {"type": "string", "description": "An OGG file in the mod's sounds/ folder, looped while the event's dialog is open (GNX 1.5.3)."},
                "reward": {"$ref": "#/definitions/reward"},
                "completion": {"description": "One condition, or a list: the quest is done when all hold.", "oneOf": [{"$ref": C + "condition"}, {"type": "array", "items": {"$ref": C + "condition"}, "minItems": 1}]},
                "completion_hook": {"enum": ["frame", "post_raid", "post_raid_win", "cell_built", "day_start"], "description": "When the completion condition is checked (default \"frame\": every frame). map_arrive and post_raid_loss are trigger hooks only."},
            },
            "patternProperties": {"^_": {}}, "additionalProperties": False},
        "trigger": {
            "type": "object", "required": ["event", "hook"],
            "description": "Fires the event every time the hook runs and all conditions hold (guard one-time events with a state key).",
            "properties": {
                "event": S,
                "hook": {"description": "A hook, or an event id with a colon (core:mon_exit, core:scene_start; see the modding guide, cell triggers).", "anyOf": [{"enum": HOOKS}, {"type": "string", "pattern": ":"}]},
                "conditions": {"$ref": C + "conditions"},
            },
            "patternProperties": {"^_": {}}, "additionalProperties": False},
    },
}
json.dump(quests, open('quests.schema.json', 'w', encoding='utf-8', newline='\n'), indent=2, ensure_ascii=False)

# the manifest's map_info.unlock uses the shared condition now
m = json.load(open('manifest.schema.json', encoding='utf-8'))
m['definitions'].pop('condition', None)
u = m['definitions']['map_info']['properties']['unlock']
u['oneOf'] = [{"$ref": C + "condition"}, {"$ref": C + "conditions"}]
json.dump(m, open('manifest.schema.json', 'w', encoding='utf-8', newline='\n'), indent=2, ensure_ascii=False)
print('ok')
