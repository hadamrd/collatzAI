"""e122 (queue item 61): test R_m = (2 theta/(1+theta)) * L_m, L_m = 3^m sum_{y mod 3^{m-1}} mu_m(1+3y) mu_{m-1}(y)
(two-map form mu = (1-theta) phi1_* mu + theta h_* mu; the L2 excess is the overlap of the two branches).
usage: law.bin N theta"""
import sys, numpy as np
path, N, th = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
mu = np.fromfile(path, dtype=np.float32).astype(np.float64); mu /= mu.sum()
A2 = 3*(1-th)/(1+th); lv = {}; nu = mu
for m in range(N, 0, -1): lv[m] = nu; nu = nu.reshape(3, -1).sum(axis=0)
lv[0] = np.array([1.0])
Q = {m: 3**m*np.dot(lv[m], lv[m]) for m in range(0, N+1)}
print(f"theta={th}")
for m in range(2, N+1):
    y = np.arange(3**(m-1), dtype=np.int64)
    L = 3**m*np.dot(lv[m][(1 + 3*y) % 3**m], lv[m-1])
    R = Q[m] - A2*Q[m-1]
    if m >= N-5 or m <= 4: print(f"  m={m}: R={R:.9f}  (2t/(1+t))L={2*th/(1+th)*L:.9f}  L={L:.6f}")
