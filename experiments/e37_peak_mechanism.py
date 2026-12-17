"""Exp 37: mechanism of the 1/K Fourier peaks.  Correlation of (-1)^{f_K(r)} with the square wave
(-1)^{floor(3^j r / 2^K)}, split by S = number of odd steps among the first K.  Hypothesis: the class S = j carries
it, via T^K(r) = 3^j r/2^K + delta, delta = c_v/2^K."""
import numpy as np
for K in (16, 20):
    r = np.arange(1 << K, dtype=np.int64)
    y = r.copy(); S = np.zeros_like(r)
    for _ in range(K):
        o = y & 1; S += o; y = np.where(o == 1, (3 * y + 1) >> 1, y >> 1)
    sgn = 1 - 2 * (y & 1)
    print(f"K={K}")
    for j in range(K // 4, K // 2 + 3):
        sq = 1 - 2 * ((3**j * r) >> K & 1)
        tot = (sgn * sq).mean()
        cls = S == j
        within = (sgn * sq)[cls].mean()
        delta = y[cls] - (3**j * r[cls]) / 2**K
        others = (sgn * sq)[~cls].sum() / 2**K
        print(f"  j={j:>2} corr={tot:+.4f} K*corr={K*tot:+.3f} | P(S=j)={cls.mean():.4f} within-class={within:+.4f} "
              f"other classes={others:+.4f} | delta mean={delta.mean():.3f} sd={delta.std():.3f}")
