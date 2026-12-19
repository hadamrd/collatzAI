"""e128 (queue item 73): which branch of the dilation split carries the slow drift?
D_m(2,0) = 3(1-t)^2 D_{m-1}(2,0) + t^2 D_m(2,1) + t(1-t) E_m + t(1-t) F_m   (e125, U = Z+1 coordinates)
Prints per-m increments of each component; the inflow I_m = hh + E + F terms.  usage: law.bin N theta"""
import sys, numpy as np
path, N, th = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
mu = np.fromfile(path, dtype=np.float32).astype(np.float64); mu /= mu.sum()
lv = {}; nu = mu
for m in range(N, 0, -1): lv[m] = nu; nu = nu.reshape(3, -1).sum(axis=0)
nuU = lambda m: np.roll(lv[m], 1)
def D(m, c, b):
    M = 3**m; u = np.arange(M, dtype=np.int64); v = nuU(m); return M*np.dot(v, v[(c*u + b) % M])
rows = []
for m in range(6, N+1):
    M = 3**m; u = np.arange(M, dtype=np.int64); v = nuU(m); vp = nuU(m-1)
    ok = (2*u + 2) % 3 == 0
    E = th*(1-th)*M*np.dot(v[ok], vp[((2*u[ok] + 2)//3) % 3**(m-1)])
    F = th*(1-th)*M*np.dot(v, v[(6*u - 1) % M])
    hh = th**2*D(m, 2, 1); d20 = D(m, 2, 0); self_ = 3*(1-th)**2*D(m-1, 2, 0)
    rows.append((m, d20, self_, hh, E, F, d20 - (self_ + hh + E + F)))
r = np.array(rows)
print(f"theta={th}: columns m, D(2,0), self, hh, E, F, split-residual")
for x in r: print(f"  {int(x[0]):2d} {x[1]:.6f} {x[2]:.6f} {x[3]:.6f} {x[4]:.6f} {x[5]:.6f} {x[6]:+.1e}")
dd = np.diff(r[:, 1:6], axis=0)
print("increments (m=7..N): D(2,0) | hh | E | F | inflow I=hh+E+F")
for k, x in enumerate(dd):
    print(f"  {int(r[k+1,0]):2d} {x[0]:+.2e} | {x[2]:+.2e} | {x[3]:+.2e} | {x[4]:+.2e} | {x[2]+x[3]+x[4]:+.2e}")
