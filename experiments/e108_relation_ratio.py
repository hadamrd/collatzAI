"""e108 (queue item 29): ratio kappa_m = K_m(rel)/Q_m of the Collatz relation pair density to the diagonal.
K_m(rel) = 3^m sum_x mu_m(x) mu_m(g^2 x + (g^2-1)/3 mod 3^m)   (relation Z' = g^2 Z + (g^2-1)/3),
Q_m = 3^m sum_x mu_m(x)^2.  q=2 conjecture for theta < 1/2 requires kappa_m -> 0 (§11.2 criterion).
usage: e108_relation_ratio.py law.bin N g"""
import sys, numpy as np
path, N, g = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
mu = np.fromfile(path, dtype=np.float32).astype(np.float64); mu /= mu.sum()
c = (g*g - 1)//3
ks = []
for m in range(2, N+1):
    M = 3**m; nu = mu.reshape(-1, M).sum(axis=0); x = np.arange(M)
    Q = M*np.sum(nu*nu); K = M*np.sum(nu*nu[(g*g*x + c) % M])
    ks.append((m, K/Q, Q))
print(' '.join(f"m={m}:{k:.4f}" for m, k, _ in ks))
print("ratios kappa_m/kappa_{m-1}, last 5:", ' '.join(f"{ks[i][1]/ks[i-1][1]:.4f}" for i in range(len(ks)-5, len(ks))))
