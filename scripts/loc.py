"""Static line counts and module import graph for a Lean project src dir (read-only)."""
import sys, os, re, json, collections
src = sys.argv[1]
mods = {}
for root, _, files in os.walk(src):
    for f in files:
        if f.endswith('.lean'):
            p = os.path.join(root, f)
            mod = os.path.relpath(p, src)[:-5].replace(os.sep, '.')
            txt = open(p, encoding='utf8').read()
            # strip block comments (non-nested approx) and line comments for "code" lines
            code = re.sub(r'/-.*?-/', lambda m: '\n'*m.group(0).count('\n'), txt, flags=re.S)
            code_lines = [l for l in code.splitlines() if l.strip() and not l.strip().startswith('--')]
            imps = re.findall(r'^import\s+(\S+)', txt, re.M)
            decls = re.findall(r'^(?:@\[[^\]]*\]\s*)?(?:private\s+|protected\s+|noncomputable\s+)*(theorem|lemma|def|structure|class|instance|abbrev)\s+([^\s:({\[]+)', txt, re.M)
            mods[mod] = dict(lines=len(txt.splitlines()), code=len(code_lines), imports=imps, ndecl=len(decls))
by = collections.defaultdict(lambda: [0, 0, 0, 0])
for m, d in mods.items():
    parts = m.split('.')
    key = '.'.join(parts[:2]) if parts[0] in ('New', 'Lib') else parts[0]
    b = by[key]; b[0] += 1; b[1] += d['code']; b[2] += d['lines']; b[3] += d['ndecl']
tot = [sum(v[i] for v in by.values()) for i in range(4)]
print(f"{'folder':40s} files  code  lines  decls")
for k, v in sorted(by.items(), key=lambda kv: -kv[1][1]):
    print(f"{k:40s} {v[0]:5d} {v[1]:6d} {v[2]:6d} {v[3]:6d}")
print(f"{'TOTAL':40s} {tot[0]:5d} {tot[1]:6d} {tot[2]:6d} {tot[3]:6d}")
for top in ('New', 'Lib'):
    s = [sum(d[k] for m, d in mods.items() if m.startswith(top + '.')) for k in ('code', 'lines')]
    print(top, 'code', s[0], 'lines', s[1])
json.dump(mods, open(sys.argv[2], 'w'), indent=0)
