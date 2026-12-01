#!/usr/bin/env python3
"""Lists the game sprites each vanilla cell draws, read from the vanilla 1.38 decompile (GNX/gml_138; the 1.40
update did not touch these files). Three sources, each a switch on the cell's h_type:
  - scr_set_slot_h_data (s_slot_data): the cell's own layers (back, front, hands, extras, props)
  - scr_set_mon_spr_data (s_mon_data): the monsters' sprites, per monster type
  - scr_set_class_spr_data (s_unit_data): captive sprites the game picks for that one cell (most cells use the
    class body sheets instead, see guide 5.5 and appendix A.4)
  - the cell's draw script (scr_slot_draw_special, set in scr_set_slot_h_data): sprites it draws itself
Not listed: the _line twin of each monster _alpha sprite (scr_set_mon_bl_data), newborn and other props
(s_slot_prop), the tentacles of tentacle cells (spr_h_tent_mon, spr_h_tent_ej_mon) and the floor's wall styles.
Run: python tools/cell_sprite_table.py            -> markdown table on stdout
     python tools/cell_sprite_table.py --json     -> the same as JSON
"""
import json
import re
import sys
from pathlib import Path

GML = Path(__file__).resolve().parent.parent / "GNX" / "gml_138"
SPR = re.compile(r"(?<![.\w])spr_[a-z0-9_]+\b(?!\s*(?:=[^=]|:|\[|\())")
# fields and locals that look like sprite names
NOT_SPRITES = {"spr_slot", "spr_spd", "spr_type", "spr_row_pos", "spr_data", "spr_touch", "spr_enter", "spr_array",
               "spr_c_array", "spr_index", "spr_num", "spr_sel", "spr_hand_index", "spr_empty", "spr_base"}
MON = {0: "goblin", 1: "hobgoblin", 2: "tentacle", 3: "ogre"}
CELLS = {1: "WALL 1", 2: "WALL 2", 3: "TITFUCK", 4: "MILK 1", 5: "BIRTH 1", 6: "ORAL", 7: "WALL 3", 8: "WALL 4",
         9: "M.PRESS 1", 10: "DISPLAY", 11: "DRINK", 12: "BIRTH 2", 13: "PRONE", 14: "RIDE 1", 15: "FOREPLAY",
         17: "TRANSFER", 18: "G.BANG 2", 19: "G.BANG 1", 20: "M.PRESS 2", 21: "BEHIND", 22: "RIDE 2", 23: "G.BANG 3",
         24: "PATROL", 25: "CLONE", 27: "BIND 1", 28: "BIND 2", 29: "T.WALL 3", 30: "MILK 2", 31: "T.WALL 1",
         32: "T.WALL 2", 33: "RECOVER", 34: "CLEAN", 36: "DAIRY", 37: "GIANT", 38: "CHAINS", 39: "L.SHRINE",
         40: "S.SHRINE", 41: "F.SHRINE", 42: "R.SHRINE"}


def function_lines(path, name):
    lines = path.read_text(encoding="utf-8").split("\n")
    start = next(i for i, l in enumerate(lines) if l.startswith("function " + name + "("))
    end = next(i for i in range(start + 1, len(lines)) if lines[i] == "}")
    return lines[start:end + 1]


def case_value(text):
    """'case UnknownEnum.Value_12:' or 'case 12:' -> 12, else None"""
    m = re.match(r"case (?:UnknownEnum\.Value_)?(\d+):", text)
    return int(m.group(1)) if m else None


def lines_by_path(lines):
    """[(path, line)] for every line, with the same switch tracking as sprites_by_path"""
    out = []
    sprites_by_path(lines, out)
    return out


def sprites_by_path(lines, every_line=None):
    """[(path of (switch expression, case value), sprite)] for every sprite name in the function; the decompile
    indents by 4: a switch's cases sit 4 deeper than it, and a line at or above its indent closes it"""
    stack = []  # [indent, expression, case value, opened]
    out = []
    for line in lines:
        text = line.strip()
        if not text:
            continue
        ind = len(line) - len(line.lstrip(" "))
        while stack and ind <= stack[-1][0] and not (text == "{" and ind == stack[-1][0] and not stack[-1][3]):
            stack.pop()
        if stack and text == "{" and ind == stack[-1][0] and not stack[-1][3]:
            stack[-1][3] = True
            continue
        m = re.match(r"switch \((.+)\)$", text)
        if m:
            stack.append([ind, m.group(1), None, False])
            continue
        v = case_value(text)
        if v is not None and stack and ind == stack[-1][0] + 4:
            stack[-1][2] = v
            continue
        if every_line is not None:
            every_line.append((tuple((f[1], f[2]) for f in stack), text))
        for s in SPR.findall(text):
            if s not in NOT_SPRITES:
                out.append((tuple((f[1], f[2]) for f in stack), s))
    return out


