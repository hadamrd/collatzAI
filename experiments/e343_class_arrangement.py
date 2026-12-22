"""e343: is the LE2-H class max set by the joint law of (z, rho) or by the 3-adic arrangement of residues?
(l2_geometry 7.8h mass balance; 7.8m review side-observation: data max rC is BELOW a phase-shuffled null.)
Residues r mod 3^{k-1} (shell 1): z(r) = Phi_{k-1}(r)^2, y(r) = mean of Phi_k^2 over the 3 lifts, rho = y/z.
LE2 class ratio (window w): r_C = sum_C y / sum_C z over the 3^{w-1} residues r = m0 mod 3^{k-w} (identical to e333).
Nulls (10 draws each):
  N3  permute whole residues (z, y) pairs into random classes: keeps the joint law, kills the 3-adic arrangement;
  Gj  permute whole groups of 3^j residues sharing r mod 3^{k-1-j} (the top j digits of r kept together) into random
      class slots (j = 0 is N3): the smallest j that reproduces the data max is the scale of the compensation.
  (an earlier N1, rho permuted with z kept, was dropped: pairing tiny-z rho with heavy z blows up, uninformative)
Check: data r_C equals e333's V(w,k)/V(w-1,k-1).  Usage: python e343_class_arrangement.py file.npz
"""
import sys, math
import numpy as np
d = np.load(sys.argv[1]); K = int(d['K']); base = d['base']; F1 = d['F1']
MK = 3 ** K; dl = -np.ones(MK, np.int64); p = 1
for j in range(3 ** (K - 1)):
    dl[p] = j; p = p * 4 % MK
m = dl[(-base) % MK]; sh = m % 3 != 0; ms = m[sh]
rng = np.random.default_rng(7)
print(f"e343 theta={float(d['theta'])} K={K}")
print(" window  w  k  #cls   data max  med  | null max (mean of 10) for groups 3^j kept intact, j = 0 1 2 3 4   chk")
for mode in ['half', 'fix6', 'fix4']:
    for k in range(8, K):
        w = math.ceil(k / 2) + 2 if mode == 'half' else int(mode[3:])
        if w >= k: continue
        R = 3 ** (k - 1); key = ms % R; cnt = np.bincount(key, minlength=R); ok = cnt > 0
        z = np.bincount(key, weights=F1[sh, k - 1] ** 2, minlength=R)[ok] / cnt[ok]
        y = np.bincount(key, weights=F1[sh, k] ** 2, minlength=R)[ok] / cnt[ok]
        res = np.arange(R)[ok]; M0 = 3 ** (k - w); ck = res % M0
        def cr(yv, zv, ckey):
            return np.bincount(ckey, weights=yv, minlength=M0)[np.unique(ckey)] / np.bincount(ckey, weights=zv, minlength=M0)[np.unique(ckey)]
        rd = cr(y, z, ck)
        # check vs direct class means
        V1 = np.bincount(ms % M0, weights=F1[sh, k] ** 2, minlength=M0); V0 = np.bincount(ms % M0, weights=F1[sh, k - 1] ** 2, minlength=M0)
        u = np.unique(ck); chk = np.abs(V1[u] / V0[u] - rd).max()
        out = []
        for j in range(5):
            if j > w - 1: out.append(float('nan')); continue
            G = 3 ** j; low = res % (R // G)            # group id: r mod 3^{k-1-j}; members differ in top j digits
            order = np.lexsort((res // (R // G), low)); zs, ys, lows = z[order], y[order], low[order]
            ug, start = np.unique(lows, return_index=True); sizes = np.diff(np.append(start, len(lows)))
            mx = []
            for _ in range(10):
                perm = rng.permutation(len(ug))
                # move group perm[i] into the slot of group i: residues keep their top digits, take the slot's low part
                idx = np.concatenate([np.arange(start[q], start[q] + sizes[q]) for q in perm]) if len(set(sizes)) > 1 else (start[perm][:, None] + np.arange(sizes[0])).ravel()
                slot_low = np.repeat(ug, sizes)
                ck2 = slot_low % M0
                mx.append(cr(ys[idx], zs[idx], ck2).max())
            out.append(np.mean(mx))
        print(f" {mode:4s}  {w:2d} {k:2d} {len(u):5d}   {rd.max():.3f}  {np.median(rd):.3f} |  " + "  ".join(f"{v:.3f}" for v in out) + f"   {chk:.0e}")
