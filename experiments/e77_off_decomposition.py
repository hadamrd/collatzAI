"""Exp 77: Stage 1c structure at theta = 1/2.
Claimed exact identity (derivation in paper/phase_diagram.md, 1c):
    S_n = S_(n-1) + OFF_n,   OFF_n = 3 * sum_{j>=1} 4^-j * Gamma_(n-1)(j),
    Gamma_m(j) = (1/3^m) sum_{c mod 3^m} D_m(c) D_m(T_j c),   T_j c = 4^j c + (4^j - 1)/3  (mod 3^m),
with D_m = density normalized to mean 1 over units, 0 on non-units, S_m = mean over units of D_m^2.
Also: T_(3^v) moves every point by exactly 3^-v (fixes depth-v cylinders), so Gamma(3^v) -> (2/3) S as v grows
(Gamma(0) = (2/3) S).  Prints both sides of the identity and Gamma(j) for small j and j = 3^v.
Usage: python e77_off_decomposition.py NMAX [JMAX]"""
import sys
import numpy as np

NMAX = int(sys.argv[1]); JMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 40
AMAX = 64
P = np.array([2.0 ** -a for a in range(1, AMAX + 1)])
d = None; Sprev = None; Gprev = None
for n in range(1, NMAX + 1):
    M = 3 ** n; new = np.zeros(M)
    for a in range(1, AMAX + 1):
        y = np.arange(M, dtype=np.int64)
        t = (pow(2, a, 3 * M) * y - 1) % (3 * M); ok = t % 3 == 0
        new[ok] += P[a - 1] * (d[(t[ok] // 3) % (M // 3)] if n > 1 else 1.0)
    d = new
    units = np.arange(M) % 3 != 0
    D = np.where(units, d / d[units].mean(), 0.0)
    S = float((D[units] ** 2).mean())
    c = np.arange(M, dtype=np.int64)
    G = {}
    for j in sorted(set(list(range(0, JMAX + 1)) + [3 ** v for v in range(0, 8) if 3 ** v <= 3 * M])):
        Tj = (pow(4, j, M) * c + (pow(4, j, 3 * M) - 1) // 3) % M
        G[j] = float((D * D[Tj]).mean())
    line = f"n={n:2d}  S={S:.6f}"
    if Sprev is not None:
        off = S - Sprev
        pred = 3 * sum(4.0 ** -j * Gprev[j] for j in range(1, JMAX + 1))
        line += f"  OFF={off:.6f}  3*sum 4^-j Gamma_(n-1)(j) (j<={JMAX}) = {pred:.6f}  diff={off - pred:+.2e}"
    print(line, flush=True)
    print("        Gamma(0)/(2/3 S)=%.4f  Gamma(j), j=1..6: %s   Gamma(3^v)/Gamma(0), v=0..: %s" % (
        G[0] / (2 / 3 * S), " ".join(f"{G[j]:.4f}" for j in range(1, 7)),
        " ".join(f"{G[3 ** v] / G[0]:.3f}" for v in range(0, 8) if 3 ** v in G)), flush=True)
    Sprev, Gprev = S, G
