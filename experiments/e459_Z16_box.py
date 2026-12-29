"""e459: the Collatz operator on a height box of Z[1/6], Dirichlet boundary (duality.md section 11, I85).
X_H = {a/b in lowest terms : b = 2^i 3^j <= H, |a| <= H}.  A f(x) = (f(x/2) + f((3x+1)/2))/2 with f = 0 off X_H,
S_H = (A + A^T)/2 (A^T f(y) = (f(2y) + f((2y-1)/3))/2).  Claims tested:
 (1) 1 - lambda_top(S_H) ~ c / log2 H (amenable Schreier graph, ball of radius ~ log H): fit c;
     prediction from the mod-q data (gap * log2 q ~ 1, box height ~ sqrt q): c ~ 1/2;
 (2) the top eigenvector(s) of S_H vs the mod-q slow eigenspace on the small rationals of Z[1/6] (principal cosines);
 (3) two wells: the top eigenvalue's multiplicity / splitting in the box, localisation near 0 and near -1;
 (4) sign bias rho(-r)/rho(r) in the box.
Usage: python e459_Z16_box.py H1,H2,... [qcompare]
"""
import sys, math, numpy as np
from math import gcd
import scipy.sparse as sp, scipy.sparse.linalg as sla
from fractions import Fraction as F
Hs = [int(s) for s in sys.argv[1].split(",")]; qc = int(sys.argv[2]) if len(sys.argv) > 2 else 0
def box(H):
    dens = sorted({2 ** i * 3 ** j for i in range(40) for j in range(30) if 2 ** i * 3 ** j <= H})
    pts = [F(a, b) for b in dens for a in range(-H, H + 1) if gcd(a, b) == 1]
    return pts, {p: i for i, p in enumerate(pts)}
def S_box(H):
    pts, ix = box(H); n = len(pts); r, c = [], []
    for i, p in enumerate(pts):
        for y in (p / 2, (3 * p + 1) / 2):
            j = ix.get(y)
            if j is not None: r.append(i); c.append(j)
    A = sp.csr_matrix((np.full(len(r), 0.5), (r, c)), shape=(n, n)); return pts, ix, ((A + A.T) / 2).tocsr()
res = {}
for H in Hs:
    pts, ix, S = S_box(H)
    w, V = sla.eigsh(S, k=4, which='LA'); o = np.argsort(-w); w, V = w[o], V[:, o]
    res[H] = (pts, ix, w, V)
    v = V[:, 0]; rho = V[:, 0] ** 2 + V[:, 1] ** 2
    pr = [(rho[ix[F(-a, b)]], rho[ix[F(a, b)]]) for a in range(1, 9) for b in (1, 2, 3, 4, 6, 8, 9) if gcd(a, b) == 1 and F(-a, b) in ix]
    bias = np.exp(np.mean([math.log(x / y) for x, y in pr if x > 0 and y > 0]))
    top = sorted(range(len(pts)), key=lambda i: -v[i] ** 2)[:8]
    print(f"H={H:5d}: |X_H|={len(pts):6d}; top eigenvalues {np.round(w, 6)}; (1-lam1)*log2 H = {(1 - w[0]) * math.log2(H):.3f}; split {w[0] - w[1]:.2e}; "
          f"sign bias (2-dim density) {bias:.3f}; top of v1: {', '.join(str(pts[i]) for i in top)}", flush=True)
if qc:
    q = qc; h = pow(2, -1, q); x = np.arange(q); A = np.zeros((q, q)); A[x, x * h % q] += 0.5; A[x, (3 * x + 1) * h % q] += 0.5
    wq, Vq = np.linalg.eigh((A + A.T) / 2); Uq = Vq[:, [-2, -3]]
    small = [F(a, b) for b in (1, 2, 3, 4, 6, 8, 9) for a in range(-9, 10) if gcd(a, b) == 1]
    iq = [int(s.numerator * pow(s.denominator, -1, q) % q) for s in small]
    Q1, _ = np.linalg.qr(Uq[iq])
    for H in Hs:
        pts, ix, w, V = res[H]; Q2, _ = np.linalg.qr(V[[ix[s] for s in small]][:, :2])
        print(f"   principal cosines (box H={H}, top-2 space) vs (mod q={q}, top-2 space) on {len(small)} small Z[1/6] rationals: {np.round(np.linalg.svd(Q1.T @ Q2, compute_uv=False), 3)}")
