"""Exp 26 (ROADMAP §5 step 4, hypothesis test): is the correlation of the level-n detail under a reflection-type map
phi(y) = u y + t (u = 2 mod 3) controlled by the local energy of the detail near phi's fixed point z = t/(1-u)?
For 400 random R-type maps: rho = <D, D o phi>/||D||^2 and the local energy density
L_j(z) = (energy of D on ball(z, 3^-j)) / (E * 3^-j) for j = 3, 5, 7.  Reports Spearman correlations of |rho| with L_j,
and compares the mean |rho| for maps whose fixed point sits in the top 1% local-energy region vs the rest.
"""
import math, sys
import numpy as np

ALPHA = math.log2(3)
lam = float(sys.argv[1]) if len(sys.argv) > 1 else 1.8
g = lam ** -2 + (lam ** (ALPHA - 2) + lam ** (ALPHA - 1)) / 3
p1, p2, p3 = lam ** -2 / g, lam ** (ALPHA - 2) / (3 * g), lam ** (ALPHA - 1) / (3 * g)
n = 10; M = 3 ** n
x = np.arange(M, dtype=np.int64); i4, i2 = pow(4, -1, M), pow(2, -1, M)
G1, G2, G3 = ((x - 2) * i4) % M, (3 * x * i4) % M, ((3 * x + 1) * i2) % M
rho = np.full(M, 1.0 / M)
for _ in range(3000):
    new = np.zeros(M); np.add.at(new, G1, p1 * rho); np.add.at(new, G2, p2 * rho); np.add.at(new, G3, p3 * rho)
    if np.abs(new - rho).sum() < 1e-15: rho = new; break
    rho = new
f = lambda k: 3 ** k * np.bincount(x % 3 ** k, weights=rho, minlength=3 ** k)
D = f(n) - f(n - 1)[x % 3 ** (n - 1)]; E = float(np.mean(D * D))
cum = {j: np.bincount(x % 3 ** j, weights=D * D, minlength=3 ** j) / M for j in (3, 5, 7)}   # energy per ball


def rank(v):
    r = np.empty(len(v)); r[np.argsort(v)] = np.arange(len(v)); return r


rng = np.random.default_rng(7)
rows = []
for _ in range(400):
    u = int(rng.choice([2, 5, 8, 11, 14, 17, 20, 23, 26]) * pow(4, int(rng.integers(0, 50)), M)) % M
    if u % 3 != 2: continue
    t = int(rng.integers(0, M))
    z = (t * pow((1 - u) % M, -1, M)) % M
    r_ = float(np.mean(D * D[(u * x + t) % M])) / E
    L = [cum[j][z % 3 ** j] / (E * 3.0 ** -j) for j in (3, 5, 7)]
    rows.append((abs(r_), *L))
A = np.array(rows)
print(f"lam={lam} n={n}: {len(A)} random R-type maps; mean |rho| = {A[:, 0].mean():.5f}, max {A[:, 0].max():.4f}")
for i, j in enumerate((3, 5, 7)):
    sp = np.corrcoef(rank(A[:, 0]), rank(A[:, i + 1]))[0, 1]
    hi = A[:, i + 1] >= np.quantile(A[:, i + 1], 0.9)
    print(f"  j={j}: Spearman(|rho|, local energy) = {sp:+.3f};  mean |rho| for top-10% local energy {A[hi,0].mean():.5f}"
          f" vs rest {A[~hi,0].mean():.5f}")
# the specific maps
for (u, t) in ((2, 1), (32, 24)):
    z = (t * pow((1 - u) % M, -1, M)) % M
    print(f"  map {u}y+{t}: rho={np.mean(D*D[(u*x+t)%M])/E:+.5f}, local energy density at fixed point (j=5): {cum[5][z%3**5]/(E*3.0**-5):.2f}")
