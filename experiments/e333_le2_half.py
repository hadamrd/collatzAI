"""e333: LE2-W with a half window w(k) = ceil(k/2) + c (orders 28 follow-up, l2_geometry 7.8f).
From an e267/e324 npz (needs F1 = Phi_k per base g).  Shell-1 classes m0 mod 3^{k-w}:
  V_{w,k}(m0) = E over the top w digits of Phi_k^2  (exact uniform digit average: equal-size groups),
  ratio_k(m0) = V_{w,k}(m0) / V_{w-1,k-1}(m0)  (same classes mod 3^{k-w}).
Reports max / p99 / median / mean-ratio for w = ceil(k/2)+c, c in {-1,0,1,2}, and fixed w for comparison.
Check: the global mean of V_{w,k} equals E Phi_k^2 over shell 1 (printed error).
Usage: python e333_le2_half.py file.npz
"""
import sys, math
import numpy as np

d = np.load(sys.argv[1]); K = int(d['K']); base = d['base']; F1 = d['F1']
MK = 3 ** K; dl = -np.ones(MK, np.int64); p = 1
for j in range(3 ** (K - 1)):
    dl[p] = j; p = p * 4 % MK
m = dl[(-base) % MK]; sh = (m % 3 != 0)
print(f"e333 theta={float(d['theta'])} K={K}")


def V(w, k):
    M0 = 3 ** (k - w); key = m % M0; cnt = np.bincount(key, minlength=M0); s1 = (np.arange(M0) % 3 != 0)
    v = np.bincount(key, weights=F1[:, k] ** 2, minlength=M0) / np.maximum(cnt, 1)
    return v[s1], cnt[s1]


for k in range(4, K):
    v, c = V(1, k); err = abs((v * c).sum() / c.sum() - (F1[sh, k] ** 2).mean())
    if err > 1e-12:
        print("CHECK FAILED", k, err)
print(" mean check done")
for c in (-1, 0, 1, 2, 'fix6', 'fix8'):
    print(f"\n window {'w = ceil(k/2) + ' + str(c) if isinstance(c, int) else c}")
    for k in range(5, K):
        w = (math.ceil(k / 2) + c) if isinstance(c, int) else int(c[3:])
        if w < 2 or w > k - 1:
            continue
        a, _ = V(w, k); b, _ = V(w - 1, k - 1); r = a / b
        print(f"  k={k:2d} w={w} #cls={len(r):6d}  max {r.max():.3f}  p99 {np.quantile(r, .99):.3f}  median {np.median(r):.3f}  meanratio {a.mean()/b.mean():.3f}")
