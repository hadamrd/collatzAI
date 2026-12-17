"""Exp 78: least atom at theta = 1/2 (tests El Jaouhari's l = lim min > 0).
D_n = density of Tao's Syrac(Z/3^n) on units, normalized to mean 1.
Prints min D_n, argmin x_n, whether x_n == x_(n-1) mod 3^(n-1) (3-adic convergence of the argmin),
and D_n at the 3-adic fixed points x_a = 1/(2^a - 3) of the branch maps y -> (2^a y - 1)/3
(a=1: -1, a=2: 1, a=3: 1/5, a=4: 1/13, a=5: 1/29, a=6: 1/61).
Also: number of units with D_n < 0.05 and the 10 smallest values.
Usage: python e78_min_density.py NMAX"""
import sys
import numpy as np

NMAX = int(sys.argv[1]); AMAX = 64
fixed = {a: (2 ** a - 3) for a in range(1, 7)}
d = None; prev_arg = None
for n in range(1, NMAX + 1):
    M = 3 ** n; new = np.zeros(M)
    y = np.arange(M, dtype=np.int64)
    for a in range(1, AMAX + 1):
        t = (pow(2, a, 3 * M) * y - 1) % (3 * M)
        ok = t % 3 == 0
        new[ok] += 2.0 ** -a * (d[(t[ok] // 3) % (M // 3)] if n > 1 else 1.0)
        del t, ok
    d = new
    units = (y % 3) != 0
    D = np.where(units, d / d[units].mean(), np.inf)
    i = int(np.argmin(D)); mn = float(D[i])
    conv = "" if prev_arg is None else ("argmin stable" if i % (M // 3) == prev_arg else "argmin moved")
    fx = " ".join(f"a{a}:{D[pow(den, -1, M) if den > 0 else (M - pow(-den, -1, M)) % M]:.4f}" for a, den in fixed.items())
    small = np.sort(D[units])[:10]
    print(f"n={n:2d} min={mn:.6f} argmin={i} ({conv}) #D<0.05={int((D < 0.05).sum())}  fixed-pts {fx}", flush=True)
    print("      10 smallest:", " ".join(f"{v:.4f}" for v in small), flush=True)
    prev_arg = i
    del D, units, y
