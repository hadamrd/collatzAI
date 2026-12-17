"""Exp 38: where does the always-positive bias beta_K = sum_{r<2^K} (-1)^{T^K r} come from?  Split by S-class."""
import numpy as np
for K in (16, 20, 22):
    r = np.arange(1 << K, dtype=np.int64)
    y = r.copy(); S = np.zeros_like(r)
    for _ in range(K):
        o = y & 1; S += o; y = np.where(o == 1, (3 * y + 1) >> 1, y >> 1)
    sg = 1 - 2 * (y & 1)
    beta = sg.sum()
    per = np.bincount(S, weights=sg, minlength=K + 1).astype(int)
    cnt = np.bincount(S, minlength=K + 1)
    cum = np.cumsum(per)
    print(f"K={K} beta={beta} = {beta/2**(K/2):.2f} * 2^(K/2)")
    print("   s : " + " ".join(f"{s:>6}" for s in range(K + 1)))
    print("  sum: " + " ".join(f"{v:>6}" for v in per))
    print("  cum: " + " ".join(f"{v:>6}" for v in cum))
    print("  sd : " + " ".join(f"{np.sqrt(c):>6.0f}" for c in cnt))
