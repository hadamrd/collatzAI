"""e332: orders 28, T and LS.  From an e324 npz (F1, PI, VF1..VF8), theta = 1/2, shell-1 classes m0 mod 3^{k-w}.

(T) as a function of w at fixed k:  T_w(m0) = |V_w - VFbar_w| / V_w, with V_w = E_s Phi_k^2 (true top-w-digit average)
and VFbar_w = E_s VF_w (spectrum frozen at each m, phase averaged).  Reports median / p90 / max over classes.
Merged (LS) (T folded into LS): phase factor R_w = V_w / pibar_w (pibar = E_s pi_k) per class; C1 = max, c1 = min,
and the level-to-level growth of max and median of R  ([V_w/pibar]_k vs [V_{w-1}/pibar]_{k-1}).
Split (LS) for comparison: R^F_w = VFbar_w / pibar_w.
Exact check: w = 1 => VF_1 = E_t Phi_k^2 (spectrum independent of the top digit, l2_geometry 7.8).
Usage: python e332_T_vs_w.py file.npz
"""
import sys
import numpy as np

d = np.load(sys.argv[1]); K = int(d['K']); base = d['base']; F1 = d['F1']; PI = d['PI']
MK = 3 ** K; dl = -np.ones(MK, np.int64); p = 1
for j in range(3 ** (K - 1)):
    dl[p] = j; p = p * 4 % MK
m = dl[(-base) % MK]
WS = [w for w in range(1, 9) if f'VF{w}' in d.files]
print(f"e332 theta={float(d['theta'])} K={K} windows {WS}")


def cls(k, w):
    M0 = 3 ** (k - w); key = m % M0; cnt = np.bincount(key, minlength=M0); s1 = (np.arange(M0) % 3 != 0)
    avg = lambda x: (np.bincount(key, weights=x, minlength=M0) / np.maximum(cnt, 1))[s1]
    return avg


for k in range(2, K):
    key = m % 3 ** (k - 1); cnt = np.bincount(key, minlength=3 ** (k - 1))
    V1 = np.bincount(key, weights=F1[:, k] ** 2, minlength=3 ** (k - 1)) / np.maximum(cnt, 1)
    err = np.abs(d['VF1'][:, k] - V1[key]).max()
    if err > 1e-10:
        print(f"  CHECK FAILED k={k}: {err:.1e}")
print("  w = 1 exactness check done (silent = all <= 1e-10)")
R = {}
for k in range(max(2, K - 3), K):
    print(f"\n k = {k}")
    print("  w  #cls   T: median    p90      max   | merged R=V/pi: c1      C1    C1/c1  median | split RF=VF/pi: C1/c1")
    for w in WS:
        if w > k - 1:
            continue
        avg = cls(k, w)
        V = avg(F1[:, k] ** 2); VFb = avg(d[f'VF{w}'][:, k]); PIb = avg(PI[:, k])
        T = np.abs(V - VFb) / V; Rw = V / PIb; RF = VFb / PIb
        R[(w, k)] = Rw
        print(f"  {w}  {len(V):5d}   {np.median(T):.3f}   {np.quantile(T, .9):.3f}   {T.max():.3f}   |"
              f"  {Rw.min():.4f}  {Rw.max():.4f}  {Rw.max()/Rw.min():7.2f}  {np.median(Rw):.4f} |  {RF.max()/RF.min():7.2f}")
print("\n merged phase-factor growth  max[R_w]_k / max[R_{w-1}]_{k-1}  and median ratio")
for (w, k), Rw in sorted(R.items()):
    if (w - 1, k - 1) in R:
        Rp = R[(w - 1, k - 1)]
        print(f"  w={w} k={k}: max ratio {Rw.max()/Rp.max():.3f}  median ratio {np.median(Rw)/np.median(Rp):.3f}")
