"""e342: factor the LE2 class ratio into participation x phase (l2_geometry 7.8, after e340/e341).
Shell-1 classes m0 mod 3^{k-w} (top w digits of m averaged), as in e333:
  V_{w,k} = class mean of Phi_k^2,  Pi_{w,k} = class mean of pi_k,  C_{w,k} = V_{w,k} / Pi_{w,k}  (phase factor).
  ratio r = V_{w,k}/V_{w-1,k-1} = [Pi_{w,k}/Pi_{w-1,k-1}] * [C_{w,k}/C_{w-1,k-1}] = rP * rC   (exact identity).
Reports, for the half window w = ceil(k/2)+2 and fixed w: max/median of r, rP, rC; the variance share of log rP and
log rC in log r across classes; and at the argmax class the two factors.  Check: rP*rC == r to rounding.
Usage: python e342_le2_factor.py file.npz
"""
import sys, math
import numpy as np
d = np.load(sys.argv[1]); K = int(d['K']); base = d['base']; F1 = d['F1']; PI = d['PI']
MK = 3 ** K; dl = -np.ones(MK, np.int64); p = 1
for j in range(3 ** (K - 1)):
    dl[p] = j; p = p * 4 % MK
m = dl[(-base) % MK]; sh = m % 3 != 0; ms = m[sh]


def cls(Z, w, k):
    M0 = 3 ** (k - w); key = ms % M0; cnt = np.bincount(key, minlength=M0)
    return np.bincount(key, weights=Z, minlength=M0) / np.maximum(cnt, 1)


print(f"e342 theta={float(d['theta'])} K={K}")
print(" w     k  #cls   max r  (rP, rC at argmax)    median r   max rP  med rP   max rC  med rC   varshare logrP / logrC / 2cov   chk")
for mode in ['half', 'fix4', 'fix6']:
    for k in range(7, K):
        w = math.ceil(k / 2) + 2 if mode == 'half' else int(mode[3:])
        if w >= k: continue
        M0 = 3 ** (k - w); s1 = np.arange(M0) % 3 != 0
        V1, V0 = cls(F1[sh, k] ** 2, w, k), cls(F1[sh, k - 1] ** 2, w - 1, k - 1)
        P1, P0 = cls(PI[sh, k], w, k), cls(PI[sh, k - 1], w - 1, k - 1)
        r, rP = (V1 / V0)[s1], (P1 / P0)[s1]; rC = r / rP
        chk = np.abs(rP * (V1 / P1)[s1] / (V0 / P0)[s1] - r).max()
        lr, lp, lc = np.log(r), np.log(rP), np.log(rC); vt = lr.var()
        i = int(np.argmax(r))
        print(f" {mode:4s} w={w} k={k:2d} {s1.sum():5d}  {r.max():.3f} ({rP[i]:.3f}, {rC[i]:.3f})    {np.median(r):.3f}    "
              f"{rP.max():.3f}  {np.median(rP):.3f}    {rC.max():.3f}  {np.median(rC):.3f}    "
              f"{lp.var()/vt:.3f} / {lc.var()/vt:.3f} / {2*np.cov(lp, lc)[0,1]/vt:+.3f}   {chk:.1e}")
