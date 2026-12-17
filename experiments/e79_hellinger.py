"""Exp 79: absolute continuity vs singularity of mu = Syrac(Z_3) in the theta family (Kakutani/Hellinger test).
D_n = density of Tao-type law (P(a) = (1-theta) theta^(a-1)) on units mod 3^n, mean 1 over units.
H_n(q) = mean_units D_n^q for q in (0.25, 0.5, 0.75) is NONINCREASING in n (Jensen on refinement), and
lim H_n(1/2) = 0  iff  mu is singular w.r.t. Haar on units (Kakutani / Hellinger affinity).
Pure type: mu is either purely a.c. or purely singular (stationary law of a contracting IFS is unique and
the 3-adic similarities psi_a preserve the Lebesgue decomposition).
Calibration: theta = 0.35 has H < log 3 => dim < 1 => singular (PROVED edge); theta = 0.6 looks L^2 (Exp 77b).
Also prints the Haar-median of D_n on units and the unit fraction with D_n < 0.1.
Usage: python e79_hellinger.py NMAX theta1 [theta2 ...]"""
import sys
import numpy as np

NMAX = int(sys.argv[1]); thetas = [float(t) for t in sys.argv[2:]]
QS = (0.25, 0.5, 0.75)
for th in thetas:
    AMAX = int(np.ceil(45 / -np.log10(th)))  # theta^AMAX < 1e-45
    d = None
    for n in range(1, NMAX + 1):
        M = 3 ** n; new = np.zeros(M); y = np.arange(M, dtype=np.int64)
        for a in range(1, AMAX + 1):
            t = (pow(2, a, 3 * M) * y - 1) % (3 * M); ok = t % 3 == 0
            new[ok] += (1 - th) * th ** (a - 1) * (d[(t[ok] // 3) % (M // 3)] if n > 1 else 1.0)
            del t, ok
        d = new
        Du = d[(y % 3) != 0]; Du = Du / Du.mean()
        Hs = " ".join(f"H({q})={float(np.mean(Du ** q)):.6f}" for q in QS)
        print(f"theta={th:.3f} n={n:2d} {Hs}  median={float(np.median(Du)):.4f}  frac(D<0.1)={float(np.mean(Du < 0.1)):.4f}",
              flush=True)
        del Du, y
