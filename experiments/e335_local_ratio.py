"""e335: local level-to-level ratio of the top-digit energy per residue (lead from the 7.8g review).

For each shell-1 residue r = m mod 3^{k-1}:  z(r) = Phi_{k-1}(r)^2  (level k-1 phase sum),
y(r) = E_t Phi_k(r + t 3^{k-1})^2 = 2|A_+,k(r)|^2  (level k, top digit averaged; 7.8 top-digit identity).
Local ratio rho = y/z.  Reported: z-mass-weighted distribution of rho (is it bimodal near {0, 1/2}?), the share of
z-mass with rho in [0.45, 0.55] and rho < 0.05, as a function of the z-quantile (heavy residues vs bulk), and the
resonance test: for heavy residues, max_t |Phi_k(r,t)| vs |Phi_{k-1}(r)| (rho = 1/2 <=> Phi_k(r,t) ~ Phi_{k-1}(r) cos(...)).
Check: E_z-weighted rho = sum y / sum z = mean contraction of E Phi^2 (printed against direct means).
Usage: python e335_local_ratio.py file.npz
"""
import sys
import numpy as np

d = np.load(sys.argv[1]); K = int(d['K']); base = d['base']; F1 = d['F1']
MK = 3 ** K; dl = -np.ones(MK, np.int64); p = 1
for j in range(3 ** (K - 1)):
    dl[p] = j; p = p * 4 % MK
m = dl[(-base) % MK]
print(f"e335 theta={float(d['theta'])} K={K}")
for k in range(6, K):
    Mk, Mk1 = 3 ** k, 3 ** (k - 1)
    rk = m % Mk
    # unique residues mod 3^k: Phi_k
    phik = np.zeros(Mk); np.put(phik, rk, F1[:, k])
    r1 = np.arange(Mk1)
    phik1 = np.zeros(Mk1); np.put(phik1, m % Mk1, F1[:, k - 1])
    lifts = np.stack([phik[r1 + t * Mk1] for t in range(3)])        # Phi_k at the 3 lifts
    y = (lifts ** 2).mean(0); z = phik1 ** 2
    sh = (r1 % 3 != 0)
    y, z, L = y[sh], z[sh], lifts[:, sh]
    zs = z / z.sum()
    rho = np.where(z > 0, y / np.maximum(z, 1e-300), 0)
    chk = (y.sum() / z.sum())
    order = np.argsort(-z); cz = np.cumsum(zs[order])
    print(f"\n k={k}: residues {len(z)}  sum y / sum z = {chk:.4f}")
    print("   z-mass band     #res   mass   w-mean rho   share rho in[.45,.55]   share rho<.05   median max_t|Phi_k|/|Phi_k-1|")
    lo = 0.0
    for hi in (0.1, 0.25, 0.5, 0.75, 0.9, 1.0):
        sel = order[(cz > lo) & (cz <= hi + 1e-15)] if lo > 0 else order[cz <= hi + 1e-15]
        if len(sel) == 0:
            sel = order[:1]
        w = zs[sel]; rr = rho[sel]
        a = w[(rr > .45) & (rr < .55)].sum() / w.sum(); b = w[rr < .05].sum() / w.sum()
        res = np.median(np.abs(L[:, sel]).max(0) / np.sqrt(z[sel]))
        print(f"   ({lo:.2f},{hi:.2f}]   {len(sel):6d}  {w.sum():.3f}   {(w*rr).sum()/w.sum():.4f}       {a:.3f}                 {b:.3f}          {res:.3f}")
        lo = hi
    hist, edges = np.histogram(np.clip(rho, 0, 2), bins=[0, .05, .15, .25, .35, .45, .55, .65, .8, 1, 1.5, 2.01], weights=zs)
    print("   z-weighted hist of rho:", " ".join(f"[{edges[i]:.2f},{edges[i+1]:.2f}):{hist[i]:.3f}" for i in range(len(hist))))
