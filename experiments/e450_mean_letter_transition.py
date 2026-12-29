"""e450: the mean-letter phase transition (duality.md section 2, I78).
For shapes (L, k) with mean letter mu = L/k, the W = C(L-1, k-1) parity words throw their Syracuse residues
c_v mod 3^k (equivalently m_v; a unit multiple) into 3^k bins.  Counting threshold: W = 3^k at mu*H2(1/mu) = log2 3,
mu_c = 1.6425...  Measured by an exact DP over Z/3^k: collision mass Q = 3^k sum (N/W)^2, coverage = #{x : N(x) > 0}/3^k,
against the random-throw null E[Q] = 1 + (3^k - 1)/W and E[coverage] = 1 - exp(-W/3^k).
Q/Q_null > 1 = arithmetic coincidences beyond chance (the fixed-shape analogue of Q_n's excess).
Wrong variant: c <- 3c + 1 at chosen positions (no powers of 2: residues collapse) must give Q/Q_null >> 1.
Usage: python e450_mean_letter_transition.py K LMIN LMAX
"""
import sys, math
import numpy as np
K, LMIN, LMAX = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
def H2(p): return -p * math.log2(p) - (1 - p) * math.log2(1 - p)
lo, hi = 1.5, 2.0
for _ in range(60):
    mid = (lo + hi) / 2
    if mid * H2(1 / mid) < math.log2(3): lo = mid
    else: hi = mid
print(f"mu_c (W = 3^k threshold) = {lo:.5f}; log2 3 = {math.log2(3):.5f}")
M = 3 ** K; r = np.arange(M)
def dist(L, k, wrong=False):
    N = np.zeros((k + 1, M)); N[1, 1 % M] = 1.0
    for j in range(1, L):
        perm = (3 * r + (1 if wrong else pow(2, j, M))) % M
        Mx = N.copy()
        for i in range(1, k): np.add.at(Mx[i + 1], perm, N[i])   # c -> 3c + 2^j is 3-to-1 mod 3^k: needs add.at
        N = Mx
    return N[k]
print("  L   mu      W/3^k        Q        Q_null    Q/Q_null   coverage  cov_null")
for L in range(LMIN, LMAX + 1):
    k = K; W = math.comb(L - 1, k - 1); Nk = dist(L, k); assert abs(Nk.sum() - W) < 1e-6 * W
    P = Nk / W; Q = M * (P ** 2).sum(); Qn = 1 + (M - 1) / W
    cov = (Nk > 0.5).mean(); covn = 1 - math.exp(-W / M)
    print(f"{L:3d}  {L / k:.3f}  {W / M:10.4f}  {Q:9.4f}  {Qn:9.4f}  {Q / Qn:8.4f}   {cov:.4f}    {covn:.4f}", flush=True)
Nw = dist(LMIN + 4, K, wrong=True); Pw = Nw / Nw.sum(); print(f"wrong variant (c <- 3c+1) at L={LMIN + 4}: Q/Q_null = {M * (Pw ** 2).sum() / (1 + (M - 1) / Nw.sum()):.1f}")
