"""e105 (queue item 20): 3-adic 'detail' s_n = || mu * (m_n - m_{n-1}) ||_1
   = sum_{x mod 3^n} | mu_n(x) - mu_{n-1}(x mod 3^{n-1}) / 3 |,   n = 1..N.
Sum s_n < inf  =>  mu << Haar (L^1-Cauchy densities).  Also prints the L^2 analogue
e_n = Q_n - Q_{n-1} (shell energy) for comparison.  usage: e105_detail.py law.bin N"""
import sys, numpy as np
path, N = sys.argv[1], int(sys.argv[2])
mu = np.fromfile(path, dtype=np.float32).astype(np.float64); mu /= mu.sum()
marg = {m: mu.reshape(-1, 3**m).sum(axis=0) for m in range(N+1)}
out = []
for n in range(1, N+1):
    fine = marg[n]; coarse = np.tile(marg[n-1], 3)   # index x mod 3^n -> x mod 3^{n-1}
    s = np.abs(fine - coarse/3).sum()
    e = 3**n*np.sum(fine**2) - 3**(n-1)*np.sum(marg[n-1]**2)
    out.append((n, s, e))
print(' '.join(f"n={n}:s={s:.4f}" for n, s, e in out))
r = [out[k][1]/out[k-1][1] for k in range(len(out)-3, len(out))]
print("last ratios s_n/s_{n-1}:", ' '.join(f"{x:.4f}" for x in r), "| partial sum:", f"{sum(s for _, s, _ in out):.4f}")
