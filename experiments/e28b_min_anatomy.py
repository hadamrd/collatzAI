"""Exp 28b: anatomy of the thinnest 3-adic root (lam = 2). Which levels lose density, and is the minimiser arithmetic?"""
import sys, math
import numpy as np
sys.stdout.reconfigure(encoding='utf-8'); sys.path.insert(0, '.')
from e28_min_tree import step
from fractions import Fraction

lam = 2.0; Zs = [np.ones(1)]
for n in range(1, 13): Zs.append(step(Zs[-1], n, lam))
Z = Zs[12]; N = 3 ** 13
order = np.argsort(Z)[:12]
def ratrec(a, M):
    r0, r1, s0, s1 = M, a, 0, 1
    while r1 * r1 * 2 > M:
        q = r0 // r1; r0, r1, s0, s1 = r1, r0 - q * r1, s1, s0 - q * s1
    return Fraction(r1, s1) if s1 else None
print("lowest 12 roots at n=12 (mod 3^13):  y, Z, class mod 9, base-3 digits (low first), small rational candidate")
for i in order:
    y = int(3 * i + 2)
    dg = "".join(str((y // 3 ** j) % 3) for j in range(13))
    print(f"  y={y:>8} Z={Z[i]:.4f} y%9={y % 9} digits={dg}  ratrec={ratrec(y, N)}")
ystar = int(3 * order[0] + 2)
print("\nlevel-by-level density of the minimiser y*: d_n(y* mod 3^(n+1)) and ratio to previous level")
prev = 1.0
for n in range(1, 13):
    v = Zs[n][((ystar % 3 ** (n + 1)) - 2) // 3]
    print(f"  n={n:>2} d={v:.4f} ratio={v / prev:.3f}  digit_{n}={(ystar // 3 ** n) % 3}")
    prev = v
# relations among the lowest: is the set closed under x4 / the tau maps?
low = set(int(3 * i + 2) for i in np.argsort(Z)[:200])
cnt4 = sum(((4 * y) % N) in low for y in low)
print(f"\namong the 200 lowest: {cnt4} have 4y also among the 200 lowest; class mod 9 counts:",
      {c: sum(y % 9 == c for y in low) for c in (2, 5, 8)})
# distribution: fraction of roots with d below thresholds
for t in (0.1, 0.15, 0.2, 0.3, 0.5):
    print(f"  Haar fraction with d_12 < {t}: {np.mean(Z < t):.5f}")
