"""e319: LE2 in mass-weighted quantile form and growing-window form (l2_geometry 7.8d; orders 22 main line).

V_{w,k}(m0) = E[Phi_k^2 | m = m0 mod 3^{k-w}] (top-w-digit average), as in e313.
(LE2-Q) eps_w(k; gamma) := sum_{m0} (V_{w,k} - gamma V_{w-1,k-1})_+ / sum_{m0} V_{w-1,k-1}.
  Exact consequence: E Phi_k^2 <= (gamma + eps_w(k;gamma)) E Phi_{k-1}^2 (classes of equal size).
  Target CONJ: for some fixed w and gamma, sup_k (gamma + eps_w(k;gamma)) < 1.
(LE2-W) growing window: max_{m0} V_{w(k),k}/V_{w(k)-1,k-1} with w(k) = ceil(log_3 k) + c.
Checks: the identity sum V_{w,k} = sum Phi_k^2 (equal class sizes) is asserted; gamma=0 gives eps = mean ratio.
Usage: python e319_le2_quantile.py data/e305_th0.5_K12.npz
"""
import sys
import math
import numpy as np

d = np.load(sys.argv[1]); K = int(d['K']); base = d['base']; F1 = d['F1']; th = float(d['theta'])
MK = 3 ** K; dl = -np.ones(MK, np.int64); p = 1
for j in range(3 ** (K - 1)):
    dl[p] = j; p = p * 4 % MK
m = dl[(-base) % MK]
print(f"e319 theta={th} K={K}")
print(" w  k  mean   eps(g=.5) eps(g=.7) g+eps(.5) g+eps(.7)  max     p99")
for w in (2, 3, 4, 5, 6, 7):
    for k in range(w + 1, K):
        M0 = 3 ** (k - w); key = m % M0; cnt = np.bincount(key, minlength=M0)
        Vk = np.bincount(key, weights=F1[:, k] ** 2, minlength=M0) / cnt
        Vk1 = np.bincount(key, weights=F1[:, k - 1] ** 2, minlength=M0) / cnt
        s1 = (np.arange(M0) % 3 != 0) if M0 > 1 else np.ones(1, bool)
        a, b = Vk[s1], Vk1[s1]
        assert np.allclose(cnt[s1], cnt[s1][0])
        e5 = np.clip(a - .5 * b, 0, None).sum() / b.sum(); e7 = np.clip(a - .7 * b, 0, None).sum() / b.sum()
        r = a / b
        print(f" {w}  {k:2d} {a.sum()/b.sum():.4f}  {e5:.4f}    {e7:.4f}    {.5+e5:.4f}    {.7+e7:.4f}   {r.max():.3f}  {np.quantile(r,.99):.3f}")
print("growing window w(k) = ceil(log3 k) + c:")
for c in (2, 3, 4):
    row = []
    for k in range(4, K):
        w = math.ceil(math.log(k, 3)) + c
        if w >= k:
            continue
        M0 = 3 ** (k - w); key = m % M0; cnt = np.bincount(key, minlength=M0)
        Vk = np.bincount(key, weights=F1[:, k] ** 2, minlength=M0) / cnt
        Vk1 = np.bincount(key, weights=F1[:, k - 1] ** 2, minlength=M0) / cnt
        s1 = (np.arange(M0) % 3 != 0) if M0 > 1 else np.ones(1, bool)
        row.append(f"k={k}:w={w}:{(Vk[s1]/Vk1[s1]).max():.3f}")
    print(f" c={c}  " + "  ".join(row))
