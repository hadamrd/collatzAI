"""Same as rows.py but memory-light (final values only; prefix values recomputed for merged candidates).
Usage: python3 rows2.py A  (one row)"""
import sys
from collections import defaultdict
a = int(sys.argv[1])


def mulg(p, q): return (-3 * q, p - q)


def prefvals(path):
    val = (1, 0); r = 0; out = [val]
    for c in path:
        x, y = mulg(*val)
        if c == 'R': r += 1
        val = (x + 3 ** r, y); out.append(val)
    return out


bmax = 4 * a * a - a - 3
row = {}
for b in range(0, bmax + 1):
    grp = defaultdict(list)
    stack = [('', 0, 0, (1, 0))]
    while stack:
        path, r, u, val = stack.pop()
        if r == a and u == b:
            grp[val].append(path); continue
        x, y = mulg(*val)
        if r < a: stack.append((path + 'R', r + 1, u, (x + 3 ** (r + 1), y)))
        if u < b: stack.append((path + 'U', r, u + 1, (x + 3 ** r, y)))
    cnt = 0
    for v, L in grp.items():
        if len(L) < 2: continue
        P = [prefvals(p) for p in L]
        for i in range(len(L)):
            for j in range(len(L)):
                if i == j: continue
                p, q = L[i], L[j]; irr = True; d = 0
                for k in range(1, a + b):
                    d += (p[k - 1] == 'R') - (q[k - 1] == 'R')
                    if d == 0 and P[i][k] == P[j][k]: irr = False; break
                if irr: cnt += 1
    if cnt: row[b] = cnt
    del grp
print(f"row a={a} of B0 (complete, b <= {bmax}): {row}", flush=True)
