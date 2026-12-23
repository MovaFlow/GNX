#!/usr/bin/env python3
"""Self-check of tools/gml_cov.py: py tools/test_gml_cov.py (exit 0 = pass)."""
import re
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gml_cov  # noqa: E402

SAMPLE = r'''// GNX: sample { not a block }
enum gnx_e { A, B }

function f(arg0)
{
    var _s = "if (x) { y(); }";   /* if (z) w(); { */
    var _v = @"multi
line { if (a) b(); }";
    var _t = {a: 1, b: {c: 2}, f: function(x) { return x; }};
    var _m = global.map[? "key"];
    if (arg0) foo();
    else bar();
    if (arg0 > 1)
        for (var i = 0; i < 3; i++)
            if (i) baz(i); else qux(i);
    else if (arg0 < 0)
        with (obj_x) y = 1;
    while (arg0--) { tick(); }
    repeat (3) _m += 1;
    switch (arg0)
    {
        case 1: return 1;
        case 2:
        {
            break;
        }
        default:
            exit;
    }
    if (arg0) exit
    var _after = 1;
    game_end();
    return _t;
}
'''


def toks(src):
    return [(t.kind, t.text) for t in gml_cov.tokenize(src)]


def strip_probes(tl):
    out, i = [], 0
    while i < len(tl):
        if tl[i] == ("id", "gnx_bcov") and tl[i + 4] == ("op", ";"):
            i += 5
            continue
        out.append(tl[i])
        i += 1
    return out


def only_braces_added(orig, new):
    """new = orig with some '{' / '}' tokens added (and the flush call): orig is a subsequence of new"""
    new = [t for t in new if t != ("id", "gnx_bcov_flush")]
    j = 0
    for t in new:
        if j < len(orig) and t == orig[j]:
            j += 1
        elif t[1] not in ("{", "}", "(", ")", ";"):
            return False, t
    return j == len(orig), None


def check(src, name):
    ins = gml_cov.Instrumenter(src, name, 0)
    out = ins.run()
    assert out.count("\n") == src.count("\n"), f"{name}: line count changed"
    ok, bad = only_braces_added(toks(src), strip_probes(toks(out)))
    assert ok, f"{name}: tokens differ apart from probes and braces (first extra: {bad})"
    for t in gml_cov.tokenize(src):
        if t.kind == "str":
            assert src[t.start:t.end] in out, f"{name}: string changed: {src[t.start:t.end]!r}"
    for c in re.findall(r"//[^\n]*|/\*.*?\*/", src, re.S):
        assert c in out, f"{name}: comment changed: {c!r}"
    return ins, out


def main():
    ins, out = check(SAMPLE, "sample.gml")
    lines = out.splitlines()
    # strings, comments, enum and struct literals are untouched
    assert lines[0] == SAMPLE.splitlines()[0]
    assert "enum gnx_e { A, B }" in out
    assert 'var _s = "if (x) { y(); }";   /* if (z) w(); { */' in out
    assert 'line { if (a) b(); }";' in out
    assert "{a: 1, b: {c: 2}, f: function(x) { gnx_bcov(" in out  # method body probed, struct not
    assert 'global.map[? "key"];' in out
    # braceless bodies get braces
    assert re.search(r"if \(arg0\) \{ gnx_bcov\(\d+\); foo\(\); \}", out)
    assert re.search(r"else \{ gnx_bcov\(\d+\); bar\(\); \}", out)
    assert re.search(r"if \(i\) \{ gnx_bcov\(\d+\); baz\(i\); \} else \{ gnx_bcov\(\d+\); qux\(i\); \}", out)
    assert re.search(r"repeat \(3\) \{ gnx_bcov\(\d+\); _m \+= 1; \}", out)
    assert re.search(r"with \(obj_x\) \{ gnx_bcov\(\d+\); y = 1; \}", out)
    # the for body (an if/else) is wrapped whole, and the outer if body (the for) too
    for_line = next(l for l in lines if "for (var i" in l)
    assert re.search(r"\{ gnx_bcov\(\d+\); for \(", for_line), for_line
    assert lines[SAMPLE.splitlines().index("            if (i) baz(i); else qux(i);")].rstrip().endswith("} } }")
    # blocks, cases, function body
    assert re.search(r"while \(arg0--\) \{ gnx_bcov\(\d+\); tick\(\); \}", out)
    assert re.search(r"^\{ gnx_bcov\(\d+\);$", out, re.M)  # function body
    assert re.search(r"switch \(arg0\)\n    \{\n", out)  # switch body: no probe before the first case
    assert re.search(r"case 1: gnx_bcov\(\d+\); return 1;", out)
    assert re.search(r"case 2:\n        \{ gnx_bcov\(\d+\);", out)  # case block: one probe, in the block
    assert not re.search(r"case 2: gnx_bcov", out)
    assert re.search(r"default: gnx_bcov\(\d+\);", out)
    # a statement without ';' is not guessed at
    assert "    if (arg0) exit\n" in out and ins.skipped == 1
    assert "{ gnx_bcov_flush(); game_end(); }" in out
    # probe map: N in order, original line numbers
    ns = [int(n) for n in re.findall(r"gnx_bcov\((\d+)\)", out)]
    assert sorted(ns) == list(range(len(ins.probes))), ns
    for n in ns:
        ln = next(i for i, l in enumerate(lines, 1) if f"gnx_bcov({n})" in l)
        assert ins.probes[n]["line"] in (ln, ln + 1), (n, ins.probes[n], ln)
    # lcov output
    with tempfile.TemporaryDirectory() as tmp:
        lc = Path(tmp) / "lcov.info"
        gml_cov.to_lcov(ins.probes, {0: 3}, tmp, lc)
        text = lc.read_text()
        assert text.startswith("SF:") and "end_of_record" in text and "DA:6,3" in text, text[:200]
    # the real GNX sources, when present: same tokens apart from probes and braces in every file
    gml = Path(__file__).resolve().parent.parent / "GNX" / "gml"
    real = [p for p in sorted(gml.glob("*.gml")) if gml_cov.TOPIC.match(p.name)]
    for p in real:
        check(p.read_text(encoding="utf-8-sig"), p.name)
    print(f"test_gml_cov: OK ({len(ins.probes)} probes in the sample, {len(real)} GNX files checked)")


if __name__ == "__main__":
    main()
