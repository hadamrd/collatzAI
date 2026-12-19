"""e111 (item 38): growth K_N/K_{N-1} at listed relation states Z' = A Z + C.  usage: law.bin N theta A:C ..."""
import sys, numpy as np
path, N, th = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
mu = np.fromfile(path, dtype=np.float32).astype(np.float64); mu /= mu.sum()
lv = {m: (mu if m == N else mu.reshape(-1, 3**m).sum(axis=0)) for m in range(N-4, N+1)}
def K(m, A, C):
    M = 3**m; x = np.arange(M, dtype=np.int64); return M*np.dot(lv[m], lv[m][(A*x + C) % M])
print(f"theta={th} 3p1^2={3*(1-th)**2:.4f} 3p2^2={3*(th*(1-th))**2:.4f} A2={3*(1-th)/(1+th):.4f}")
for s in sys.argv[4:]:
    A, C = map(int, s.split(':')); ks = [K(m, A, C) for m in range(N-4, N+1)]
    print(f"Z'={A}Z{C:+d}: K_N={ks[-1]:.4g} growth " + ' '.join(f"{ks[i]/ks[i-1]:.4f}" for i in range(1, 5)))
