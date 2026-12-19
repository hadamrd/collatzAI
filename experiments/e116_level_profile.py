"""e116 (queue item 46): two-scale picture test.  psi_v : Z' = Z + 3^v is at 3-adic distance 3^-v from the identity.
Prediction: v steps along (b,b) pairs (weight A2 each) then off-diagonal growth rho_off, so
kappa(v) = K_N(psi_v)/Q_N ~ c (rho_off/A2)^(N-v):  log kappa linear in v with slope log(A2/rho_off).
usage: law.bin N theta"""
import sys, numpy as np
path, N, th = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
mu = np.fromfile(path, dtype=np.float32).astype(np.float64); mu /= mu.sum()
M = 3**N; x = np.arange(M, dtype=np.int64); Q = M*np.dot(mu, mu); A2 = 3*(1-th)/(1+th)
ks = [M*np.dot(mu, mu[(x + 3**v) % M])/Q for v in range(N)]
print(f"theta={th} A2={A2:.4f} 3p1^2={3*(1-th)**2:.4f}")
print("kappa(v):", ' '.join(f"{k:.4g}" for k in ks))
print("kappa(v+1)/kappa(v) [-> A2/rho_off]:", ' '.join(f"{ks[v+1]/ks[v]:.4f}" for v in range(N-1)))
