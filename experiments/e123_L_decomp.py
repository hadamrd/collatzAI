"""e123 (queue item 63): check L_m = 3 sum_{j>=1} p_{2j} K_{m-1}(4^j Z + (4^j-1)/3)  (truncated at j <= 8) and the
derived lower bound L_m >= 3 theta^2 (1-theta) K_{m-1}(2Z+1).  usage: law.bin N theta"""
import sys, numpy as np
path, N, th = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
mu = np.fromfile(path, dtype=np.float32).astype(np.float64); mu /= mu.sum()
lv = {}; nu = mu
for m in range(N, 0, -1): lv[m] = nu; nu = nu.reshape(3, -1).sum(axis=0)
def K(m, A, C):
    M = 3**m; x = np.arange(M, dtype=np.int64); return M*np.dot(lv[m], lv[m][(A*x + C) % M])
p = lambda a: (1-th)*th**(a-1)
for m in (6, 10, N):
    y = np.arange(3**(m-1), dtype=np.int64); L = 3**m*np.dot(lv[m][(1+3*y) % 3**m], lv[m-1])
    S = 3*sum(p(2*j)*K(m-1, 4**j, (4**j-1)//3) for j in range(1, 9))
    lb = 3*th**2*(1-th)*K(m-1, 2, 1)
    print(f"theta={th} m={m}: L={L:.8f}  decomposition(j<=8)={S:.8f}  lower bound 3t^2(1-t)K(2Z+1)={lb:.6f}")
