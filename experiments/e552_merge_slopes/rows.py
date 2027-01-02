"""Exhaustive rows of B0 at E1 up to the PROVED column bound (draft Theorem 2).
Theorem 2 (with the mirror): an element of B0 with p-content (a, b) has b <= (a + r - 2)(2D + 1) + r - 1 <= 4a^2 - a - 3
(r = number of RU steps = number of UR steps <= a, D = max |gap| <= r).  So row a of B0 is a FINITE polynomial, and
enumerating all path pairs of content (a, b), b <= 4a^2 - a - 3, determines it completely.
Method: all paths with a R-steps and b U-steps; V(p) = sum_i 3^{N_i} g^{n-i} reduced mod g^2 + g + 3 (exact integers,
Lemma IV.1.2: merge iff equal V at equal content); group equal V; ordered pairs p != q in a group are merges;
irreducible iff no proper prefix j with gap 0 and equal prefix value.  Usage: python3 rows.py AMAX"""
import sys
from collections import defaultdict
AMAX = int(sys.argv[1])


def mulg(p, q): return (-3 * q, p - q)


def paths_values(a, b):
    """DFS: yields (path, list of prefix values) for all paths with a R and b U."""
    out = []
    n = a + b

    def rec(path, r, u, val, pref):
        if r == a and u == b:
            out.append((path, pref)); return
        if r < a:
            x, y = mulg(*val); nv = (x + 3 ** (r + 1), y)
            rec(path + 'R', r + 1, u, nv, pref + [nv])
        if u < b:
            x, y = mulg(*val); nv = (x + 3 ** r, y)
            rec(path + 'U', r, u + 1, nv, pref + [nv])
    rec('', 0, 0, (1, 0), [(1, 0)])
    return out


for a in range(2, AMAX + 1):
    bmax = 4 * a * a - a - 3
    row = {}
    for b in range(0, bmax + 1):
        pv = paths_values(a, b)
        grp = defaultdict(list)
        for path, pref in pv: grp[pref[-1]].append((path, pref))
        cnt = 0
        for v, L in grp.items():
            if len(L) < 2: continue
            for i in range(len(L)):
                for j in range(len(L)):
                    if i == j: continue
                    (p, pp), (q, qq) = L[i], L[j]
                    irr = True; d = 0
                    for k in range(1, a + b):
                        d += (p[k - 1] == 'R') - (q[k - 1] == 'R')
                        if d == 0 and pp[k] == qq[k]: irr = False; break
                    if irr: cnt += 1
        if cnt: row[b] = cnt
    print(f"row a={a} of B0 (complete, b <= {bmax}): {row}", flush=True)
