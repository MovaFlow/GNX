#!/usr/bin/env python3
"""Block coverage for GNX's own GML.

instrument(src_dir, dst_dir) copies a GML folder and, in the GNX topic files only
(gml_GlobalScript_s_gnx_*.gml except s_gnx_harness), puts a probe `gnx_bcov(N);`
- as the first statement of every function body and every `{ }` statement block,
- after every `case x:` / `default:` label,
- around braceless bodies of if / else / for / while / with / repeat:
  `if (x) foo();` -> `if (x) { gnx_bcov(N); foo(); }`.
Struct literals, enum bodies and switch bodies are left alone. A braceless body whose end
cannot be found for sure (a statement without `;`) is left unwrapped rather than guessed.
Probes are inserted on the line they belong to, so original line numbers stay valid.

Every `game_end();` in the GNX files (harness included) becomes
`{ gnx_bcov_flush(); game_end(); }`, and a new script gml_GlobalScript_s_gnx_bcov.gml holds the
runtime: one preallocated global array, gnx_bcov_flush writes `N count` lines to gnx_cov.txt in
the game's save folder. The normal build has none of this.

Map written next to the build: [{"file": name, "line": original line}, ...] indexed by probe N.

    py tools/gml_cov.py <src_gml_dir> <dst_dir>     instrument, print probe count
"""
import json
import re
import shutil
import sys
from pathlib import Path

TOPIC = re.compile(r"^gml_GlobalScript_s_gnx_\w+\.gml$")
NO_PROBES = {"gml_GlobalScript_s_gnx_harness.gml"}
RUNTIME_FILE = "gml_GlobalScript_s_gnx_bcov.gml"
MAP_FILE = "gnx_cov_map.json"
INIT_FILE = "gml_GlobalScript_s_initials.gml"

WORD_OPS = {"and", "or", "xor", "not", "mod", "div", "then"}
MULTI = ["[?", "[@", "[|", "[#", "[$", "??=", "??", "==", "!=", "<=", ">=", "&&", "||", "^^", "++", "--",
         "+=", "-=", "*=", "/=", "|=", "&=", "^=", "%=", "<<", ">>", "=>"]
OPEN, CLOSE = {"(", "[", "{", "[?", "[@", "[|", "[#", "[$"}, {")", "]", "}"}


class Tok:
    __slots__ = ("kind", "text", "start", "end", "line")

    def __init__(self, kind, text, start, end, line):
        self.kind, self.text, self.start, self.end, self.line = kind, text, start, end, line

    def __repr__(self):
        return f"{self.kind}:{self.text}@{self.line}"


def tokenize(src):
    """Tokens of GML source: id, num, str, op. Comments, whitespace and # directives are skipped."""
    toks, i, n, line = [], 0, len(src), 1
    line_start = True  # only whitespace so far on this line
    while i < n:
        c = src[i]
        if c == "\n":
            line, i, line_start = line + 1, i + 1, True
            continue
        if c in " \t\r\f\v":
            i += 1
            continue
        if src.startswith("//", i):
            j = src.find("\n", i)
            i = n if j < 0 else j
            continue
        if src.startswith("/*", i):
            j = src.find("*/", i + 2)
            j = n if j < 0 else j + 2
            line += src.count("\n", i, j)
            i = j
            continue
        if c == "#" and line_start and re.match(r"#[A-Za-z]", src[i:i + 2]):  # #region, #macro, #define
            j = src.find("\n", i)
            i = n if j < 0 else j
            continue
        line_start = False
        s, ln = i, line
        if c == "@" and i + 1 < n and src[i + 1] in "\"'":  # verbatim string: no escapes, may span lines
            q = src[i + 1]
            j = src.find(q, i + 2)
            j = n if j < 0 else j + 1
            line += src.count("\n", i, j)
            toks.append(Tok("str", src[s:j], s, j, ln))
            i = j
            continue
        if c in "\"'" or (c == "$" and i + 1 < n and src[i + 1] == '"'):
            q = '"' if c == "$" else c
            j = i + (2 if c == "$" else 1)
            while j < n and src[j] != q:
                if src[j] == "\\":
                    j += 1
                if j < n and src[j] == "\n":
                    line += 1
                j += 1
            j = min(n, j + 1)
            toks.append(Tok("str", src[s:j], s, j, ln))
            i = j
            continue
        m = re.match(r"[A-Za-z_]\w*", src[i:i + 200])
        if m:
            toks.append(Tok("id", m.group(), s, s + m.end(), ln))
            i = s + m.end()
            continue
        m = re.match(r"0x[0-9A-Fa-f]+|\$[0-9A-Fa-f]+|#[0-9A-Fa-f]{6}\b|\d+\.?\d*(?:[eE][-+]?\d+)?|\.\d+", src[i:i + 200])
        if m:
            toks.append(Tok("num", m.group(), s, s + m.end(), ln))
            i = s + m.end()
            continue
        for op in MULTI:
            if src.startswith(op, i):
                break
        else:
            op = c
        toks.append(Tok("op", op, s, s + len(op), ln))
        i += len(op)
    return toks


