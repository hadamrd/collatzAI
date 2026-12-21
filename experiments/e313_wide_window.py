"""e313: independent reproduction of the wide-window pointwise contraction (l2_geometry 7.8c CORRECTION, reviewer's claim).
V_{w,k}(m0) = E[Phi_k^2 | m = m0 mod 3^{k-w}]  (average over the top w digits of m at level k; Phi_k depends on m mod 3^k)
compared with V_{w-1,k-1}(m0) = E[Phi_{k-1}^2 | m = m0 mod 3^{k-w}]  (top w-1 digits at level k-1): same m0 classes.
Claim to reproduce: for w = 5, max over shell-1 m0 of V_{5,k}/V_{4,k-1} <= 0.8 for all k <= 11; L1 residual of the
LS fit ~0.08-0.14.  Uses e267 npz (F1 = Phi_1).  Shell 1: m != 0 mod 3.
Usage: python e313_wide_window.py data/e305_th0.5_K12.npz
"""
import sys, numpy as np
d = np.load(sys.argv[1]); K = int(d['K']); base = d['base']; F1 = d['F1']; th = float(d['theta'])
MK = 3**K; dl = -np.ones(MK, np.int64); p = 1
for j in range(3**(K-1)): dl[p] = j; p = p*4 % MK
m = dl[(-base) % MK]
print(f"e313 theta={th} K={K}")
print(" w  k   #m0   mean ratio   max ratio   p99 ratio   L1 resid(LS)")
for w in (2, 3, 4, 5, 6):
    for k in range(w+1, K):
        M0 = 3**(k-w); key = m % M0; cnt = np.bincount(key, minlength=M0)
        Vk = np.bincount(key, weights=F1[:, k]**2, minlength=M0)/cnt
        Vk1 = np.bincount(key, weights=F1[:, k-1]**2, minlength=M0)/cnt
        s1 = (np.arange(M0) % 3 != 0) if M0 > 1 else np.ones(1, bool)
        a, b = Vk[s1], Vk1[s1]; r = a/b
        sl = (a*b).sum()/(b*b).sum()
        print(f" {w}  {k:2d}  {s1.sum():5d}   {a.mean()/b.mean():.4f}      {r.max():.4f}      {np.quantile(r, .99):.4f}      {np.abs(a-sl*b).mean()/a.mean():.4f}")
