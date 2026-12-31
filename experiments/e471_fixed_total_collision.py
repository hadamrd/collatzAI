"""e471: fixed-total L2 energy Qfix(n,s) = 2*3^(n-1) * sum_r p(r)^2, p = law of Syrac_n mod 3^n over the C(s-1,n-1)
words of n letters (>=1) and total s (uniform: Tao's law conditioned on S_n = s, theta-free).
Question (repair R-b of ac_tao_route, review 2026-12-31): is Qfix bounded beyond the counting threshold
mu > mu_c = 1.6418 (where C(s-1,n-1) > 3^n)?  Control: the canonical theta=1/2 Q_n (grows ~0.466 n, lq_3adic §9),
recomputed here as the C(s-1,n-1)2^-s mixture.  Counts are exact in float64 (< 2^53).
Usage: python e471_fixed_total_collision.py NMAX"""
import sys, math
import numpy as np
NMAX = int(sys.argv[1])
for n in range(4, NMAX + 1):
    N = 3 ** n; inv2 = pow(2, -1, N); smax = int(2.6 * n) + 2
    x = np.arange(N, dtype=np.int64)
    cnt = {0: np.zeros(N)}; cnt[0][0] = 1.0
    for k in range(n):
        new = {}
        for s, arr in cnt.items():
            base = (3 * x + 1) % N
            for a in range(1, smax - s - (n - k - 1) + 1):
                idx = (pow(inv2, a, N) * base) % N
                tgt = new.setdefault(s + a, np.zeros(N)); tgt += np.bincount(idx, weights=arr, minlength=N)
        cnt = new
    units = 2 * 3 ** (n - 1); row = []; canon = np.zeros(N)
    for s in sorted(cnt):
        tot = cnt[s].sum(); canon += cnt[s] * 2.0 ** (-s)
        if s >= int(1.5 * n) and s <= int(2.5 * n):
            row.append(f"{s/n:.2f}:{units * ((cnt[s] / tot) ** 2).sum():.3f}")
    Qc = units * (canon / canon.sum()) ** 2
    print(f"n={n:2d} canonQ(1/2)={Qc.sum():.3f}  log3(words at mu=2)/n={math.log(math.comb(2*n-1,n-1),3)/n:.2f} | Qfix by mu: " + " ".join(row), flush=True)