def match_all(toks):
    """index of the matching closer for every opener (parens, brackets, accessors, braces)"""
    pairs, stack = {}, []
    for k, t in enumerate(toks):
        if t.kind != "op":
            continue
        if t.text in OPEN:
            stack.append(k)
        elif t.text in CLOSE and stack:
            pairs[stack.pop()] = k
    return pairs


def is_word(t, *words):
    return t is not None and t.kind == "id" and t.text in words


class Instrumenter:
    def __init__(self, src, fname, first_id):
        self.src, self.fname = src, fname
        self.t = tokenize(src)
        self.pairs = match_all(self.t)
        self.after = {}   # token index -> text put right after the token
        self.before = {}  # token index -> text put right before the token
        self.probes = []  # (file, line) per probe, in order of N
        self.next_id = first_id
        self.skipped = 0  # braceless bodies left unwrapped

    def tok(self, k):
        return self.t[k] if 0 <= k < len(self.t) else None

    def probe(self, line):
        n = self.next_id
        self.next_id += 1
        self.probes.append({"file": self.fname, "line": line})
        return f"gnx_bcov({n});"

    def line_of(self, k):
        t = self.tok(k)
        return t.line if t else self.t[-1].line

    # --- statement end (for braceless bodies) ---
    def stmt_end(self, j):
        """index of the last token of the statement starting at j, or None when not sure"""
        t = self.tok(j)
        if t is None:
            return None
        if t.text == "{":
            return self.pairs.get(j)
        if t.kind == "id":
            w = t.text
            if w in ("if", "while", "with", "repeat", "for", "switch"):
                m = self.cond_end(j)
                if m is None:
                    return None
                if w == "switch":
                    return self.pairs.get(m + 1) if self.tok(m + 1) and self.tok(m + 1).text == "{" else None
                e = self.stmt_end(m + 1 + is_word(self.tok(m + 1), "then"))
                if e is None:
                    return None
                if w == "if" and is_word(self.tok(e + 1), "else"):
                    return self.stmt_end(e + 2)
                return e
            if w == "do":
                e = self.stmt_end(j + 1)
                if e is None or not is_word(self.tok(e + 1), "until"):
                    return None
                m = self.cond_end(e + 1)
                if m is None:
                    return None
                return m + 1 if self.tok(m + 1) and self.tok(m + 1).text == ";" else m
            if w == "try":
                e = self.pairs.get(j + 1) if self.tok(j + 1) and self.tok(j + 1).text == "{" else None
                while e is not None and is_word(self.tok(e + 1), "catch", "finally"):
                    k = e + 2
                    if self.tok(e + 1).text == "catch" and self.tok(k) and self.tok(k).text == "(":
                        k = self.pairs.get(k, -2) + 1
                    e = self.pairs.get(k) if self.tok(k) and self.tok(k).text == "{" else None
                return e
            if w in ("function", "enum", "else", "case", "default", "until", "catch", "finally") or w in WORD_OPS:
                return None
        elif t.kind == "op" and t.text not in ("(",):
            return None  # ++x; / -x; / ; ... : rare, not worth guessing
        # simple statement: up to ';' outside brackets
        k = j
        while k < len(self.t):
            u = self.t[k]
            if u.kind == "op":
                if u.text == ";":
                    return k
                if u.text in OPEN:
                    c = self.pairs.get(k)
                    if c is None:
                        return None
                    k = c
                elif u.text in CLOSE:
                    return None  # end of the enclosing block before any ';'
            elif k > j and is_word(u, "else", "case", "default"):
                return None
            nxt = self.tok(k + 1)
            if nxt and nxt.line > self.line_of(k) and self.ends_expr(k) and self.starts_stmt(k + 1):
                return None  # statement without ';' (a new one starts on the next line)
            k += 1
        return None

    def ends_expr(self, k):
        t = self.t[k]
        if t.kind in ("num", "str"):
            return True
        if t.kind == "id":
            return t.text not in WORD_OPS and t.text not in ("return", "var", "new", "delete", "throw")
        return t.text in (")", "]", "}")

    def starts_stmt(self, k):
        t = self.t[k]
        return t.kind == "id" and t.text not in WORD_OPS

    def cond_end(self, j):
        """index of the ')' closing the condition of the keyword at j, None when the condition is not one
        parenthesised group (e.g. `if (a) && (b)` or `if a == b`)"""
        p = j + 1
        if not (self.tok(p) and self.tok(p).text == "("):
            return None
        m = self.pairs.get(p)
        if m is None:
            return None
        nxt = self.tok(m + 1)
        if nxt is None:
            return None
        if nxt.kind == "op" and nxt.text not in ("{", "("):
            return None
        if nxt.kind == "id" and nxt.text in WORD_OPS and nxt.text != "then":
            return None
        return m

    def wrap(self, j):
        """braceless body starting at token j: `{ probe;` before it, `}` after its end"""
        t = self.tok(j)
        if t is None or t.text == "{" or t.text == ";":
            return
        e = self.stmt_end(j)
        if e is None:
            self.skipped += 1
            return
        self.before[j] = self.before.get(j, "") + "{ " + self.probe(t.line) + " "
        self.after[e] = " }" + self.after.get(e, "")

    def run(self, probes=True):
        t, pairs = self.t, self.pairs
        kinds = {}  # '{' index -> block | switch | struct | enum
        opener = {b: a for a, b in pairs.items()}
        for k, u in enumerate(t):
            if u.text != "{" or u.kind != "op":
                continue
            prev = self.tok(k - 1)
            if prev is None or prev.text in (";", "{", "}") and prev.kind == "op":
                kinds[k] = "block"
            elif prev.kind == "id" and prev.text in ("else", "do", "try", "finally", "constructor"):
                kinds[k] = "block"
            elif prev.text == ")" and prev.kind == "op":
                o = opener.get(k - 1)
                kinds[k] = "switch" if o is not None and is_word(self.tok(o - 1), "switch") else "block"
            elif prev.kind == "id" and is_word(self.tok(k - 2), "enum"):
                kinds[k] = "enum"
            elif prev.text == "then":
                kinds[k] = "block"
            else:
                kinds[k] = "struct"  # may be a case-label block: fixed below
        # case / default labels: inside a switch body, at that body's own level
        case_colons = set()
        for o, kind in kinds.items():
            if kind != "switch":
                continue
            k, c = o + 1, pairs.get(o, len(t))
            while k < c:
                u = t[k]
                if u.kind == "op" and u.text in OPEN and k in pairs:
                    k = pairs[k] + 1
                    continue
                if is_word(u, "case", "default"):
                    q = k + 1
                    while q < c and not (t[q].kind == "op" and t[q].text == ":"):
                        q = pairs[q] if t[q].kind == "op" and t[q].text in OPEN and q in pairs else q
                        q += 1
                    case_colons.add(q)
                    k = q
                k += 1
        for q in case_colons:
            if self.tok(q + 1) and self.tok(q + 1).text == "{":
                kinds[q + 1] = "block"

        out_flush = []
        for k, u in enumerate(t):
            if u.kind == "id" and u.text == "game_end" and self.tok(k + 1) and self.tok(k + 1).text == "(" \
                    and self.tok(k + 2) and self.tok(k + 2).text == ")" and self.tok(k + 3) and self.tok(k + 3).text == ";":
                out_flush.append(k)
        if probes:
            for k, u in enumerate(t):
                if u.kind == "op" and u.text == "{" and kinds.get(k) == "block":
                    self.after[k] = self.after.get(k, "") + " " + self.probe(self.line_of(k + 1))
                elif k in case_colons and not (self.tok(k + 1) and self.tok(k + 1).text == "{"):
                    self.after[k] = self.after.get(k, "") + " " + self.probe(self.line_of(k + 1))
                elif u.kind == "id" and u.text in ("if", "while", "for", "with", "repeat"):
                    m = self.cond_end(k)
                    if m is None:
                        if self.tok(k + 1) and self.tok(k + 1).text == "(":
                            self.skipped += 1
                        continue
                    self.wrap(m + 1 + is_word(self.tok(m + 1), "then"))
                elif is_word(u, "else") and not is_word(self.tok(k + 1), "if"):
                    self.wrap(k + 1)
        for k in out_flush:
            self.before[k] = self.before.get(k, "") + "{ gnx_bcov_flush(); "
            self.after[k + 3] = " }" + self.after.get(k + 3, "")
        return self.render()

    def render(self):
        parts, pos = [], 0
        for k, u in enumerate(self.t):
            b, a = self.before.get(k), self.after.get(k)
            if b is None and a is None:
                continue
            parts.append(self.src[pos:u.start])
            if b:
                parts.append(b)
            parts.append(self.src[u.start:u.end])
            if a:
                parts.append(a)
            pos = u.end
        parts.append(self.src[pos:])
        return "".join(parts)


