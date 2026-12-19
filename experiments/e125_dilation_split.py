"""e125 (queue item 66): check the two-map split of the dilation overlap D_m(2,0) = K_m(2Z+1) in U = Z+1 coordinates:
D_m(2,0) = 3(1-t)^2 D_{m-1}(2,0) + t^2 D_m(2,1) + t(1-t) E_m + t(1-t) F_m,
E_m = 3^m P(3U' = 2U+2 mod 3^m),  F_m = 3^m P(U' = 6U-1 mod 3^m).   usage: law.bin N theta"""
import sys, numpy as np
path, N, th = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
mu = np.fromfile(path, dtype=np.float32).astype(np.float64); mu /= mu.sum()
lv = {}; nu = mu
for m in range(N, 0, -1): lv[m] = nu; nu = nu.reshape(3, -1).sum(axis=0)
def nuU(m):                                   # law of U = Z+1 mod 3^m: nu(u) = mu(u-1)
    return np.roll(lv[m], 1)
def D(m, c, b):
    M = 3**m; u = np.arange(M, dtype=np.int64); v = nuU(m); return M*np.dot(v, v[(c*u + b) % M])
for m in (6, 10, N):
    M = 3**m; u = np.arange(M, dtype=np.int64); v = nuU(m); vp = nuU(m-1)
    ok = (2*u + 2) % 3 == 0
    E = M*np.dot(v[ok], vp[((2*u[ok] + 2)//3) % 3**(m-1)])
    F = M*np.dot(v, v[(6*u - 1) % M])
    lhs = D(m, 2, 0); rhs = 3*(1-th)**2*D(m-1, 2, 0) + th**2*D(m, 2, 1) + th*(1-th)*(E + F)
    print(f"theta={th} m={m}: D(2,0)={lhs:.9f}  split={rhs:.9f}  [self {3*(1-th)**2*D(m-1,2,0):.4f}, hh {th**2*D(m,2,1):.4f}, E {th*(1-th)*E:.4f}, F {th*(1-th)*F:.4f}]")
