"""Exp 16: where is the stationary density of the lambda=2 dual chain small?

Backward maps (preimages): b1(z) = 4z (always, weight 1/4), b2(z) = (4z-2)/3 (if z = 2 mod 9, weight 3/4),
b3(z) = (2z-1)/3 (if z = 8 mod 9, weight 3/2).  Pointwise d(z) = sum over the available b_i of weight * d(b_i z).
For short words w over {1,2,3}, find rational fixed points z = w(z) lying in Z_3 cap U with each step legal,
and report d_12 there, with the loop weight of w.  Low/high d should correlate with loop weight per step.
Cost: one d_12 (0.3 s) + a few thousand words.
"""
import sys, itertools
from fractions import Fraction as Fr
import numpy as np
sys.path.insert(0, '.')
import e13_stationary_density as E

n = 12; N = 3 ** n
d, _ = E.stationary(n, 2.0)
dens = lambda z: d[(z - 2) // 3]
B = {1: (Fr(4), Fr(0)), 2: (Fr(4, 3), Fr(-2, 3)), 3: (Fr(2, 3), Fr(-1, 3))}
W = {1: 0.25, 2: 0.75, 3: 1.5}
need = {1: None, 2: 2, 3: 8}


def v3(q):
    q = Fr(q); num, den = q.numerator, q.denominator; v = 0
    while num % 3 == 0 and num: num //= 3; v += 1
    while den % 3 == 0: den //= 3; v -= 1
    return v


def mod(q, M):
    return (q.numerator * pow(q.denominator, -1, M)) % M


rows = []
for L in range(1, 9):
    for w in itertools.product((1, 2, 3), repeat=L):
        if all(x == 1 for x in w):
            continue
        A, Bc = Fr(1), Fr(0)
        for x in w:                      # compose: apply w[0] first
            a, b = B[x]; A, Bc = a * A, a * Bc + b
        if A == 1:
            continue
        z = Bc / (1 - A)
        if v3(z) < 0 or z.denominator % 3 == 0:
            continue
        zm = mod(z, N)
        if zm % 3 != 2:
            continue
        ok, cur = True, z                # legality: each step's domain class
        for x in w:
            if need[x] is not None and mod(cur, 9) != need[x]:
                ok = False; break
            a, b = B[x]; cur = a * cur + b
        if not ok or cur != z:
            continue
        lw = float(np.prod([W[x] for x in w]))
        # primitive words only
        if any(L % p == 0 and w == w[:p] * (L // p) for p in range(1, L)):
            continue
        rows.append((dens(zm), lw ** (1 / L), ''.join(map(str, w)), str(z), zm))

rows.sort()
print(f"d_12: min {d.min():.4f} at y={3*int(np.argmin(d))+2}, mean 1, max {d.max():.2f}.  {len(rows)} periodic points")
print("lowest:")
for r in rows[:12]: print(f"  d={r[0]:.4f}  weight/step={r[1]:.3f}  word={r[2]:<9} z={r[3]}")
print("highest:")
for r in rows[-6:]: print(f"  d={r[0]:.4f}  weight/step={r[1]:.3f}  word={r[2]:<9} z={r[3]}")
x = np.array([r[1] for r in rows]); y = np.log([r[0] for r in rows])
print("corr(weight/step, log d) =", round(np.corrcoef(x, y)[0, 1], 3))
amin = 3 * int(np.argmin(d)) + 2
best = max(rows, key=lambda r: next((j for j in range(n, 0, -1) if (r[4] - amin) % 3 ** j == 0), 0))
print("periodic point 3-adically closest to argmin:", best[2], best[3],
      "agree mod 3^", next((j for j in range(n, 0, -1) if (best[4] - amin) % 3 ** j == 0), 0))