RUNTIME = """// GNX: coverage runtime (coverage build only, written by tools/gml_cov.py)
// global.gnx_bcov_n is created once at the top of scr_create_initials: reloads, travel and mod-menu
// APPLY call it again and keep the counts. (gnx_cov_hit / global.gnx_cov are GNX's older feature counters.)
function gnx_bcov(arg0)
{
    global.gnx_bcov_n[@ arg0] += 1;  // [@ ]: no copy-on-write of the whole array per hit
}


function gnx_bcov_flush()
{
    var _a = global.gnx_bcov_n;
    var _n = array_length(_a);
    var _s = "";
    for (var _i = 0; _i < _n; _i++)
    {
        if (_a[_i] > 0)
            _s += string(_i) + " " + string(_a[_i]) + chr(10);
    }
    var _f = file_text_open_write("gnx_cov.txt");
    file_text_write_string(_f, _s);
    file_text_close(_f);
}
"""


def instrument(src_dir, dst_dir):
    """copy src_dir to dst_dir with probes; returns (probe map, skipped bodies)"""
    src_dir, dst_dir = Path(src_dir), Path(dst_dir)
    if dst_dir.exists():
        shutil.rmtree(dst_dir)
    shutil.copytree(src_dir, dst_dir)
    for p in src_dir.glob("*.gml"):
        if re.search(r"\bgnx_bcov", p.read_text(encoding="utf-8-sig")):
            raise RuntimeError(f"{p.name} already uses the name gnx_bcov*: rename the probe in tools/gml_cov.py")
    probes, skipped = [], 0
    for p in sorted(src_dir.glob("*.gml")):
        if not TOPIC.match(p.name):
            continue
        src = p.read_text(encoding="utf-8-sig")
        ins = Instrumenter(src, p.name, len(probes))
        out = ins.run(probes=p.name not in NO_PROBES)
        probes += ins.probes
        skipped += ins.skipped
        (dst_dir / p.name).write_text(out, encoding="utf-8", newline="")
    (dst_dir / RUNTIME_FILE).write_text(RUNTIME, encoding="utf-8")
    ini = dst_dir / INIT_FILE
    src = ini.read_text(encoding="utf-8-sig")
    src, k = re.subn(r"(function scr_create_initials\(\)\s*\{)", lambda m: m.group(1) +
                     f' if (!variable_global_exists("gnx_bcov_n")) global.gnx_bcov_n = array_create({max(1, len(probes))}, 0);',
                     src, count=1)
    if k != 1:
        raise RuntimeError(f"scr_create_initials not found in {INIT_FILE}")
    ini.write_text(src, encoding="utf-8", newline="")
    return probes, skipped


