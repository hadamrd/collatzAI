"""e426: feasibility of the centre-free discriminant route (wall.md 7.7).  At each digit the condition 'discriminant digit
vanishes' is one quadratic congruence on delta = F(u+a) - F(u'+b) in F_3^3 (D'-jet components [1,2,3], Lucas period 18),
shifted by a carry target.  A quadric in F_3^3 has <= 15 points (degenerate) / ~9 (smooth): so P(pass) <= mass of the top-15
(top-9) atoms of delta's law.  Reports the max over untied states (u != u' mod 18) and over all states.  Route closes if the
per-digit bound < 1/sqrt(3) = 0.577 (weight 3 per two discriminant digits).
Usage: python e426_disc_digit.py THETA
"""
import sys
from math import comb
from collections import defaultdict
th = float(sys.argv[1]); A = [1, 2, 3]; L = 18
Q = defaultdict(float); p = 1 - th
for a in range(1, 3000):
    Q[a % L] += p; p *= th
    if p < 1e-20: break
FV = {r: tuple(comb(L * 50 + r, m) * (-1) ** ((L * 50 + r - m) % 2) % 3 for m in A) for r in range(L)}
res = {}
for tag, cond in (("untied", lambda u, up: u != up), ("all", lambda u, up: True)):
    b9 = b15 = 0.0
    for u in range(L):
        for up in range(L):
            if not cond(u, up): continue
            d = defaultdict(float)
            for ra, wa in Q.items():
                for rb, wb in Q.items():
                    d[tuple((x - y) % 3 for x, y in zip(FV[(u + ra) % L], FV[(up + rb) % L]))] += wa * wb
            v = sorted(d.values(), reverse=True); b9 = max(b9, sum(v[:9])); b15 = max(b15, sum(v[:15]))
    res[tag] = (b9, b15)
    print(f" {tag}: max top-9 mass = {b9:.4f} (3*b9^2 = {3*b9*b9:.3f})   max top-15 mass = {b15:.4f} (3*b15^2 = {3*b15*b15:.3f})")
print(" generic (uniform delta): top-9 = 1/3 -> 3*(1/3)^2 = 1/3")
