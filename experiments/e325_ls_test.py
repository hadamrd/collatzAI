"""e325: test of (LS) and (T) for LE2-W (l2_geometry 7.8e) from e324 output.

Per shell-1 class m0 mod 3^{k-w}:  V = E_s Phi_k^2 (actual top-w-digit average), VFbar = E_s VF_w (frozen spectrum,
phase averaged), PIbar = E_s pi_k.  (T): |V - VFbar| / V.  (LS): ratio VF_w/pi_k pointwise (c1 = min, C1 = max)
and the level-to-level ratio of the class quantities.  Exact check: w = 1 => VF_1(m) = E_t Phi_k^2 over the top
digit (spectrum independent of the top digit, l2_geometry 7.8) -> error printed.
Usage: python e325_ls_test.py file.npz
"""
import sys
import numpy as np

d = np.load(sys.argv[1]); K = int(d['K']); base = d['base']; F1 = d['F1']; PI = d['PI']
MK = 3 ** K; dl = -np.ones(MK, np.int64); p = 1
for j in range(3 ** (K - 1)):
    dl[p] = j; p = p * 4 % MK
m = dl[(-base) % MK]
WS = [w for w in range(1, 7) if f'VF{w}' in d.files]
print(f"e325 theta={float(d['theta'])} K={K}")
for k in range(2, K):
    M1 = 3 ** (k - 1); key = m % M1; cnt = np.bincount(key, minlength=M1)
    V1 = np.bincount(key, weights=F1[:, k] ** 2, minlength=M1) / np.maximum(cnt, 1)
    err = np.abs(d['VF1'][:, k] - V1[key]).max()
    print(f" k={k:2d}  w=1 exact check |VF1 - E_t Phi^2| = {err:.1e}")
print(" w  k  #cls  (T) med|V-VFb|/V  max   (LS) VF/pi: min   max    | class V/V_prev: max  ; VFb/VFb_prev max; PIb/PIb_prev max")
for w in WS:
    VF = d[f'VF{w}']
    for k in range(w + 1, K):
        M0 = 3 ** (k - w); key = m % M0; cnt = np.bincount(key, minlength=M0)
        s1 = (np.arange(M0) % 3 != 0)
        avg = lambda x: np.bincount(key, weights=x, minlength=M0) / np.maximum(cnt, 1)
        V = avg(F1[:, k] ** 2); VFb = avg(VF[:, k]); PIb = avg(PI[:, k])
        Vp = avg(F1[:, k - 1] ** 2)
        VFp = avg(d[f'VF{w-1}'][:, k - 1]) if w >= 2 else None
        PIp = avg(PI[:, k - 1])
        T = np.abs(V - VFb)[s1] / V[s1]
        sh = (m % 3 != 0)
        lsr = VF[sh, k] / PI[sh, k]
        line = f" {w}  {k:2d} {s1.sum():5d}   {np.median(T):.3f}   {T.max():8.3f}     {lsr.min():.4f}  {lsr.max():8.3f}   |  {(V/Vp)[s1].max():8.3f}"
        if VFp is not None:
            line += f"  ;  {(VFb/VFp)[s1].max():8.3f}"
        line += f"  ;  {(PIb/PIp)[s1].max():.3f}"
        print(line, flush=True)
