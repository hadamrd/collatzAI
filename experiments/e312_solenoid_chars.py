"""e312: does mu_{1/2} project to Haar on the 3-adic solenoid (R x Q_3)/Z[1/3]?  (Monte Carlo + exact pieces.)

If K (Collatz tile) were a fundamental domain of the lattice Z[1/3] (covolume 1) with density 1, the pushforward of mu to
the solenoid would be Haar, i.e. E chi_xi(Y) = 0 for every xi in Z[1/3] \\ {0}, chi_xi(y) = e(xi y_R - {xi y_3}_3).
xi = k integer: E e(k Y_R) (Y_3 in Z_3).  xi = k/3^j: needs Y_3 mod 3^j.
Prints |E chi_xi| with MC standard error 1/sqrt(N); control theta = 0.45 / 0.6 (should not vanish if the effect is
specific to 1/2).
Usage: python e312_solenoid_chars.py theta [Nmillions]
"""
import sys, numpy as np
th = float(sys.argv[1]); NM = int(sys.argv[2]) if len(sys.argv) > 2 else 10
J = 4; M = 3**J; inv2 = (M+1)//2
rng = np.random.default_rng(312); L = 300; B = 200_000
XI = [(k, j) for j in range(0, J+1) for k in (1, 2, 4, 5) if (j == 0 or k % 3)]
acc = np.zeros(len(XI), complex); N = 0
for b in range(NM*1_000_000//B):
    a = rng.geometric(1-th, size=(B, L)).astype(np.int64); A = np.cumsum(a, 1)
    yr = np.exp2(np.minimum(np.arange(L)*np.log2(3) - A, 200)).sum(1)
    r = np.zeros(B, np.int64)
    for i in range(J):
        r = (r + 3**i * np.array([pow(inv2, int(e), M) for e in A[:, i]], dtype=np.int64)) % M if B <= 0 else r
    # vectorized pow: inv2^A mod M via repeated squaring
    r = np.zeros(B, np.int64)
    for i in range(J):
        p = np.ones(B, np.int64); base = np.full(B, inv2, np.int64); e = A[:, i].copy()
        while (e > 0).any():
            o = (e & 1) == 1; p[o] = p[o]*base[o] % M; base = base*base % M; e >>= 1
        r = (r + 3**i * p) % M
    ok = np.isfinite(yr) & (yr < 1e12)
    for q, (k, j) in enumerate(XI):
        frac3 = ((k * (r[ok] % 3**j)) % 3**j) / 3**j if j > 0 else 0.0     # {k Y_3 / 3^j}_3
        acc[q] += np.exp(2j*np.pi*((k*yr[ok]/3**j) % 1.0 - frac3)).sum()
    N += ok.sum()
print(f"e312 theta={th} N={N}  MC s.e. ~ {1/np.sqrt(N):.1e}")
for q, (k, j) in enumerate(XI):
    print(f"  xi = {k}/3^{j}:  |E chi| = {abs(acc[q]/N):.2e}")
