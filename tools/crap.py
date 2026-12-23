#!/usr/bin/env python3
"""CRAP (Change Risk Anti-Patterns) par fonction. Savoia & Evans 2007.
CRAP = CC^2 * (1 - cov)^3 + CC ; une fonction est "crappy" si CRAP > seuil (30).
Complexite : lizard (multi-langage), compteur GML integre, ou JaCoCo XML.
Couverture : LCOV (--lcov), JaCoCo (--jacoco), sinon 0 % (pire cas)."""
import argparse, fnmatch, json, math, os, re, sys
import xml.etree.ElementTree as ET

EXCL = ['*/node_modules/*', '*/vendor/*', '*/.git/*', '*/dist/*', '*/build/*',
        '*/test/*', '*/tests/*', '*/__tests__/*', '*_test.*', '*.test.*',
        '*.spec.*', '*/test_*.py', '*/conftest.py']

def crap(cc, cov): return cc * cc * (1 - cov) ** 3 + cc

def req_cov(cc, t):  # couverture mini pour CRAP <= t ; None = impossible
    if cc > t: return None
    x = (t - cc) / (cc * cc)
    return 0.0 if x >= 1 else 1 - x ** (1 / 3)

def max_cc(cov, t):  # CC maxi tolérée à couverture constante
    u = (1 - cov) ** 3
    return int(t) if u == 0 else int((-1 + math.sqrt(1 + 4 * u * t)) / (2 * u) + 1e-9)

def norm(p): return os.path.realpath(p).replace('\\', '/')

def read_lcov(path, root):
    files, cur = {}, None
    for line in open(path, encoding='utf-8', errors='replace'):
        line = line.strip()
        if line.startswith('SF:'):
            sf = line[3:].replace('\\', '/')
            sf = sf if re.match(r'^(/|[A-Za-z]:)', sf) else norm(os.path.join(root, sf))
            cur = files.setdefault(sf, {'da': {}, 'br': {}})
        elif cur is None: continue
        elif line.startswith('DA:'):
            p = line[3:].split(','); ln = int(p[0])
            cur['da'][ln] = cur['da'].get(ln, 0) + int(float(p[1]))
        elif line.startswith('BRDA:'):
            p = line[5:].split(','); k = (int(p[0]), ','.join(p[1:-1]))
            cur['br'][k] = cur['br'].get(k, 0) + (0 if p[-1] == '-' else int(float(p[-1])))
        elif line == 'end_of_record': cur = None
    return files

def lookup(files, path):  # chemin exact, sinon plus long suffixe commun (ambigu -> None)
    p = norm(path)
    if p in files: return files[p]
    parts, best, score, tie = p.split('/'), None, 0, False
    for k, v in files.items():
        kp, n = k.split('/'), 0
        while n < min(len(kp), len(parts)) and kp[-1 - n] == parts[-1 - n]: n += 1
        if n > score: best, score, tie = v, n, False
        elif n == score and n: tie = True
    return None if tie else best

def line_cov(rec, a, b, mode):
    if rec is None: return None
    if mode == 'branch':
        br = [t for (ln, _), t in rec['br'].items() if a <= ln <= b]
        if br: return sum(t > 0 for t in br) / len(br)
    da = [h for ln, h in rec['da'].items() if a <= ln <= b]
    return sum(h > 0 for h in da) / len(da) if da else None

# --- GML (GameMaker) : lizard ne le connait pas ---
GML_STRIP = re.compile(r'//[^\n]*|/\*.*?\*/|@"[^"]*"|@\'[^\']*\'|"(?:\\.|[^"\\\n])*"|\'(?:\\.|[^\'\\\n])*\'', re.S)
GML_TOK = re.compile(r'[A-Za-z_]\w*|[{}()=\n]|&&|\|\||\?')
GML_DEC = {'if', 'while', 'for', 'repeat', 'with', 'case', 'until', 'catch', 'and', 'or', '&&', '||', '?'}
GML_KW = {'return', 'static', 'var', 'globalvar', 'new', 'constructor'}

