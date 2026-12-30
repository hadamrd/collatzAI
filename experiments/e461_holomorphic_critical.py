"""e461: the Letherman-Schleicher-Wood interpolation and its critical points (ideas I87, paper/holomorphic.md).
f_d(z) = (z/2) cos^2(pi z/2) + ((3z+d)/2) sin^2(pi z/2) equals T_d on the integers (x/2 even, (3x+d)/2 odd).
(i) PROVED, one line: f_d'(n) = 1/2 (n even), 3/2 (n odd), so an integer cycle of shape (L,k) has multiplier 3^k/2^L:
    positive 3n+1 cycles (D > 0) are attracting, positive 3n-1 cycles (D < 0) are repelling.
(ii) real critical points: f_d'(x) = cos^2/2 + 3 sin^2/2 + (pi/4) sin(pi x) (2x + d); locate them in [m - 1/2, m + 1/2],
     and their distance to m (prediction ~ c/m).
(iii) shadowing test: iterate f_d from each real critical point near m; does it converge to the same integer cycle as m?
     Fatou/Singer: each attracting cycle must attract a critical point; if the critical points near each integer simply
     follow that integer, the constraint is vacuous.
Usage: python e461_holomorphic_critical.py d MMAX
"""
import sys, math
import numpy as np
from scipy.optimize import brentq
d, MMAX = int(sys.argv[1]), int(sys.argv[2])
def f(x): c, s = math.cos(math.pi * x / 2) ** 2, math.sin(math.pi * x / 2) ** 2; return x / 2 * c + (3 * x + d) / 2 * s
def fp(x): c, s = math.cos(math.pi * x / 2) ** 2, math.sin(math.pi * x / 2) ** 2; return c / 2 + 1.5 * s + math.pi / 4 * math.sin(math.pi * x) * (2 * x + d)
def T(n): return n // 2 if n % 2 == 0 else (3 * n + d) // 2
def int_cycle(n, maxit=10000):
    seen = {}
    for t in range(maxit):
        if n in seen: return min(k for k in seen if seen[k] >= seen[n])
        seen[n] = t; n = T(n)
        if abs(n) > 10 ** 12: return None
    return None
def real_fate(x, maxit=3000):
    for t in range(maxit):
        x = f(x)
        if not math.isfinite(x) or abs(x) > 1e9: return "escape"
        r = round(x)
        if abs(x - r) < 1e-9: return int_cycle(r)
    return "undecided"
# (i) multipliers of the known cycles
print(f"d={d}: f'(n) check at n=1..6:", [round(fp(n), 6) for n in range(1, 7)])
# (ii)-(iii)
rows = []; vac = 0; tot = 0; other = {}
for m in range(1, MMAX + 1):
    xs = np.linspace(m - 0.5, m + 0.5, 4001); ys = [fp(x) for x in xs]
    crit = [brentq(fp, xs[i], xs[i + 1]) for i in range(len(xs) - 1) if ys[i] * ys[i + 1] < 0]
    cm = int_cycle(m)
    for c in crit:
        tot += 1; fate = real_fate(c)
        if fate == cm: vac += 1
        else: other[(m, round(c, 4))] = (fate, cm)
    if m in (5, 10, 50, 100, 200, 400) and crit:
        dist = min(abs(c - m) for c in crit); rows.append((m, len(crit), dist, dist * m))
print("  m, #crit in [m-1/2,m+1/2], min distance to m, distance*m:", [(m, k, f"{ds:.4f}", f"{dm:.3f}") for m, k, ds, dm in rows])
print(f"  shadowing: {vac}/{tot} real critical points converge to the same integer cycle as their integer m")
print("  exceptions (m, c) -> (fate, cycle of m):", list(other.items())[:12])
