"""e135 (queue item 85): the inflow chain into the dilation state.
Derived (two-map form; Z at level m, Z' at level m-1):
  E_raw = 3^m P(Z = (3Z'-1)/2)           = th * G_m          (phi1 branch of Z impossible mod 3)
  G_m   = 3^m P(Y = 3Z' - 1)             = 3(1-th) K_{m-1}(2Z-1) + th * H_m,   H_m = 3^m P(W = 6Z' - 2)
  K(2Z-1) = th * K(Z-1)                  (halving identity, beta = alpha mod 3)
Checks the identities and prints increments / ratios of K(Z-1), K(2Z-1), G, E_raw, K(2Z+1).  usage: law.bin N theta"""
import sys, numpy as np
path, N, th = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
mu = np.fromfile(path, dtype=np.float32); mu = mu/np.float32(np.sum(mu, dtype=np.float64))
lv = {N: mu}
for m in range(N-1, 8, -1): lv[m] = lv[m+1].reshape(3, -1).sum(axis=0)
CH = 1 << 22
def corr(vx, vy, A, C):            # 3^{m_y} * sum_x vx(x) vy(A x + C mod len(vy)),  x over len(vx)
    My = len(vy); tot = 0.0
    for s0 in range(0, len(vx), CH):
        x = np.arange(s0, min(len(vx), s0 + CH), dtype=np.int64)
        tot += np.dot(vx[s0:s0 + len(x)].astype(np.float64), vy[(A*x + C) % My].astype(np.float64))
    return My*tot
def E_raw(m):                      # 3^m sum_{z = 1 mod 3} mu_m(z) mu_{m-1}((2z+1)/3)
    vm, vp = lv[m], lv[m-1]; M = len(vm); tot = 0.0
    for s0 in range(0, M, CH):
        z = np.arange(s0, min(M, s0 + CH), dtype=np.int64); ok = z % 3 == 1
        tot += np.dot(vm[s0:s0 + len(z)][ok].astype(np.float64), vp[((2*z[ok] + 1)//3) % len(vp)].astype(np.float64))
    return M*tot
rows = {}
for m in range(10, N+1):
    Kz1 = corr(lv[m], lv[m], 1, -1); K2m1 = corr(lv[m], lv[m], 2, -1); K21 = corr(lv[m], lv[m], 2, 1)
    G = corr(lv[m-1], lv[m], 3, -1); H = corr(lv[m-1], lv[m], 6, -2); E = E_raw(m)
    K2m1_prev = corr(lv[m-1], lv[m-1], 2, -1)
    rows[m] = dict(Kz1=Kz1, K2m1=K2m1, G=G, E=E, K21=K21)
    print(f"m={m}: K(Z-1)={Kz1:.7f} K(2Z-1)={K2m1:.7f} [halving resid {K2m1-th*Kz1:+.1e}]  G={G:.7f} [split resid {G-(3*(1-th)*K2m1_prev+th*H):+.1e}]"
          f"  E_raw={E:.7f} [E-th*G {E-th*G:+.1e}]  K(2Z+1)={K21:.7f}", flush=True)
ms = sorted(rows)
for key in ('Kz1', 'G', 'E', 'K21'):
    d = [rows[m][key] - rows[m-1][key] for m in ms[1:]]
    print(f"{key:4s} increments: " + ' '.join(f"{x:+.3e}" for x in d) + " | ratios: " + ' '.join(f"{d[i]/d[i-1]:.3f}" for i in range(1, len(d))))