def gml_functions(path):
    src = GML_STRIP.sub(lambda m: re.sub(r'[^\n]', ' ', m.group()), open(path, encoding='utf-8', errors='replace').read())
    src = re.sub(r'\[\s*\?', '[', src).replace('??', '  ')  # accesseur ds_map [? ] et ?? ne sont pas des ternaires
    toks, ln = [], 1
    for m in GML_TOK.finditer(src):
        if m.group() == '\n': ln += 1
        else: toks.append((m.group(), ln))
    unit = os.path.basename(os.path.dirname(path)) + '/' + os.path.splitext(os.path.basename(path))[0]
    top = {'name': '<event> ' + unit, 'start': 1, 'cc': 1, 'depth': 0}
    frames, out, depth, paren, pending = [top], [], 0, 0, None
    for i, (t, l) in enumerate(toks):
        if t == 'function':
            nxt = toks[i + 1][0] if i + 1 < len(toks) else ''
            prv = [x for x, _ in toks[max(0, i - 2):i] if x != '=']
            name = nxt if nxt[:1].isalpha() or nxt[:1] == '_' else (prv[-1] if prv and prv[-1][:1].isalpha() and prv[-1] not in GML_KW else f'<anon@{l}>')
            pending = (name, l, paren)
        elif t == '(': paren += 1
        elif t == ')': paren -= 1
        elif t == '{':
            depth += 1
            if pending and paren == pending[2]:
                frames.append({'name': pending[0], 'start': pending[1], 'cc': 1, 'depth': depth}); pending = None
        elif t == '}':
            if len(frames) > 1 and frames[-1]['depth'] == depth:
                f = frames.pop(); f['end'] = l; out.append(f)
            depth -= 1
        elif t in GML_DEC: frames[-1]['cc'] += 1
    if top['cc'] > 1 or not out: top['end'] = ln; out.append(top)
    return [dict(name=f['name'], file=path, line=f['start'], end=f['end'], cc=f['cc']) for f in out]

def walk(paths, excl):
    for p in paths:
        for d, _, fs in ([(os.path.dirname(p), None, [os.path.basename(p)])] if os.path.isfile(p) else os.walk(p)):
            for f in fs:
                fp = os.path.join(d, f).replace('\\', '/')
                if not any(fnmatch.fnmatch(q, x) for q in (fp, norm(fp)) for x in excl): yield fp

