"""e110 (item 34 falsification): R_m = Q_m - A2 Q_{m-1}; prediction R_m/R_{m-1} -> max(3 p1^2, 1).
usage: e110_R_rate.py law.bin N theta"""
import sys, numpy as np
path, N, th = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
mu = np.fromfile(path, dtype=np.float32).astype(np.float64); mu /= mu.sum()
A2 = 3*(1-th)/(1+th); Q = {}
for m in range(1, N+1):
    nu = mu if m == N else mu.reshape(-1, 3**m).sum(axis=0)
    Q[m] = 3**m*np.dot(nu, nu)
R = {m: Q[m] - A2*Q[m-1] for m in range(2, N+1)}
print(f"theta={th} A2={A2:.4f} 3p1^2={3*(1-th)**2:.4f} pred={max(3*(1-th)**2,1):.4f}")
print("R_m:", ' '.join(f"{R[m]:.4g}" for m in range(2, N+1)))
print("R ratios:", ' '.join(f"{R[m]/R[m-1]:.4f}" for m in range(3, N+1)))
# second mode: D_m = R_m - r1 R_{m-1} ~ c r2^m  (item 36/37)
r1 = max(3*(1-th)**2, 1.0)
D = {m: R[m] - r1*R[m-1] for m in range(3, N+1)}
print("D_m:", ' '.join(f"{D[m]:.3g}" for m in range(3, N+1)))
print("D ratios (-> r2):", ' '.join(f"{D[m]/D[m-1]:.4f}" for m in range(4, N+1)))
print(f"candidates: 3p2^2={3*((1-th)*th)**2:.4f} 3p1p3={3*(1-th)**2*th**2:.4f} 3p1p2={3*(1-th)**2*th:.4f} 1")
