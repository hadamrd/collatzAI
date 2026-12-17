"""Exp 67: which ingredient makes the Collatz tree thick?  Family child = (m^a y - 1)/3, weights p_a = 2^-a, with
m = 2 (mod 3) so every member has the Collatz sign pattern (m^a = (-1)^a mod 3).  Scrambling strength = how far m is
from +-1 in Z_3:  v_3(m^2 - 1)  (m = -1: infinite = sign only; 26: 3; 8: 2; 2, 5, 11: 1 = full).
Exact density on units mod 3^n (Tao-type law, no liveness pruning), normalized to mean 1 over units.
m = 2 is Tao's Syracuse law (cross-check with Exp 41).  Usage: python e67_multiplier_family.py NMAX m1 m2 ..."""
import sys
import numpy as np

NMAX = int(sys.argv[1]); MS = [int(v) for v in sys.argv[2:]] or [-1, 26, 8, 2, 5, 11]
AMAX = 48


def v3(z):
    z = abs(z); k = 0
    while z and z % 3 == 0:
        z //= 3; k += 1
    return k if z else float("inf")


for m in MS:
    print(f"m={m:3d}  v3(m^2-1)={v3(m * m - 1)}   n: min/mean over units (step ratio)", flush=True)
    d = None; prev = None; row = []
    for n in range(1, NMAX + 1):
        N = 3 ** n; y = np.arange(N, dtype=np.int64)
        new = np.zeros(N)
        for a in range(1, AMAX + 1):
            ma = pow(m, a, 3 * N)                          # m^a mod 3^(n+1) suffices
            t = (ma * y) % (3 * N)
            ok = (t % 3 == 1) & (y % 3 != 0)
            ch = ((t[ok] - 1) // 3) % (N // 3) if n > 1 else np.zeros(int(ok.sum()), dtype=np.int64)
            new[ok] += 3 * 2.0 ** -a * (d[ch] if n > 1 else 1.0)
        units = y % 3 != 0
        new[units] /= new[units].mean()
        d = new
        mn = d[units].min()
        row.append(f"{n}:{mn:.3g}" + (f"({mn / prev:.2f})" if prev else ""))
        prev = mn
    print("   " + "  ".join(row), flush=True)