def all_functions():
    """function name -> its lines, over every vanilla file"""
    out = {}
    for p in GML.glob("*.gml"):
        name = None
        for line in p.read_text(encoding="utf-8").split("\n"):
            m = re.match(r"function (\w+)\(", line)
            if m:
                name = m.group(1)
                out[name] = []
            if name:
                out[name].append(line)
            if line == "}":
                name = None
    return out


def h_type_of(path, expr_names):
    """the case value of the first switch on one of expr_names in path"""
    for expr, val in path:
        if expr in expr_names and val is not None:
            return val
    return None


def build():
    table = {h: {"name": n, "layers": [], "monsters": {}, "captive": [], "draw_script": "scr_draw_slot_parts", "drawn": []} for h, n in CELLS.items()}
    shared = {}

    def add(lst, s):
        if s not in lst:
            lst.append(s)

    slot_lines = function_lines(GML / "gml_GlobalScript_s_slot_data.gml", "scr_set_slot_h_data")
    for path, s in sprites_by_path(slot_lines):
        h = h_type_of(path, {"arg1"})
        if h in table:
            add(table[h]["layers"], s)

    # each cell's draw script: the last scr_slot_draw_special set in its case
    for path, line in lines_by_path(slot_lines):
        m = re.search(r"scr_slot_draw_special = (\w+);", line)
        h = h_type_of(path, {"arg1"})
        if m and h in table:
            table[h]["draw_script"] = m.group(1)

    for path, s in sprites_by_path(function_lines(GML / "gml_GlobalScript_s_mon_data.gml", "scr_set_mon_spr_data")):
        mon = h_type_of(path, {"_mon_type"})
        h = h_type_of(path, {"_slot_type"})
        if h in table and mon in MON:
            add(table[h]["monsters"].setdefault(MON[mon], []), s)
        elif h is None and mon in MON:
            add(shared.setdefault(MON[mon], []), s)  # the shared sheets of cells without their own monster art

    for path, s in sprites_by_path(function_lines(GML / "gml_GlobalScript_s_unit_data.gml", "scr_set_class_spr_data")):
        h = h_type_of(path, {"slot_data.h_type"})
        if h in table:
            add(table[h]["captive"], s)

    funcs = all_functions()
    for c in table.values():
        if c["draw_script"] in funcs:
            seen = set(c["layers"]) | set(c["captive"]) | {s for v in c["monsters"].values() for s in v}
            for _, s in sprites_by_path(funcs[c["draw_script"]]):
                if s not in seen:
                    add(c["drawn"], s)

    return table, shared


def markdown(table, shared):
    rows = ["| h_type | Cell | Cell layers | Monsters | Captive (cell's own) | Draw script and what it adds |", "|---|---|---|---|---|---|"]
    for h, c in table.items():
        mons = "<br>".join("**" + m + "**: " + ", ".join("`" + s + "`" for s in ss) for m, ss in c["monsters"].items())
        rows.append("| " + " | ".join([str(h), c["name"],
                                       ", ".join("`" + s + "`" for s in c["layers"]) or "none",
                                       mons or "none",
                                       ", ".join("`" + s + "`" for s in c["captive"]) or "class sheets",
                                       (("`" + c["draw_script"] + "`" + (": " + ", ".join("`" + s + "`" for s in c["drawn"]) if c["drawn"] else "")) if c["draw_script"] else "none")]) + " |")
    rows += ["", "Shared monster sheets (cells without their own monster art above; the cell's strip row picks the frames):", ""]
    rows += ["- **" + m + "**: " + ", ".join("`" + s + "`" for s in ss) for m, ss in shared.items()]
    return "\n".join(rows)


if __name__ == "__main__":
    t, sh = build()
    print(json.dumps({"cells": t, "shared": sh}, indent=1) if "--json" in sys.argv else markdown(t, sh))
