"""e97: verify the exact L^2 recursion Q_n = A2*Q_{n-1} + R_n for mu_theta on Z_3.
Q_n = 3^n * sum_x mu_n(x)^2 ; A2 = 3*sum p_a^2 ;
R_n = 3^n * sum_{a != a', a = a' mod 2} p_a p_a' * P(Z = u Z' + (u-1)/3 mod 3^{n-1}),  u = 2^{a-a'}.
(pairs with a-a' odd cannot collide mod 3). Law from e90 dump (float32, natural coords mod 3^N)."""
import sys, numpy as np
law_path, theta, N = sys.argv[1], float(sys.argv[2]), int(sys.argv[3])
AMAX = 60
mu = np.fromfile(law_path, dtype=np.float32).astype(np.float64)
assert mu.size == 3**N
p = np.array([(1-theta)*theta**(a-1) for a in range(1, AMAX+1)])
A2 = 3*np.sum(p**2)
def marg(m):  # law mod 3^m
    return mu.reshape(-1, 3**m).sum(axis=0)
Q = {m: 3**m*np.sum(marg(m)**2) for m in range(0, N+1)}
for n in range(2, N+1):
    M = 3**(n-1); nu = marg(n-1); mod_n = 3**n
    x = np.arange(M)
    off = 0.0; viol = 0.0
    for i in range(1, AMAX+1):
        for j in range(1, AMAX+1):
            if i == j: continue
            d = i - j
            u = pow(2, d, mod_n) if d > 0 else pow(pow(2, -1, mod_n), -d, mod_n)
            w = p[i-1]*p[j-1]
            if d % 2:   # u = 2 mod 3 -> no collision possible; check
                continue
            assert u % 3 == 1
            c = ((u - 1)//3) % M
            off += w*np.sum(nu[(u*x + c) % M]*nu)   # P(Z = uZ'+c), Z'=x
    R = mod_n*off
    print(f"n={n:2d} Q_n={Q[n]:.8f} A2*Q_(n-1)+R_n={A2*Q[n-1]+R:.8f} diff={Q[n]-A2*Q[n-1]-R:+.2e} R_n={R:.6f}")