def read_jacoco(path, mode):
    for pkg in ET.parse(path).getroot().iter('package'):
        for cls in pkg.iter('class'):
            for m in cls.iter('method'):
                c = {x.get('type'): (int(x.get('missed')), int(x.get('covered'))) for x in m.findall('counter')}
                key = 'BRANCH' if mode == 'branch' and 'BRANCH' in c else 'LINE' if 'LINE' in c else 'INSTRUCTION'
                mi, co = c.get(key, (1, 0))
                yield dict(name=cls.get('name').split('/')[-1] + '.' + m.get('name'), file=pkg.get('name') + '/' + cls.get('sourcefilename', '?'),
                           line=int(m.get('line', 0)), cc=sum(c.get('COMPLEXITY', (0, 1))), cov=co / (mi + co) if mi + co else None)

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('src', nargs='*', help='dossiers ou fichiers source')
    ap.add_argument('--lcov', action='append', default=[], help='rapport LCOV (repetable)')
    ap.add_argument('--jacoco', action='append', default=[], help='jacoco.xml (complexite + couverture)')
    ap.add_argument('--cov', choices=['line', 'branch'], default='branch', help='branch (defaut, repli line si pas de BRDA) ou line')
    ap.add_argument('--root', default='.', help='base des chemins relatifs du LCOV')
    ap.add_argument('-t', '--threshold', type=float, default=30)
    ap.add_argument('-x', '--exclude', action='append', default=[], help='motif fnmatch a exclure, ex. "*/legacy/*" (repetable)')
    ap.add_argument('--include-tests', action='store_true', help='ne pas exclure tests/vendor par defaut')
    ap.add_argument('--top', type=int, default=25, help='lignes affichees (0 = toutes)')
    ap.add_argument('--json', help='ecrire tous les resultats en JSON')
    ap.add_argument('--fail', action='store_true', help='code retour 1 si une fonction depasse le seuil')
    a = ap.parse_args(); t = a.threshold
    excl = a.exclude + ([] if a.include_tests else EXCL)
    funcs = [f for j in a.jacoco for f in read_jacoco(j, a.cov)]
    files = list(walk(a.src, excl))
    for fp in files:
        if fp.lower().endswith('.gml'): funcs += gml_functions(fp)
    if any(not fp.lower().endswith('.gml') for fp in files):
        try:
            import lizard
            for fi in lizard.analyze([p for p in a.src if not p.lower().endswith('.gml')], exclude_pattern=excl):
                for fn in fi.function_list:
                    funcs.append(dict(name=fn.long_name or fn.name, file=fi.filename.replace('\\', '/'), line=fn.start_line, end=fn.end_line, cc=fn.cyclomatic_complexity))
        except ImportError:
            print('! lizard absent (pip install lizard) : seuls .gml et JaCoCo analyses', file=sys.stderr)
    lcov = {}
    for p in a.lcov:
        for k, v in read_lcov(p, a.root).items():
            r = lcov.setdefault(k, {'da': {}, 'br': {}})
            for kk in ('da', 'br'):
                for x, h in v[kk].items(): r[kk][x] = r[kk].get(x, 0) + h
    for f in funcs:
        if 'cov' not in f:
            start = f['line'] + (1 if f['file'].endswith('.py') and f['end'] > f['line'] else 0)  # ligne def executee a l'import
            f['cov'] = line_cov(lookup(lcov, f['file']), start, f['end'], a.cov) if lcov else None
        c = f['cov'] or 0.0
        f['crap'] = round(crap(f['cc'], c), 1)
        f['crappy'] = f['crap'] > t
        f['req_cov'] = None if req_cov(f['cc'], t) is None else math.ceil(100 * req_cov(f['cc'], t) - 1e-9)
        f['max_cc'] = max_cc(c, t)
    funcs.sort(key=lambda f: -f['crap'])
    bad = [f for f in funcs if f['crappy']]
    unknown = sum(f['cov'] is None for f in funcs)
    load = sum(int(f['cc'] * (1 - (f['cov'] or 0))) + int(f['cc'] // t) for f in bad)  # CRAPload crap4j
    n = len(funcs)
    print(f"{n} fonctions | {len(bad)} > {t:g} ({100 * len(bad) / n if n else 0:.1f} %) | CRAPload {load} | "
          f"couverture inconnue : {unknown} (comptee 0 %) | cov={a.cov if (lcov or a.jacoco) else 'aucune'}\n")
    print('| CRAP | CC | Cov | Fonction | Emplacement | Action |\n|---:|---:|---:|---|---|---|')
    for f in funcs[:a.top or None]:
        cov = '?' if f['cov'] is None else f"{100 * f['cov']:.0f}%"
        if not f['crappy']: act = 'ok' if f['cov'] else 'ok mais non testee'
        elif f['req_cov'] is None: act = f"refactor obligatoire (CC {f['cc']} > {t:g})"
        else: act = f"tests -> cov >= {f['req_cov']}% ou CC <= {f['max_cc']}"
        print(f"| {f['crap']:g} | {f['cc']} | {cov} | `{f['name']}` | {f['file']}:{f['line']} | {act} |")
    if a.json:
        with open(a.json, 'w', encoding='utf-8') as fh: json.dump(funcs, fh, indent=1, ensure_ascii=False)
    sys.exit(1 if a.fail and bad else 0)

if __name__ == '__main__':
    main()
