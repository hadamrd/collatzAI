"""Exp 35: bias of the k-th parity over the initial segment n < 2^K, for k beyond the bit length K.

B(K,k) = E_{n<2^K} (-1)^{T^k(n) mod 2}.  For k < K this is exactly 0 (Terras).  For k >= K the high bits are 0 and
the bias is governed by low frequencies of f_k (Prop B).  Also split out the n already on the cycle {1,2} (and 0).
"""
import numpy as np
for K in (14, 18, 20):
    n = np.arange(1 << K, dtype=np.int64)
    y = n.copy()
    print(f"K={K}")
    rows = []
    for k in range(0, 6 * K + 1):
        if k >= K and (k - K) % max(1, K // 4) == 0 or k == K:
            par = (y & 1)
            oncyc = (y <= 2)
            b_all = 1 - 2 * par.mean()
            b_off = 1 - 2 * par[~oncyc].mean() if (~oncyc).any() else float('nan')
            print(f"   k={k:>4} k/K={k/K:4.2f}  bias={b_all:+.5f}  bias(not yet on cycle)={b_off:+.5f}  "
                  f"frac on cycle={oncyc.mean():.4f}  sqrt-level={1/np.sqrt((~oncyc).sum()+1):.5f}")
        y = np.where(y & 1, (3 * y + 1) >> 1, y >> 1)
