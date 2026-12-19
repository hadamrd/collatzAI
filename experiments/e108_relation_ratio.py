"""e108 (queue item 29): ratio kappa_m = K_m(rel)/Q_m of the Collatz relation pair density to the diagonal.
K_m(rel) = 3^m sum_x mu_m(x) mu_m(g^2 x + (g^2-1)/3 mod 3^m)   (relation Z' = g^2 Z + (g^2-1)/3),
Q_m = 3^m sum_x mu_m(x)^2.  q=2 conjecture for theta < 1/2 requires kappa_m -> 0 (§11.2 criterion).
usage: e108_relation_ratio.py law.bin N g"""
import sys, numpy as np
path, N, g = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
# optional: explicit relation Z' = A Z + C (default A = g^2, C = (g^2-1)/3)
A_ = int(sys.argv[4]) if len(sys.argv) > 4 else g*g
C_ = int(sys.argv[5]) if len(sys.argv) > 5 else (g*g - 1)//3
mu = np.fromfile(path, dtype=np.float32); tot = mu.sum(dtype=np.float64)
c = (g*g - 1)//3
ks = []
for m in range(2, N+1):
    M = 3**m
    nu = (mu if m == N else mu.reshape(-1, M).sum(axis=0, dtype=np.float64).astype(np.float32))
    Q = 0.0; K = 0.0; B = 1 << 22                      # chunked: keeps memory ~ 100 MB beyond nu
    for s0 in range(0, M, B):
        x = np.arange(s0, min(M, s0 + B), dtype=np.int64)
        a = nu[s0:s0 + len(x)].astype(np.float64)
        Q += np.dot(a, a); K += np.dot(a, nu[(A_*x + C_) % M].astype(np.float64))
    Q *= M/tot**2; K *= M/tot**2
    ks.append((m, K/Q, Q))
print(' '.join(f"m={m}:{k:.4f}" for m, k, _ in ks))
print("ratios kappa_m/kappa_{m-1}, last 5:", ' '.join(f"{ks[i][1]/ks[i-1][1]:.4f}" for i in range(len(ks)-5, len(ks))))
# raw growth: K_m/K_{m-1} must be >= the self-loop weight (PROVED lower bound, item 34 check); Q_m/Q_{m-1} -> A2
print("K ratios last 5:", ' '.join(f"{ks[i][1]*ks[i][2]/(ks[i-1][1]*ks[i-1][2]):.4f}" for i in range(len(ks)-5, len(ks))))
print("Q ratios last 5:", ' '.join(f"{ks[i][2]/ks[i-1][2]:.4f}" for i in range(len(ks)-5, len(ks))))
