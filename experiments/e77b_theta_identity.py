"""Exp 77b: break-test of the Exp 77 derivation away from theta = 1/2.
Derived (same algebra, ladder p(x) = theta^2 p(4x) + r(x)):  S_n = A2 * [S_(n-1) + 3 * sum_{d>=1} theta^(2d) Gamma_(n-1)(d)],
A2 = 3(1-theta)/(1+theta).  P(a) = (1-theta) theta^(a-1).  Usage: python e77b_theta_identity.py THETA NMAX"""
import sys
import numpy as np
th = float(sys.argv[1]); NMAX = int(sys.argv[2]); AMAX = 200; DMAX = 200
P = np.array([(1 - th) * th ** (a - 1) for a in range(1, AMAX + 1)]); A2 = 3 * (1 - th) / (1 + th)
d = None; Sp = None; Gp = None
for n in range(1, NMAX + 1):
    M = 3 ** n; new = np.zeros(M); y = np.arange(M, dtype=np.int64)
    for a in range(1, AMAX + 1):
        t = (pow(2, a, 3 * M) * y - 1) % (3 * M); ok = t % 3 == 0
        new[ok] += P[a - 1] * (d[(t[ok] // 3) % (M // 3)] if n > 1 else 1.0)
    d = new; u = y % 3 != 0
    D = np.where(u, d / d[u].mean(), 0.0); S = float((D[u] ** 2).mean())
    G = [float((D * D[(pow(4, j, M) * y + (pow(4, j, 3 * M) - 1) // 3) % M]).mean()) for j in range(DMAX + 1)]
    if Sp is not None:
        pred = A2 * (Sp + 3 * sum(th ** (2 * j) * Gp[j] for j in range(1, DMAX + 1)))
        print(f"theta={th} n={n} S={S:.10f} pred={pred:.10f} diff={S - pred:+.1e}", flush=True)
    Sp, Gp = S, G
