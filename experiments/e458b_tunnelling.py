"""e458b: the near-degenerate top pair of S mod q as tunnelling between two wells (duality.md section 11).
For primes q: splitting delta = lam1 - lam2 of the top nontrivial pair, and the 'mirror' -lam (spectrum near-symmetric).
Localised basis: inside the 2-dim top eigenspace, diagonalise the restriction of the indicator of the set W0 = {residues that
are reductions of a/(2^i 3^j) with |a| <= 12, 2^i 3^j <= 96, a/b > -1/2} (near 0) ; report how the two rotated vectors
split their mass between W0 and W1 = the same with a/b <= -1/2 (near -1), and which rationals carry each.
Also the parity function chi(x) = (-1)^{v2(denominator)} on Z[1/6]: correlation <|v_top|, chi * |v_bottom|>.
Usage: python e458b_tunnelling.py q1,q2,...
"""
import sys, math, numpy as np
from math import gcd
qs = [int(s) for s in sys.argv[1].split(",")]
def S_of(q):
    h = pow(2, -1, q); x = np.arange(q); A = np.zeros((q, q)); A[x, x * h % q] += 0.5; A[x, (3 * x + 1) * h % q] += 0.5
    return (A + A.T) / 2
den = sorted({2 ** i * 3 ** j for i in range(8) for j in range(5) if 2 ** i * 3 ** j <= 96})
rats = sorted({(a // gcd(a, b), b // gcd(a, b)) for b in den for a in range(-12, 13)})
for q in qs:
    w, V = np.linalg.eigh(S_of(q)); l1, l2 = w[-2], w[-3]; bot = w[0]
    idx = {r: r[0] * pow(r[1], -1, q) % q for r in rats}
    if len(set(idx.values())) < len(idx): print(f"q={q}: rationals collide mod q, skip"); continue
    U = V[:, [-2, -3]]
    W0 = [idx[r] for r in rats if r[0] / r[1] > -0.5]; W1 = [idx[r] for r in rats if r[0] / r[1] <= -0.5]
    M0 = U[W0].T @ U[W0]; ev, R = np.linalg.eigh(M0); Y = U @ R
    m = [(float((Y[W0, k] ** 2).sum()), float((Y[W1, k] ** 2).sum())) for k in range(2)]
    print(f"q={q}: top pair {l1:.9f}, {l2:.9f}, splitting {l1 - l2:.2e}; bottom eigenvalue {bot:.6f} (mirror of top: {-l1:.6f})")
    for k in range(2):
        tops = sorted(rats, key=lambda r: -Y[idx[r], k] ** 2)[:8]
        print(f"   localised vector {k}: mass near 0 (W0) {m[k][0]:.3f}, near -1 (W1) {m[k][1]:.3f}; top: {', '.join(f'{a}/{b}' for a, b in tops)}")
