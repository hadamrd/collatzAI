"""e120 (queue item 59): raw K_m at feed states y_{a,a+2j}: Z' = 4^j Z + (4^j-1)/3, all m <= N.  usage: law.bin N"""
import sys, numpy as np
path, N = sys.argv[1], int(sys.argv[2])
mu = np.fromfile(path, dtype=np.float32).astype(np.float64); mu /= mu.sum()
states = [(4, 1), (16, 5), (64, 21), (2, 1)]
rows = {s: [] for s in states}
nu = mu
for m in range(N, 0, -1):
    M = 3**m; x = np.arange(M, dtype=np.int64)
    for (A, C) in states: rows[(A, C)].append((m, M*np.dot(nu, nu[(A*x + C) % M])))
    nu = nu.reshape(3, -1).sum(axis=0)
for (A, C), r in rows.items():
    r.sort(); print(f"Z'={A}Z+{C}: " + ' '.join(f"{k:.4f}" for _, k in r))
