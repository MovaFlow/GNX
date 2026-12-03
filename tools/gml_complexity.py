"""Cyclomatic complexity of GNX's own GML functions, with a ratchet.

Counts, per function in GNX/gml/gml_GlobalScript_s_gnx_*.gml: 1 + one per if, while, for, repeat, with, case,
until, catch, and, or, &&, ||, ? (comments and strings removed first).

  python tools/gml_complexity.py              top 20
  python tools/gml_complexity.py --check      fail if a function went over its recorded value in
                                              tools/gml_complexity_baseline.json, or a new one is over LIMIT
  python tools/gml_complexity.py --update     record today's values for functions over LIMIT

Needs the sources in GNX/gml (git-ignored); without them it says so and exits 0.
"""
import argparse
import glob
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASELINE = ROOT / "tools" / "gml_complexity_baseline.json"
LIMIT = 30

DECISION = re.compile(r"\b(?:if|while|for|repeat|with|case|until|catch|and|or)\b|&&|\|\||\?")
FUNC = re.compile(r"^function\s+(\w+)\s*\(", re.M)


def strip_code(text):
    """Blank out comments and string literals, keep line count."""
    out, i, n = [], 0, len(text)
    while i < n:
        c = text[i]
        if text.startswith("//", i):
            j = text.find("\n", i)
            i = n if j < 0 else j
        elif text.startswith("/*", i):
            j = text.find("*/", i + 2)
            j = n if j < 0 else j + 2
            out.append("\n" * text.count("\n", i, j))
            i = j
        elif c in "\"'":
            j = i + 1
            while j < n and text[j] != c and text[j] != "\n":
                j += 2 if text[j] == "\\" else 1
            out.append('""')
            i = j + 1
        else:
            out.append(c)
            i += 1
    return "".join(out)


def functions(text):
    """Yield (name, body) for each top-level function."""
    code = strip_code(text)
    for m in FUNC.finditer(code):
        start = code.find("{", m.end())
        depth, j = 0, start
        while j < len(code):
            depth += {"{": 1, "}": -1}.get(code[j], 0)
            if depth == 0:
                break
            j += 1
        yield m.group(1), code[start:j + 1]


def measure(gml_dir):
    result = {}
    for f in sorted(glob.glob(str(gml_dir / "gml_GlobalScript_s_gnx_*.gml"))):
        for name, body in functions(Path(f).read_text(encoding="utf-8", errors="replace")):
            result[name] = 1 + len(DECISION.findall(body))
    return result


def check(cc, baseline):
    problems = []
    for name, v in sorted(cc.items()):
        limit = max(LIMIT, baseline.get(name, 0))
        if v > limit:
            was = f"recorded {baseline[name]}" if name in baseline else f"limit {LIMIT}"
            problems.append(f"{name}: complexity {v} ({was})")
    return problems


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--update", action="store_true")
    a = ap.parse_args()
    gml = ROOT / "GNX" / "gml"
    if not any(gml.glob("gml_GlobalScript_s_gnx_*.gml")):
        print("gml_complexity: GNX/gml not present (sources are not in the repository), skipped")
        return 0
    cc = measure(gml)
    baseline = json.loads(BASELINE.read_text(encoding="utf-8")) if BASELINE.exists() else {}
    if a.update:
        over = {k: v for k, v in sorted(cc.items(), key=lambda kv: -kv[1]) if v > LIMIT}
        BASELINE.write_text(json.dumps(over, indent=1) + "\n", encoding="utf-8", newline="\n")
        print(f"gml_complexity: recorded {len(over)} function(s) over {LIMIT}")
        return 0
    if a.check:
        problems = check(cc, baseline)
        for p in problems:
            print("FAIL", p)
        lowered = [k for k, v in baseline.items() if cc.get(k, 0) < v]
        if lowered:
            print(f"note: {len(lowered)} function(s) now below their recorded value; run --update to lock it in")
        print(f"gml_complexity: {len(cc)} functions, {sum(v > LIMIT for v in cc.values())} over {LIMIT}, "
              f"{len(problems)} problem(s)")
        return 1 if problems else 0
    for name, v in sorted(cc.items(), key=lambda kv: -kv[1])[:20]:
        print(f"{v:5}  {name}")
    print(f"{len(cc)} functions, {sum(v > LIMIT for v in cc.values())} over {LIMIT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
