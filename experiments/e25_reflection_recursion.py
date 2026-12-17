"""Exp 25 (ROADMAP §5 steps 1-3): exact recursion for reflection-type correlations.

C_n(psi) = <a_n, a_n o psi> = sum_{k,l>=0} p1^(k+l) c_B(chi_kl),  chi_kl = h^l psi h^-k,  h(x) = 4x+2,
c_B(chi) by t = chi(0) mod 3  (chi(x) = -x + t mod 3):
  t=0: 3 p2^2 <D, D o s2 chi s2^-1>          (R-type)
  t=1: 3 p3^2 <D, D o s3 chi s3^-1>          (R-type)
  t=2: 3 p2 p3 (<D, D o s3 chi s2^-1> + <D, D o s2 chi s3^-1>)   (O-type; 'structural' if = h^j)
with s2(x) = 4x/3, s3(x) = (2x-1)/3, D = a_{n-1}.  Maps are exact rationals, reduced mod 3^(n-1).
Reports: identity check (direct vs recursion), and the split of C_n(psi)/E_n into R-same / O-structural / O-other,
plus the largest structural contributions (which j).  psi in {2y+1, 32y+24}.
"""
import math, sys
from fractions import Fraction as Fr
import numpy as np

ALPHA = math.log2(3)
lam = float(sys.argv[1]) if len(sys.argv) > 1 else 1.8
g = lam ** -2 + (lam ** (ALPHA - 2) + lam ** (ALPHA - 1)) / 3
p1, p2, p3 = lam ** -2 / g, lam ** (ALPHA - 2) / (3 * g), lam ** (ALPHA - 1) / (3 * g)
N = 10; M = 3 ** N; K = 20
x = np.arange(M, dtype=np.int64); i4, i2 = pow(4, -1, M), pow(2, -1, M)
G1, G2, G3 = ((x - 2) * i4) % M, (3 * x * i4) % M, ((3 * x + 1) * i2) % M
rho = np.full(M, 1.0 / M)
for _ in range(3000):
    new = np.zeros(M); np.add.at(new, G1, p1 * rho); np.add.at(new, G2, p2 * rho); np.add.at(new, G3, p3 * rho)
    if np.abs(new - rho).sum() < 1e-15: rho = new; break
    rho = new
f = lambda k: 3 ** k * np.bincount(x % 3 ** k, weights=rho, minlength=3 ** k)
det = lambda k: f(k) - f(k - 1)[np.arange(3 ** k) % 3 ** (k - 1)]

comp = lambda A, B: (A[0] * B[0], A[0] * B[1] + A[1])          # A o B, maps (u,t): x -> u x + t
inv = lambda A: (1 / A[0], -A[1] / A[0])
H = (Fr(4), Fr(2)); S2 = (Fr(4, 3), Fr(0)); S3 = (Fr(2, 3), Fr(-1, 3))
def hp(j):
    A = (Fr(1), Fr(0)); B = H if j >= 0 else inv(H)
    for _ in range(abs(j)): A = comp(B, A)
    return A
md = lambda q, m: (q.numerator * pow(q.denominator, -1, m)) % m


def corr(Dv, A, m):
    u, t = md(A[0], m), md(A[1], m); z = np.arange(m, dtype=np.int64)
    return float(np.mean(Dv * Dv[(u * z + t) % m]))


def structural_j(A, m):
    """return j if A == h^j mod m (h is a single m-cycle), else None"""
    t = md(A[1], m); u = md(A[0], m)
    # find j with h^j(0) = t by walking (m <= 3^9)
    cur, j = 0, 0
    while cur != t:
        cur = (4 * cur + 2) % m; j += 1
        if j > m: return None
    return j if pow(4, j, m) == u else None


n = N; m1 = 3 ** (n - 1)
a, D = det(n), det(n - 1); En, E1 = float(np.mean(a * a)), float(np.mean(D * D))
print(f"lam={lam} p=({p1:.4f},{p2:.4f},{p3:.4f})  n={n}  E_n/E_(n-1)={En/E1:.4f}")
for psi in [(Fr(2), Fr(1)), (Fr(32), Fr(24))]:
    direct = corr(a, psi, 3 ** n)
    tot = 0.0; parts = {'R-same': 0.0, 'O-struct': 0.0, 'O-other': 0.0}; struct = []
    for k in range(K + 1):
        for l in range(K + 1):
            chi = comp(hp(l), comp(psi, hp(-k)))
            t = md(chi[1], 3); w = p1 ** (k + l)
            if t == 0:
                v = 3 * p2 ** 2 * corr(D, comp(S2, comp(chi, inv(S2))), m1); parts['R-same'] += w * v
            elif t == 1:
                v = 3 * p3 ** 2 * corr(D, comp(S3, comp(chi, inv(S3))), m1); parts['R-same'] += w * v
            else:
                v = 0.0
                for A in (comp(S3, comp(chi, inv(S2))), comp(S2, comp(chi, inv(S3)))):
                    c = 3 * p2 * p3 * corr(D, A, m1); v += c
                    j = structural_j(A, m1)
                    if j is not None:
                        jj = j if j <= m1 // 2 else j - m1
                        parts['O-struct'] += w * c; struct.append((abs(w * c) / En, k, l, jj))
                    else:
                        parts['O-other'] += w * c
            tot += w * v
    struct.sort(reverse=True)
    print(f" psi = {psi[0]}y+{psi[1]}: direct C/E_n = {direct/En:+.6f}   recursion = {tot/En:+.6f}   "
          f"split /E_n: R-same {parts['R-same']/En:+.5f}  O-structural {parts['O-struct']/En:+.5f}  O-other {parts['O-other']/En:+.5f}")
    print("   largest structural terms (|share|, k, l, j):", [(round(s, 5), k, l, j) for s, k, l, j in struct[:4]])
