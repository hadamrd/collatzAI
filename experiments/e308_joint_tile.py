"""e308: is the joint law of (Y_R, Y_3) on R x Q_3 uniform on a self-affine "tile"?  (adelic.md section 3; VERIFIED-numerics
probe, Monte Carlo.)

Setting: Y = sum_i 3^i 2^{-A_{i+1}}, letters iid P(a) = (1-th) th^{a-1}.  Y converges in Z_3 always, and in R iff
th > 1 - log2/log3 = 0.369.  The joint law mu on R x Q_3 is stationary for the maps phi_a(y) = 2^{-a}(1 + 3y), whose
Haar Jacobian is |3 2^{-a}|_R |3 2^{-a}|_3 = 2^{-a}.  At th = 1/2, P(a) = 2^{-a} = Jacobian, so mu is a.c. iff it is
Haar on a self-affine tile (pieces a.e. disjoint) -- CONJ "Collatz tile".  For th != 1/2, Shannon entropy
h(th)/(1-th) < Lyapunov sum log2/(1-th), so mu is singular (dimension < 2): control.

Statistic, at resolution (3-adic level n, real bin width h), on the window Y_R in [0, R):
   J_q = sum_cells mu(cell)^q / vol(cell)^{q-1}     (unbiased factorial-moment estimators from counts)
   uniform density on its support  <=>  J_3 / J_2^2 = 1   (Cauchy-Schwarz/Hoelder equality), and J_2 bounded under
   refinement; singular  =>  J_2 -> infinity.
Tile test 2 (appended): conditional entropy of the first letter given the cell.
Usage: python e308_joint_tile.py theta [Nmillions] [R]
"""
import sys, numpy as np
th = float(sys.argv[1]); NM = int(sys.argv[2]) if len(sys.argv) > 2 else 20; R = float(sys.argv[3]) if len(sys.argv) > 3 else 4.0
NMAX = 11; M = 3**NMAX; inv2 = (M + 1)//2
rng = np.random.default_rng(308)
L = 260 if th <= 0.55 else 160                      # real tail truncation (terms ~ (3 E 2^-a)^i)
yr_all, res_all, a1_all = [], [], []
B = 200_000
for b in range(NM*1_000_000 // B):
    a = rng.geometric(1-th, size=(B, L)).astype(np.int64)
    A = np.cumsum(a, 1)
    # real: sum_i 3^i 2^{-A_{i+1}} computed in log2 to avoid overflow
    lg = np.arange(L)*np.log2(3) - A
    yr = np.exp2(np.minimum(lg, 60)).sum(1)
    # 3-adic: sum_{i<NMAX} 3^i inv2^{A_{i+1}} mod 3^NMAX
    r = np.zeros(B, dtype=np.int64)
    for i in range(NMAX):
        p = np.ones(B, dtype=np.int64); base = np.full(B, inv2, dtype=np.int64); e = A[:, i].copy()
        while (e > 0).any():                                 # vectorized modpow
            odd = (e & 1) == 1
            p[odd] = (p[odd]*base[odd]) % M
            base = (base*base) % M; e >>= 1
        r = (r + (3**i)*p) % M
    keep = yr < R
    yr_all.append(yr[keep]); res_all.append(r[keep]); a1_all.append(np.minimum(a[keep, 0], 12))
yr = np.concatenate(yr_all); res = np.concatenate(res_all); a1 = np.concatenate(a1_all); N = len(yr); Ntot = NM*1_000_000
print(f"e308 theta={th} samples={Ntot} in window [0,{R}): {N} ({N/Ntot:.4f})   h(th)/log2 = "
      f"{(-(1-th)*np.log(1-th)-th*np.log(th))/np.log(2):.5f}")
print(" n   h        cells/occupied   J2           J3/J2^2     (J2 of the conditional law on the window, unbiased)")
for n in (2, 4, 6, 8, 10):
    for hb in (0.05, 0.0125, 0.003125):
        nb = int(np.ceil(R/hb))
        key = (res % 3**n) * nb + np.minimum((yr/hb).astype(np.int64), nb-1)
        c = np.bincount(key).astype(np.float64); c = c[c > 0]
        vol = hb * 3.0**(-n)
        J2 = (c*(c-1)).sum()/(N*(N-1.0))/vol
        J3 = (c*(c-1)*(c-2)).sum()/(N*(N-1.0)*(N-2.0))/vol**2
        mean_occ = N/len(c)
        if mean_occ < 3: continue
        print(f"{n:2d}  {hb:.5f}   {mean_occ:9.1f}       {J2:10.4f}   {J3/J2**2:.4f}")

# ---- tile test 2: is the first letter a function of the point?  H(a1 | cell) -> 0 iff pieces phi_a(T) a.e. disjoint ----
# (necessary for the tile picture; plug-in entropy on cells with >= 50 samples, weighted by mass; parity of a1 is fixed
#  by Y mod 3, so the baseline at n >= 1 is H(a1 | parity).)
pa = np.bincount(a1, minlength=13)[1:]/N
H0 = -(pa[pa > 0]*np.log2(pa[pa > 0])).sum()
print(f" H(a1) = {H0:.4f} bits;  H(a1 | cell) [mass fraction of cells used]:")
for n in (1, 2, 4, 6, 8):
    row = []
    for hb in (0.2, 0.05, 0.0125, 0.003125):
        nb = int(np.ceil(R/hb))
        key = (res % 3**n) * nb + np.minimum((yr/hb).astype(np.int64), nb-1)
        u, inv = np.unique(key, return_inverse=True)
        tab = np.zeros((len(u), 13)); np.add.at(tab, (inv, a1), 1)
        tot = tab.sum(1); ok = tot >= 50
        P = tab[ok]/tot[ok, None]
        Hc = -(np.where(P > 0, P*np.log2(np.where(P > 0, P, 1)), 0)).sum(1)
        row.append(f"{(Hc*tot[ok]).sum()/tot[ok].sum():.4f} [{tot[ok].sum()/N:.2f}]")
    print(f"   n={n:2d}  h=0.2,0.05,0.0125,0.0031:  " + "   ".join(row))
