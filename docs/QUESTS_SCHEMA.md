# GNX quests.json reference

Quests, notifications (dialogs), triggers and their conditions, for GNX 1.6. A
line that names a GNX version says which version added that part. The general
mod reference is [GNX_MODDING.md](GNX_MODDING.md).

## manifest.json

Add `"quests": "quests.json"` to your manifest. Declare every state key your
quests use in `save_state.fields`, with its start value (typically 0 or -1),
see [GNX_MODDING.md 4.3](GNX_MODDING.md#43-save_state). A key that is not
declared has no value until a `set_state` writes it: until then no
`state_equals`, `state_gte` or `state_lte` on it matches.

## quests.json structure

```json
{
  "portraits": { ... },
  "popups": { ... },
  "events": { ... },
  "triggers": [ ... ]
}
```

### portraits

Map of portrait key → sprite definition. Loaded at mod init via `sprite_add`.
The loader auto-prefixes `portraits/` to the strip filename, so just use the
filename directly.

```json
"portraits": {
  "my_face": {"strip": "my_portrait.png"},
  "my_face_2": {"strip": "my_portrait_2.png", "frames": 2}
}
```

`frames` defaults to 1 if omitted. Portrait PNGs must be **133x113** (vanilla
`spr_portrait` frame size). Place them in `{mod_root}/portraits/`.

In dialog lines, reference by key: `"portrait": "my_face"`. Use `-1` for
vanilla Lilith portrait, or an integer (0-94) for vanilla sub-image indices.
Portrait keys are mod-scoped (no cross-mod collisions). A key that is not in
`portraits` shows Lilith's portrait, with no line in the log: check the
spelling when a dialog shows the wrong face.

### popups

Map of popup key → text string. Creates vanilla-style toast notifications.

```json
"popups": {
  "escape_popup": "The captive has vanished from the cage...",
  "quest_complete": "You have completed the quest!"
}
```

Referenced by `post_raid.cage_escape.popup` (see
[GNX_MODDING.md §15](GNX_MODDING.md#15-bosses-cage-escape-and-tower)) and by
the tool action `popup` (`"text": "my_mod.<key>"`, modding guide 17.6).

### events

Map of event_id → event definition. Two types: `notification` (a dialog, or a
silent step) and `quest` (an entry in the quest log).

**Event IDs belong to your mod.** Write them without the folder name: GNX adds
`<folder>.` to every event ID, `next_event` and trigger `event` of your
quests.json, so they always point to events of your own mod. A quests.json
cannot chain to or trigger another mod's event; the tool action `fire_event`
([GNX_MODDING.md 17.6](GNX_MODDING.md#176-action-reference)) takes the full ID
(`"other_mod.their_event"`) and can.

| Key | Used by | Meaning | Without it |
|-----|---------|---------|------------|
| `type` | both | `"notification"` or `"quest"` | mod error, the event is left out (GNX 1.5.3; older GNX stops while loading) |
| `dialog` | notification | lines `{"speaker", "portrait", "text"}` shown one after the other; `\n` in `text` starts a new line | the notification is silent |
| `music` | notification with `dialog` | an OGG file in your mod's `sounds/` folder (`"intro.ogg"`), played in a loop at the music volume while the dialog is open; the game's track is paused and goes on when the dialog closes (GNX 1.5.3) | the game's music; a missing file or an event without `dialog` is a mod error |
| `side_effects` | both | list of [side effects](#side-effect-types): on a notification when it fires, on a quest when it completes (GNX 1.5.3) | nothing happens |
| `next_event` | both | the event fired next: after the dialog is closed, at once for a silent notification, when a quest completes | the chain ends (`null` does the same) |
| `quest_text` | quest | the text in the quest log | mod error, the log shows the event's name (GNX 1.5.3; older GNX stops while loading) |
| `completion` | quest | a [condition](#condition-types), or a list of them | mod error, the quest never completes |
| `completion_hook` | quest | when `completion` is checked ([completion hooks](#completion-hooks-for-quest-events)) | `"frame"` |
| `reward` | quest | a [reward](#reward-types) the player claims in the quest log | no reward (GNX 1.5.3; older GNX stops when the quest appears) |

#### notification event

```json
"my_intro": {
  "type": "notification",
  "dialog": [
    {"speaker": "Character Name", "portrait": "portrait_key", "text": "Dialog line."},
    {"speaker": "Character Name", "portrait": -1, "text": "Uses vanilla portrait."}
  ],
  "side_effects": [
    {"type": "set_state", "key": "boss_state", "value": 0}
  ],
  "next_event": "my_quest"
}
```

#### silent notification (no dialog)

If `dialog` is omitted or an empty array, the notification fires silently: side
effects apply immediately, `next_event` chains, and no bell icon or dialog is
shown. Use this for invisible quest steps (e.g. moving a storyline on).

```json
"story_step_2": {
  "type": "notification",
  "side_effects": [
    {"type": "set_state", "key": "story", "value": 2}
  ],
  "next_event": null
}
```

#### quest event

```json
"my_quest": {
  "type": "quest",
  "quest_text": "Capture the boss in the Village.",
  "reward": {"type": "gold", "amount": 500},
  "completion": {"type": "boss_captured", "class": "test_mod.Frieren"},
  "completion_hook": "post_raid",
  "next_event": "my_win_dialog"
}
```

`next_event` can be `null` to end the chain. It fires as soon as the quest's
`completion` holds, together with the quest's `side_effects`; the reward waits
in the quest log until the player claims it.

#### several objectives (GNX 1.5.2)

`completion` can be a list of conditions: the quest is done when all of them hold.
Each `build_count` of the list counts from the quest's start on its own (kept in
the save). An empty list never completes and is reported, like a quest without
`completion`.

```json
"expand_quest": {
  "type": "quest",
  "quest_text": "Expand the nest.",
  "completion": [
    {"type": "build_count", "h_type": 11, "value": 3, "label": "DRINK"},
    {"type": "build_count", "h_type": 10, "value": 2, "label": "DISPLAY"},
    {"type": "cell_occupied", "h_type": [10, 11], "value": 5, "label": "GIRLS"}
  ],
  "reward": {"type": "unit", "class": "Witch", "level": 3},
  "next_event": "expand_done"
}
```

Every objective that counts something (`build_count`, `cell_count`,
`cell_occupied`, `unit_count`, `has_item`) shows its progress after the quest's
text, also as a single `completion`: `Expand the nest. (DRINK 1/3, DISPLAY 0/2, GIRLS 2/5)`.
The optional `label` stands before its numbers and is translated like the
quest's text. The text updates when the quest is checked: use `"frame"` (the
default) rather than `"cell_built"` for `cell_occupied`. GNX 1.5.1 never
completes a list `completion`.

### triggers

Array of trigger definitions. Each trigger fires an event when all conditions are met at a specific hook point.

```json
"triggers": [
  {
    "event": "my_intro",
    "hook": "post_raid_win",
    "conditions": [
      {"type": "state_equals", "key": "boss_state", "value": -1},
      {"type": "stage_cleared", "stage": 2, "min_level": 2}
    ]
  }
]
```

A trigger fires **every time** its hook runs and its conditions hold. For a one-time event, add a state key guard (`state_equals` on a key the event's side effects then change). A notification without dialog applies its side effects each time; one with dialog is not queued twice while the first is still waiting.

## Condition types

Used in triggers, quest completion, raid spawns (`raid_spawns` `condition`),
cage escape, tower bosses, map unlocks (`map_info.unlock`), raid stage unlocks
(raids.json) and tool guards. Keys in **bold** are required. A condition with an
unknown `type`, or without a required key, never matches and is a mod error
when the mod loads (GNX 1.5.3; older GNX said nothing about an unknown type, and
stopped the game on a missing key when the condition was checked).

| Type | Params | True when |
|------|--------|-----------|
| `state_equals` | **`key`**, **`value`** | mod save state key == value |
| `state_gte` | **`key`**, **`value`** | mod save state key >= value |
| `state_lte` | **`key`**, **`value`** | mod save state key <= value |
| `unit_count` | `class` (optional), `value` (default 1) | with `class`: captives of that class in the prison >= value (captives in cells are not counted). Without `class`: your monsters (goblins, hobgoblins, ogres, tentacles and troops) >= value |
| `gold_gte` | **`value`** | `global.val.money >= value` |
| `food_gte` | **`value`** | food >= value (new in 1.6.1) |
| `milk_gte` | **`value`**, `grade` (0-4) | milk of that grade in the inventory >= value; without `grade`, every grade counts (new in 1.6.1) |
| `day_gte` | `value` (default 1) | the day counter (shown under the clock) >= value |
| `day_every` | `value` (default 1), `offset` (default 0) | the day is a multiple of `value` (after subtracting `offset`): `{"value": 7}` on days 7, 14, 21...; `{"value": 1}` every day. Meant for the `day_start` hook |
| `has_item` | **`item`**, `value` (default 1) | the inventory holds at least `value` of that mod item (items.json; `"NAME"` of the quest's mod or `"mod.NAME"`) |
| `floor_gte` | **`value`** | `global.val.floor >= value` (the nest's floors) |
| `tower_floor_gte` | **`value`** | the highest Tower floor reached (`global.val.t_lvl`) >= value: `{"type": "tower_floor_gte", "value": 10}` holds once floor 10 is won. Since 1.5.3; in a quest's `completion` the quest text shows the progress, e.g. `(7/10)`, since 1.6 |
| `tower_floor_every` | **`value`** | the last raid took the Tower to a floor that is a multiple of `value`: `{"value": 5}` after the raids that reach floor 5, 10, 15... A raid that wins no floor (lost, another stage, level 0 after floor 25) never matches; true until the next raid, so meant for the `post_raid_win` hook. `value` must be a whole number of 1 or more (`5` or `"5"`), else it never matches. Since 1.6 |
| `tower_climbed_gte` | **`value`** | Tower floors climbed >= value. In a quest's `completion` it counts from the moment the quest appeared (kept in the save) and the quest text shows the progress, e.g. `(3/10)`; elsewhere the whole floor (`global.val.ct_lvl`). `value` must be a whole number of 1 or more, else it never matches. Since 1.6 |
| `cell_count` | `h_type` and/or `category`, `value` (default 1) | count of built cells with that h_type >= value |
| `build_count` | `h_type` and/or `category` (optional: any type without them), `value` | cells of that type the player built (build menu, CUSTOM, COPY DOWN) >= value. In a quest's `completion` it counts from the moment the quest appeared (kept in the save) and the quest text shows the progress, e.g. `(2/4)`; elsewhere every build of the save |
| `cell_built` | `h_type` (string ref or int) and/or `category` | at least one cell with that h_type exists |
| `cell_occupied` | `h_type` and/or `category`, `value` (default 1) | at least `value` cells with that h_type have a unit |
| `stage_discovered` | **`stage`**: 0-4, `"vanilla.FOREST"`, a mod stage `"mod.ID"` or your own `"ID"` (modding guide 27.3) | that stage is discovered on the map the player is on (a stage not on it: false) |
| `stage_cleared` | **`stage`** (as above), **`min_level`** | that stage's highest open level >= `min_level`, counted from 0: `"min_level": 2` holds once lvl 3 is open, that is after lvl 2 was won |
| `last_raid` | `stage`, `level`, `won` (each optional) | the last raid on this map, once the cart is home: went to that stage (any stage name, as above), at that level (0 = lvl 1), and was won (`true`) or lost (`false`); keys left out match anything. Use it with the `post_raid` / `post_raid_win` hooks ("win at the Crypt") |
| `boss_captured` | **`class`** (string ref or int) | unit with that class exists in cage |
| `class_unlocked` | **`class`** (string ref or int) | an `unlock_class` side effect has unlocked that class in this save (and no `lock_class` has locked it again since) |
| `raid_won` | (none) | always true (only meaningful at post_raid_win hook) |
| `on_map` | **`map`** | the player is on that map (`"vanilla"` = the village) |
| `map_visited` | **`map`** | the player has been on that map (or is on it now) |
| `map_unlocked` | **`map`** | that map can be travelled to: the village always; a mod map once its `map_info.unlock` held or `unlock_map` opened it (or when it has no `unlock`) |
| `event_equals` | **`path`**, **`value`** | triggers on an event only (an event id hook, or a cell trigger) |
| `and` | **`conditions`** (a list) | all of them hold (an empty list holds). Nests. |
| `or` | **`conditions`** (a list) | at least one holds (an empty list does not). Nests. |
| `chance` | **`value`** (0-100) | holds `value` % of the times it is checked (modding guide 29.3) |

String refs (`"mod_id.ClassName"`) are pre-resolved to integer IDs at load
time. You can use string refs or integer IDs interchangeably in `class` and
`h_type` fields.

**Groups of cells (GNX 1.5.2).** In `build_count`, `cell_built`, `cell_count`
and `cell_occupied`, `h_type` can be a list (`[31, 32, 29]` or
`["my_mod.ALTAR", 3]`) and `category` names a build tab as in cells.json
(`"t_breed"`: every tentacle breeding cell, vanilla and modded), or a list of
tabs. The cells of all of them add up. A `category` that is no tab is a mod
error and names no cell. Any objective of a list `completion` can carry a
`label` for its progress text. GNX 1.5.1 never matches lists or `category`,
and ignores `value` in `cell_occupied`.

## Side effect types

| Type | Params | Effect |
|------|--------|--------|
| `set_state` | `key`, `value` | sets mod save state key to value |
| `add_gold` | `amount` | adds gold |
| `add_food` | `amount` | adds food; a negative `amount` takes food, never below 0 (since 1.6.1; before, food could go negative) |
| `add_milk` | **`grade`** (0-4), `amount` (default 1) | adds milk of that grade; a negative `amount` takes milk, at most what there is (new in 1.6.1) |
| `give_item` | `item`, `amount` (default 1) | puts that many of a mod item (items.json) into the inventory |
| `take_item` | `item`, `amount` (default 1) | takes that many out (as many as there are) |
| `milk_nearby` | `range` (default 3), `max` (default all), `target` | cell triggers only: the cell takes the milk of the captives in the cells around it, paid as MILK 1 (modding guide 29.6, new in 1.6.1) |
| `send_captive` | **`to`** (a cell or a list), `any_floor`, `target` | cell triggers only: moves the cell's captive into the nearest empty cell of that type that takes her, on the next frame (modding guide 29.6, new in 1.6.1) |
| `unlock_prop` | **`prop_id`** | unlocks a prop in the customization menu, as the reward `prop` does: `"iron_candle"` of your mod or `"other_mod.iron_candle"` (new in 1.6.1) |
| `unlock_cell` | `h_type` (string ref or int) | unlocks cell in build menu |
| `unlock_class` | `class` (string ref or int) | unlocks the class: saved, and shared by every map like the game's own unlocks. On its own it changes nothing in raids; gate a `raid_spawns` entry on it with `"condition": {"type": "class_unlocked", "class": "my_mod.NAME"}` so the class only appears once unlocked |
| `allow_floors` | `floors` (int) | the raid shop sells floors up to that count on this map without the Tower's conditions (at most 10; only raises it; saved with the map). For a map with no Tower; `map_start.floors_allowed` sets it from the start. New in 1.6.1 |
| `lock_class` | `class` (string ref or int) | undoes `unlock_class`: `class_unlocked` is false again (saved, shared by every map), so `raid_spawns` entries and triggers gated on it stop. A class never unlocked stays as it is; a later `unlock_class` unlocks it again. New in 1.5.6. It does not touch classes the game unlocks itself, and a captive of that class you already have stays |
| `unlock_map` | `map` | opens a mod map in the travel menu for good, as its `map_info.unlock` would (saved, shared by every map, announced with `New map: <label>`). A map without a travel entry (its mod is off) is logged and ignored |
| `raise_travel` | `map`, `travel` | raises that mod map's travel tier (`map_info.travel`) to `"simple"`, `"advanced"` or `"complex"` for good: saved, shared by every map, never lowered (a lower tier does nothing). New in 1.5.6. `"simple"` lifts a `"none"` map, so gold, food and goblins travel to and from it again (1.6.1). A missing `map` or a `travel` other than the three words (`"none"` included: it would lower) is a mod error and the effect is skipped |
| `create_unit` | `class` (string ref or int), `level` (default 1; `lvl` also works) | puts a new captive into the prison when the side effect runs and shows `<class> added!`; with the prison full she is lost and the player sees `Prison is full!` (GNX 1.5.2). `level`: 0-4 or 6 for a normal class, anything higher becomes 4; a special class gets 5 unless you write 6 or 7 |
| `pop_up` | **`text`**, `icon`, `target` | creates a floating popup, like the ration shrine does. |
| `modify` | **`path`**, **`op`**, **`value`**, `target` | changes an existing field of the `target` (modding guide 29.4) |
| `mood` | **`value`**, `target` | changes the nest's mood (game scale: a dirty cell costs -0.18 to -0.54) (modding guide 29.4) |
| `emit` | **`event`** | sends an event of your own, e.g. `"my_mod:alarm"`: triggers hooked on it run (modding guide 29.5) |
| `fire_event` | **`event`** | fires a quests.json event: `"id"` of this mod or `"other_mod.id"` (modding guide 29.5) |
| `play_sound` | **`sound`** | plays a file of the mod's `sounds/` at the sound volume (modding guide 29.5) |
| `one_of` | **`options`**: `[{ "weight", "side_effects" }]` | runs one option's side effects, picked at random by weight (default 1) (modding guide 29.5) |

Side effects are applied **immediately** (synchronous) when a notification
event fires, before the dialog is displayed. On a quest event they run once,
when the quest completes, before its `next_event` fires (GNX 1.5.3; older GNX
ignores them on quests).


## Reward types

| Type | Params | Notes |
|------|--------|-------|
| `gold` | `amount` | Adds gold |
| `food` | `amount` | Adds food |
| `blueprint` | **`h_type`**, optional `fragment`, optional `lvl` | Default: complete blueprint (instant unlock). With `"fragment": true`: a single fragment (3 make a blueprint); `lvl` (default 1) is the number drawn on the fragment's icon. Without `h_type` it is a mod error and gives no reward |
| `prop` | **`prop_id`** | Unlocks a prop in the customization menu. `prop_id` is the prop's name (`"iron_candle"` for a prop of your mod, `"other_mod.iron_candle"`) or its number; prefer the name |
| `item` | `item`, `amount` (default 1) | A mod item (items.json), `"NAME"` of the quest's mod or `"mod.NAME"` |
| `unit` | `class`, `level` | A captive (GNX 1.5.2). `class`: a class name of the mod, `"mod.NAME"` or a class ID; `level`: as for the side effect `create_unit` (0-4 or 6; special classes 5, 6 or 7). Shown as her head in the quest log; claiming puts her into the prison. She is made when the quest appears and kept in the save until claimed; with the prison full the reward stays (`Prison is full!`). An unknown class is a mod error and gives no reward |

## Hook points (triggers)

| Hook | When evaluated | Use for |
|------|---------------|---------|
| `post_raid_win` | after winning a raid | boss intro triggers, post-victory events |
| `post_raid` | after any raid return | stage-based quest completions |
| `post_raid_loss` | after losing a raid | loss-specific events |
| `cell_built` | when the player builds a cell (build menu, CUSTOM, COPY DOWN) | construction-gated triggers |
| `day_start` | when a new day starts (the clock wraps; only once the game's day clock runs, after the early tutorial quest), before that day's autosave. Days skipped at once (a trip's day cost, the SET DAY tool) do not fire it | daily income or upkeep, events on a given day: combine with `day_every` / `day_gte`. Quests with `"completion_hook": "day_start"` are checked then too |
| `map_arrive` | once after every trip, when the destination is up (after its `map_start` and what was taken along) | map storylines: combine with `on_map` / `map_visited`, and guard with a state key for once-only events |
| an event id, e.g. `core:mon_exit` | when that event happens | reacting to cells, test the event with `event_equals` |

A mod's triggers only run on the maps the mod loads on (its manifest `map`), and
its save state is kept **per map**, like the rest of a map's game state: a
`set_state` on the Outpost is not seen in the village. A storyline that spans
maps reads where the player has been with `map_visited` / `map_unlocked`, which
are shared, rather than with state keys.

## Completion hooks (for quest events)

`completion_hook` determines when the quest's completion condition is checked:
- `"frame"` (default): checked every frame during gameplay
- `"post_raid"`: checked after any raid return
- `"post_raid_win"`: checked after winning a raid only
- `"cell_built"`: checked when the player builds a cell (build menu, CUSTOM, COPY DOWN)
- `"day_start"`: checked when a new day starts

`map_arrive` and `post_raid_loss` are trigger hooks only. Any other text here
(including those two, or a typo) is never checked, so the quest never
completes.

## Event chaining

Events chain via `next_event`. When a notification is dismissed (textbox closed), the next event fires. When a quest's completion holds, its side effects run and the next event fires at once; the reward is claimed later, on its own. Silent notifications (no dialog) chain immediately without player interaction. This replicates vanilla's `event_after` pattern.
