"""e329: (P) participation contraction, class-wise (l2_geometry 7.8e), from an e324 npz (needs PI, Q).

Claim tested (VERIFIED numerics): for shell-1 classes m0 mod 3^{k-w} (g = -4^m), the class-averaged participation
pibar_k = E_s pi_k (pi_k = sum_{3∤u} p_u^2 of the layer-k spectrum) satisfies pibar_k / pibar_{k-1} -> 1/3 uniformly,
with NO upward extreme-value drift of the class max (contrast: V, VFbar in e325).  Also: unnormalized class energy
E_s delta_k^2 pi_k, class-averaged delta ratio (digit martingale, should be ~1 at theta = 1/2), and the shell-1
Gaussian constant E pi_k |P_k| (|P_k| = 2*3^{k-1}; complex Gaussian spectrum -> 2).
Check: w = k-1 classes have one point per... (no exact identity here; the k = 1 row E pi|P| = 1 exactly is the control).
Usage: python e329_participation.py file.npz
"""
import sys
import numpy as np

d = np.load(sys.argv[1]); K = int(d['K']); base = d['base']; PI = d['PI']; Q = d['Q']
MK = 3 ** K; dl = -np.ones(MK, np.int64); p = 1
for j in range(3 ** (K - 1)):
    dl[p] = j; p = p * 4 % MK
m = dl[(-base) % MK]; sh = (m % 3 != 0)
dQ = np.diff(Q, axis=1)
print(f"e329 theta={float(d['theta'])} K={K}  #base={len(base)}")
print(" k   E[pi|P|] all   shell1   ratio")
prev = None
for k in range(1, K + 1):
    P = 2 * 3 ** (k - 1); a = PI[:, k].mean() * P; b = PI[sh, k].mean() * P
    print(f" {k:2d}   {a:.4f}       {b:.4f}   {'' if prev is None else f'{b/prev:.4f}'}"); prev = b
print(" class-wise (shell 1): pibar ratio max/median ; energy ratio min-max ; delta ratio min-max")
for w in range(3, 9):
    for k in range(w + 1, K + 1):
        M0 = 3 ** (k - w); key = m % M0; cnt = np.bincount(key, minlength=M0); s1 = (np.arange(M0) % 3 != 0)
        avg = lambda x: np.bincount(key, weights=x, minlength=M0) / np.maximum(cnt, 1)
        r = (avg(PI[:, k]) / avg(PI[:, k - 1]))[s1]
        E = (avg(PI[:, k] * dQ[:, k - 1] ** 2) / avg(PI[:, k - 1] * dQ[:, k - 2] ** 2))[s1]
        dr = (avg(dQ[:, k - 1]) / avg(dQ[:, k - 2]))[s1]
        print(f" w={w} k={k:2d} #cls={s1.sum():6d}  P {r.max():.4f}/{np.median(r):.4f} ; E {E.min():.4f}-{E.max():.4f} ; d {dr.min():.4f}-{dr.max():.4f}")
