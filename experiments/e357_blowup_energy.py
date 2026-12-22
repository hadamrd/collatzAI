"""e357: kill test for I37. Does the blow-up measure nu = law(A, B) at g = -1 have enough dimension for a
Kaufman-type projection bound, and does that change at theta = 1/2?

nu: A = (-1)^a (1 + 3A'), B = (-1)^a (a (1 + 3A') + 3B') (e355; A = Y_{-1}, B = derivative in g at -1).
Isotropic 2-D collision mass Q2_n = 9^n sum nu(A mod 3^n, B mod 3^n)^2.  3-adic Kaufman energy
I_1 ~ sum_n Q2_n / 3^n: finite (L2-dimension of nu > 1) iff r_n = Q2_n / 3^n decays geometrically.
Also the 1-D masses Q_n(A) (barrier: grows like (5/3)^n near theta = 1/2) and Q_n(B).
Kill criterion: if r_n's growth rate does not cross 1 at theta = 1/2, the reformulation carries no threshold.
Control: exact recomputation at n = 3 by brute-force enumeration of words (letters <= 12).
Usage: python e357_blowup_energy.py NMAX theta1 theta2 ...
"""
import sys
from itertools import product
import numpy as np

NMAX = int(sys.argv[1]); thetas = [float(t) for t in sys.argv[2:]]; L = 40


def law(n, th):
    pw = np.array([(1 - th) * th ** (a - 1) for a in range(1, L + 1)]); pw /= pw.sum()
    M = 3 ** n; lw = np.zeros(M * M); lw[0] = 1.0; idx = np.arange(M * M); Ap = idx % M; Bp = idx // M
    for _ in range(n):
        new = np.zeros_like(lw)
        for a in range(1, L + 1):
            sg = -1 if a % 2 else 1
            A = (sg * (1 + 3 * Ap)) % M; B = (sg * (a * (1 + 3 * Ap) + 3 * Bp)) % M
            new += np.bincount(A + M * B, weights=pw[a - 1] * lw, minlength=M * M)
        lw = new
    return lw.reshape(M, M)   # [B, A]


def brute(n, th, LL=12):
    pw = [(1 - th) * th ** (a - 1) for a in range(1, LL + 1)]; Z = sum(pw); pw = [p / Z for p in pw]
    M = 3 ** n; d = {}
    for w in product(range(1, LL + 1), repeat=n):
        A, B = 0, 0
        for a in reversed(w):
            sg = -1 if a % 2 else 1
            A, B = (sg * (1 + 3 * A)) % M, (sg * (a * (1 + 3 * A) + 3 * B)) % M
        p = 1.0
        for a in w: p *= pw[a - 1]
        d[(A, B)] = d.get((A, B), 0) + p
    return 9 ** n * sum(v * v for v in d.values())


for th in thetas:
    print(f"theta={th}:")
    prev = None
    for n in range(1, NMAX + 1):
        nu = law(n, th); M = 3 ** n
        Q2 = M * M * float((nu ** 2).sum()); QA = M * float((nu.sum(0) ** 2).sum()); QB = M * float((nu.sum(1) ** 2).sum())
        r = Q2 / M
        print(f"  n={n}: Q2={Q2:.4f}  r_n=Q2/3^n={r:.5f}" + (f" (ratio {r / prev:.4f})" if prev else "") +
              f"   Q_n(A)={QA:.4f}  Q_n(B)={QB:.4f}", flush=True)
        prev = r
    if NMAX >= 3:
        L0 = L; L = 12; q3 = 9 ** 3 * float((law(3, th) ** 2).sum()); L = L0
        qb = brute(3, th); print(f"  control n=3, letters<=12: recursion {q3:.10f} vs brute {qb:.10f} (diff {abs(q3 - qb):.1e})")
