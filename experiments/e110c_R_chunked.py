"""e110c (queue item 56): R_m = Q_m - A2 Q_{m-1} from a float32 law, memory-mapped and chunked (for N = 17).
Lower levels: nu_m(x) = sum over the 3^{N-m} lifts; built incrementally from level m+1 (nu_m = reshape(3, 3^m).sum)."""
import sys, numpy as np
path, N, th = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
mm = np.memmap(path, dtype=np.float32, mode='r'); A2 = 3*(1-th)/(1+th)
M = 3**N; B = 3**12; tot = 0.0; QN = 0.0
nu = np.zeros(3**(N-1), dtype=np.float64)          # level N-1 accumulated chunkwise
for s0 in range(0, M, B):
    a = mm[s0:s0+B].astype(np.float64); tot += a.sum(); QN += np.dot(a, a)
    off = s0 % 3**(N-1); nu[off:off+len(a)] += a        # chunks of 3^12 align with 3^(N-1)
Q = {N: M*QN/tot**2}
m = N-1
while m >= 1:
    Q[m] = 3**m*np.dot(nu, nu)/tot**2
    nu = nu.reshape(3, 3**(m-1)).sum(axis=0); m -= 1
R = {m: Q[m] - A2*Q[m-1] for m in range(2, N+1)}
print(f"theta={th} mass={tot:.9f}")
print("R_m (m=8..N):", ' '.join(f"{R[m]:.6f}" for m in range(8, N+1)))
print("D_m (m=9..N):", ' '.join(f"{R[m]-R[m-1]:.3e}" for m in range(9, N+1)))
