"""e454: is the suffix-tie L2 singularity 3-adic only? (duality.md section 8, I82)
Fixed shape (L, k), uniform words.  Collision excess of c_v mod M against random throws on the admissible residues:
  M = 3^k (admissible set: c != 0 mod 3, size 2*3^(k-1));  M = p prime near 3^k, p not dividing 6D (all residues).
Excess = (sum_x N(x)^2 - W) / (W^2 / |adm|)  = observed off-diagonal pairs / expected under random throws.
Reviewer (duality section 6, CORR 1) measured 1.14 -> 6.76 for mod 3^k near mu = log2 3.  Prediction if the singularity
is 3-adic geometry: mod p the excess stays ~1.
Wrong variant: mod 2^? impossible (c odd steps scale by 3...), use M = 3^(k-2) * 9 = 3^k  vs M = 3^k * 2 (contains the 3-adic part)
must show the excess (it projects to mod 3^k).
Usage: python e454_tie_singularity_by_prime.py
"""
import math, numpy as np
from sympy import nextprime
def counts(L, k, M):
    r = np.arange(M, dtype=np.int64); N = np.zeros((k + 1, M)); N[1, 1 % M] = 1.0
    for j in range(1, L):
        perm = (3 * r + pow(2, j, M)) % M
        for i in range(min(j, k - 1), 0, -1): np.add.at(N[i + 1], perm, N[i])
    return N[k]
print("  k  L   mu     W        excess mod 3^k   excess mod p~3^k (p)        excess mod 2*3^k (wrong variant)")
for k, L in [(9, 14), (11, 17), (12, 19), (13, 20)]:
    W = math.comb(L - 1, k - 1); D = 2 ** L - 3 ** k
    M3 = 3 ** k; N3 = counts(L, k, M3); adm = 2 * 3 ** (k - 1); e3 = ((N3 ** 2).sum() - W) / (W ** 2 / adm)
    p = nextprime(M3)
    while D % p == 0: p = nextprime(p)
    Np = counts(L, k, p); ep = ((Np ** 2).sum() - W) / (W ** 2 / p)
    M6 = 2 * M3; N6 = counts(L, k, M6); adm6 = 2 * adm; e6 = ((N6 ** 2).sum() - W) / (W ** 2 / adm6)
    print(f" {k:2d} {L:2d}  {L / k:.3f}  {W:8d}     {e3:8.3f}          {ep:8.3f}   ({p})          {e6:8.3f}", flush=True)
