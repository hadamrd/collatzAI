"""e134 (queue item 82): inflow increments dI_m = dD_m - 3p1^2 dD_{m-1}, D_m = K_m(2Z+1) (dilation state; item 73 split, exact).
If the shape of D is (3p1^2 self-loop) x (geometric inflow), dI_m must be geometric.  K_18(2Z+1) may be supplied
(= K_18(4Z+1)/theta from e133, by the halving identity).  usage: law.bin N theta [K_{N+1}(2Z+1)]"""
import sys, numpy as np
path, N, th = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
mu = np.fromfile(path, dtype=np.float32); mu = mu/np.float32(np.sum(mu, dtype=np.float64))
def K(v, A, C):
    M = len(v); tot = 0.0; CH = 1 << 22
    for s0 in range(0, M, CH):
        x = np.arange(s0, min(M, s0 + CH), dtype=np.int64)
        tot += np.dot(v[s0:s0 + len(x)].astype(np.float64), v[(A*x + C) % M].astype(np.float64))
    return M*tot
D = {}; v = mu
for m in range(N, 8, -1):
    D[m] = K(v, 2, 1); print(f"K_{m}(2Z+1) = {D[m]:.7f}", flush=True)
    v = v.reshape(3, -1).sum(axis=0)
if len(sys.argv) > 4: D[N+1] = float(sys.argv[4])
ms = sorted(D); s = 3*(1-th)**2
dD = {m: D[m] - D[m-1] for m in ms[1:]}
dI = {m: dD[m] - s*dD[m-1] for m in ms[2:]}
print("m   dD_m        dI_m        dI ratio")
prev = None
for m in ms[2:]:
    print(f"{m:2d}  {dD[m]:+.4e}  {dI[m]:+.4e}  " + (f"{dI[m]/prev:.4f}" if prev else ''))
    prev = dI[m]