def to_lcov(probes, hits, src_dir, out):
    """hits: {probe N: count}. One DA per probe (same line twice: counts add up, crap.py does the same)."""
    by_file = {}
    for n, p in enumerate(probes):
        by_file.setdefault(p["file"], []).append((p["line"], hits.get(n, 0)))
    lines = []
    for f in sorted(by_file):
        lines.append(f"SF:{(Path(src_dir) / f).resolve().as_posix()}")
        da = {}
        for ln, h in by_file[f]:
            da[ln] = da.get(ln, 0) + h
        lines += [f"DA:{ln},{h}" for ln, h in sorted(da.items())]
        lines.append(f"LH:{sum(1 for h in da.values() if h)}")
        lines.append(f"LF:{len(da)}")
        lines.append("end_of_record")
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    Path(out).write_text("\n".join(lines) + "\n", encoding="utf-8")


def read_hits(path, into):
    """add one gnx_cov.txt (`N count` lines) into the dict `into`"""
    for line in Path(path).read_text(encoding="utf-8", errors="replace").splitlines():
        a = line.split()
        if len(a) == 2 and a[0].isdigit():
            into[int(a[0])] = into.get(int(a[0]), 0) + int(float(a[1]))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    pr, sk = instrument(sys.argv[1], sys.argv[2])
    (Path(sys.argv[2]).parent / MAP_FILE).write_text(json.dumps(pr), encoding="utf-8")
    print(f"{len(pr)} probes, {sk} braceless bodies left unwrapped")
