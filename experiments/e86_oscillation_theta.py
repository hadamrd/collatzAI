"""Exp 86: Tao's fine-scale oscillation (Prop 1.14, eq. 1.26) across the theta family.
Osc_{m,n} = sum_{Y mod 3^n} | c_n(Y) - 3^{m-n} c_m(Y mod 3^m) |,   c_n = law of Syrac_theta(Z/3^n).
Fact used (paper, short): if Osc_{m,n} <= C m^-A for all n >= m (Tao's Prop 1.14 at theta = 1/2), the level
densities are Cauchy in L^1, so mu is absolutely continuous.  For theta < theta_1 = 0.3909 mu is singular (our
Lean Renyi bound + Kakutani), so the theta-analogue of Prop 1.14 MUST fail there: Osc_{m,n} should NOT decay in m.
Prediction: THIN -> Osc_{m,NMAX} stays large / grows with NMAX - m; THICK -> decays in m.
Usage: python e86_oscillation_theta.py NMAX theta1 [theta2 ...]"""
import sys
import math
import numpy as np

NMAX = int(sys.argv[1]); thetas = [float(t) for t in sys.argv[2:]]
for th in thetas:
    A = int(math.ceil(14 / -math.log10(th)))
    P = [(1 - th) * th ** (a - 1) for a in range(1, A + 1)]
    d = None; laws = {}
    for n in range(1, NMAX + 1):
        M = 3 ** n; new = np.zeros(M); y = np.arange(M, dtype=np.int64)
        for a in range(1, A + 1):
            t = (pow(2, a, 3 * M) * y - 1) % (3 * M); ok = t % 3 == 0
            new[ok] += P[a - 1] * (d[(t[ok] // 3) % (M // 3)] if n > 1 else 1.0)
        d = new; laws[n] = d / d.sum()
    H = -sum(q * math.log(q) for q in P if q > 0)
    phase = "THIN" if H < math.log(3) else "THICK"
    print(f"theta={th:.3f} ({phase}, H={H:.3f} vs log3={math.log(3):.3f})", flush=True)
    for n in (NMAX - 2, NMAX):
        c = laws[n]; Y = np.arange(3 ** n)
        cells = []
        for m in range(1, n):
            cm = laws[m]; assert abs(np.bincount(Y % 3 ** m, weights=c, minlength=3 ** m) - cm).max() < 1e-12
            osc = float(np.abs(c - 3.0 ** (m - n) * cm[Y % 3 ** m]).sum())
            cells.append(f"m={m}:{osc:.3f}")
        print(f"   n={n}: " + "  ".join(cells), flush=True)
