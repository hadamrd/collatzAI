"""e191 (item 198): exact lift imbalance along thin chains of Tao's law at theta (law file, natural coords mod 3^N).
D_n(x) = 2*3^(n-1) * mu_n(x) on units (mean 1); the three lifts x + k 3^n have mean D_n(x) exactly.
eta_n(x) = 1 - min_k D_{n+1}(x + k 3^n) / D_n(x).
Scored chain: reductions of the level-(N-1) argmin.  Also: eta at each level-n argmin.
usage: law.bin N nmin"""
import sys, numpy as np
path, N, nmin = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
mu = np.fromfile(path, dtype=np.float32); mu /= np.float32(np.sum(mu, dtype=np.float64))
lv = {N: mu}; del mu
for k in range(N-1, 0, -1): lv[k] = lv[k+1].reshape(3, -1).sum(axis=0)
del lv[N]                                                     # only levels <= N-1 are used
D = lambda n, x: 2*3**(n-1)*float(lv[n][x % 3**n])
def eta(n, x):
    x %= 3**n; ch = [D(n+1, x + k*3**n) for k in range(3)]; return 1 - min(ch)/D(n, x), ch
def argmin_units(n):
    v = lv[n].copy(); v[0::3] = np.inf; i = int(np.argmin(v)); del v; return i, D(n, i)
xs, Dmin = argmin_units(N-1)
print(f"level {N-1} argmin x={xs} D={Dmin:.5f}")
print(" n   D_n(chain)  eta_n   n*eta_n  takes-losing-lift   | level-n argmin: D_min  eta  n*eta")
for n in range(nmin, N-1):
    e, ch = eta(n, xs); nxt = D(n+1, xs % 3**(n+1)); losing = abs(nxt - min(ch)) < 1e-12*max(ch)
    xa, da = argmin_units(n); ea, _ = eta(n, xa)
    print(f"{n:2d}  {D(n, xs):.5f}   {e:.4f}  {n*e:.3f}    {losing}   | {da:.5f}  {ea:.4f}  {n*ea:.3f}", flush=True)
