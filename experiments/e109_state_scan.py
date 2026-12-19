"""e109 (queue item 34): scan relation states Z' = A Z + C (A prime to 3) for growth K_N/K_{N-1} vs the
max-cycle weight 3 p1^2 and A2.  Falsification: any non-diagonal state growing faster than 3 p1^2 asymptotically.
usage: e109_state_scan.py law.bin N theta"""
import sys, numpy as np
path, N, th = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
mu = np.fromfile(path, dtype=np.float32).astype(np.float64); mu /= mu.sum()
levels = {}
for m in (N-2, N-1, N):
    M = 3**m
    levels[m] = mu if m == N else mu.reshape(-1, M).sum(axis=0)
def K(m, A, C):
    M = 3**m; x = np.arange(M, dtype=np.int64); nu = levels[m]
    return M*np.dot(nu, nu[(A*x + C) % M])
print(f"theta={th} 3p1^2={3*(1-th)**2:.4f} A2={3*(1-th)/(1+th):.4f}  Q ratio={K(N,1,0)/K(N-1,1,0):.4f}")
rows = []
for A in (1, 2, 4, 5, 7, 8, 10, 11, 13, 16, -1, -2):
    for C in range(-4, 5):
        if (A, C) == (1, 0): continue
        k1, k2, k3 = K(N-2, A, C), K(N-1, A, C), K(N, A, C)
        rows.append((k3/k2, k2/k1, A, C, k3))
rows.sort(reverse=True)
for r in rows[:12]: print(f"A={r[2]:3d} C={r[3]:3d}  growth={r[0]:.4f} (prev {r[1]:.4f})  K_N={r[4]:.3g}")
