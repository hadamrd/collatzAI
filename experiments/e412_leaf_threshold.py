"""e412: worst-case digit costs for the derivative D' (components m = 1..n of the Taylor jet), and the threshold of the
leaf envelope sum  sum_l sum_j 3^j P(D' has >= 2 roots in the parent ball of radius 3^-(l-1), phi'_b >= j)  (wall 4c).
c'_n := max over states u,u' and targets of P( F(u+a) - F(u'+a') = t ),  F(x) = (C(x,m)(-1)^(x-m) mod 3)_{m=1..n},
computed exactly over residues mod 2*3^e.  The l-direction (j = 2l) costs (9 c'_1 c'_2)^l; the j-direction ~ (3 c'_n)^l -> A2^l.
Also the pointwise (D, D') costs c_2 for comparison.  Prints the theta where 9 c'_1 c'_2 = 1.
Usage: python e412_leaf_threshold.py
"""
from math import comb
from collections import defaultdict
from scipy.optimize import brentq
def cmax(th, ms, L, AM=400):
    p = [(1 - th) * th ** (a - 1) for a in range(1, AM + 1)]; q = defaultdict(float)
    for a, w in enumerate(p, 1): q[a % L] += w
    F = lambda x: tuple(comb(x, m) * (-1) ** ((x - m) % 2) % 3 for m in ms)
    best = 0
    for u in range(L):
        for up in range(L):
            d = defaultdict(float)
            for ra, wa in q.items():
                fa = F(L * 40 + u + ra)
                for rb, wb in q.items():
                    d[tuple((x - y) % 3 for x, y in zip(fa, F(L * 40 + up + rb)))] += wa * wb
            best = max(best, max(d.values()))
    return best
def row(th):
    c1p = cmax(th, [1], 6); c2p = cmax(th, [1, 2], 6); c3p = cmax(th, [1, 2, 3], 18); c2 = cmax(th, [0, 1], 6)
    return c1p, c2p, c3p, c2
for th in (0.5, 0.5002, 0.51, 0.52, 0.55, 0.6):
    c1p, c2p, c3p, c2 = row(th)
    print(f"theta={th}: c'_1={c1p:.4f} c'_2={c2p:.4f} c'_3={c3p:.4f}  9c'_1c'_2={9*c1p*c2p:.4f}  3c'_3={3*c3p:.4f}   (pointwise 3c_2={3*c2:.4f})")
f = lambda th: (lambda r: 9 * r[0] * r[1] - 1)(row(th))
print("9 c'_1 c'_2 = 1 at theta =", brentq(f, 0.5, 0.9, xtol=1e-6))
