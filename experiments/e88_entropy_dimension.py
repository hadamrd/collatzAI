"""Exp 88: entropy dimension of the 3-adic self-similar measure mu_theta (the 'adelic view', paper/adelic_view.md).
mu_theta is the stationary law of the IFS phi_a(y) = 2^-a (3y+1) on Z_3 (contraction exactly 1/3, weights Geom(theta)).
Offsets of distinct words are distinct rationals p/2^s, so the product formula gives exponential 3-adic separation
for free.  A non-archimedean Hochman-type formula would then predict
      dim mu_theta = min(1, H(theta)/log 3).
Test: entropy increments  dH_n = H(mu mod 3^(n+1)) - H(mu mod 3^n)  should tend to  min(1, H/log3) * log 3.
(The unit constraint costs a constant, not a rate.)  Prediction is falsified if thin-theta increments go to log 3
or settle away from H.
Usage: python e88_entropy_dimension.py NMAX theta1 [theta2 ...]"""
import sys
import math
import numpy as np

NMAX = int(sys.argv[1]); thetas = [float(t) for t in sys.argv[2:]]
L3 = math.log(3)
for th in thetas:
    A = int(math.ceil(14 / -math.log10(th)))
    P = [(1 - th) * th ** (a - 1) for a in range(1, A + 1)]
    H = -sum(q * math.log(q) for q in P if q > 0)
    d = None; Hs = []
    for n in range(1, NMAX + 1):
        M = 3 ** n; new = np.zeros(M); y = np.arange(M, dtype=np.int64)
        for a in range(1, A + 1):
            t = (pow(2, a, 3 * M) * y - 1) % (3 * M); ok = t % 3 == 0
            new[ok] += P[a - 1] * (d[(t[ok] // 3) % (M // 3)] if n > 1 else 1.0)
        d = new
        q = d[d > 0] / d.sum()
        Hs.append(float(-(q * np.log(q)).sum()))
    inc = [Hs[i + 1] - Hs[i] for i in range(len(Hs) - 1)]
    pred = min(H, L3)
    print(f"theta={th:.3f}  H={H:.4f}  predicted increment min(H,log3)={pred:.4f}  (dim {pred / L3:.4f})", flush=True)
    print("   dH_n: " + "  ".join(f"{x:.4f}" for x in inc), flush=True)
    print(f"   last increment / log3 = {inc[-1] / L3:.4f}", flush=True)
