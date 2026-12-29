"""e460: do cone-restricted slow modes see the 3n-1 cycles? (duality.md section 12, I86)
Box X_H of Z[1/6] (b = 2^i 3^j <= H, |a| <= H), operator of e459 for 3n+1, Dirichlet outside the box AND outside a cone:
  C+ = {x > 0}  (3n+1 positive dynamics: only the cycle {1, 2});
  C- = {x < 0}  (= the 3n-1 positive dynamics under x -> -x: cycles {-1}, {-5,-7,-10}, {-17,...,-136}).
For the top 6 eigenvectors of each cone operator: mass on integer cycle elements vs. on the other integers of the same size
range (enrichment), and the eigenvalues.  Control: the same statistic on C+ for the elements of a 'fake cycle' of the same
sizes (5, 7, 10 and 17..136 with positive sign), which are not cycles of 3n+1.
Usage: python e460_cone_modes.py H1,H2,...
"""
import sys, numpy as np
from math import gcd
import scipy.sparse as sp, scipy.sparse.linalg as sla
from fractions import Fraction as F
Hs = [int(s) for s in sys.argv[1].split(",")]
C3 = [5, 7, 10]; C11 = [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34]
def cone_op(H, sign):
    dens = sorted({2 ** i * 3 ** j for i in range(40) for j in range(30) if 2 ** i * 3 ** j <= H})
    pts = [F(a, b) for b in dens for a in range(1, H + 1) if gcd(a, b) == 1]
    pts = [p * sign for p in pts]; ix = {p: i for i, p in enumerate(pts)}; r, c = [], []
    for i, p in enumerate(pts):
        for y in (p / 2, (3 * p + 1) / 2):
            j = ix.get(y)
            if j is not None: r.append(i); c.append(j)
    n = len(pts); A = sp.csr_matrix((np.full(len(r), 0.5), (r, c)), shape=(n, n)); return pts, ix, ((A + A.T) / 2).tocsr()
for H in Hs:
    out = {}
    for sign in (+1, -1):
        pts, ix, S = cone_op(H, sign); w, V = sla.eigsh(S, k=6, which='LA'); o = np.argsort(-w); w, V = w[o], V[:, o]
        rho = (V ** 2).sum(1)   # density of the top-6 space
        def mass(nums): return np.mean([rho[ix[F(sign * n)]] for n in nums if F(sign * n) in ix])
        ints = [n for n in range(1, min(H, 140) + 1) if F(sign * n) in ix]
        base = lambda lo, hi: np.mean([rho[ix[F(sign * n)]] for n in ints if lo <= n <= hi and n not in C3 + C11])
        e3 = mass(C3) / base(4, 12); e11 = mass([n for n in C11 if n <= H]) / base(16, min(H, 140))
        e1 = rho[ix[F(sign)]] / base(1, 4)
        out[sign] = (np.round(w, 5), e1, e3, e11)
    print(f"H={H}: C+ eigenvalues {out[1][0]}  C- eigenvalues {out[-1][0]}")
    print(f"    enrichment of top-6 density:   'cycle' {{1}}: C+ {out[1][1]:.2f}  C- {out[-1][1]:.2f}   |  {{5,7,10}}: C+ (fake) {out[1][2]:.2f}  C- (real) {out[-1][2]:.2f}"
          f"   |  17-cycle: C+ (fake) {out[1][3]:.2f}  C- (real) {out[-1][3]:.2f}", flush=True)
