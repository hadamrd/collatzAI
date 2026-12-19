"""e204 (GC attack B), part 5: ungated head law, Shannon vs Renyi-2 deficits.

O_k = sum_{m<=k} 3^{m-1} 2^{-A_m}, letters iid Geom(theta).  Law of O_k mod 3^n by the recursion
nu_j (mod 3^{n-k+j}) = sum_a p_a (phi_a)_* nu_{j-1} (mod 3^{n-k+j-1}),  phi_a(y) = 2^{-a}(3y+1), nu_0 = delta_0.
Reports, for k = ceil(kappa n):
  D1 = n log 3 - H(O_k mod 3^n)               (Shannon deficit; the entropy route needs D1 = o(n) with a rate)
  D2 = log(3^n sum nu^2) = n log 3 - H_2       (Renyi-2 deficit = log F_head; GC-type L^2 needs D2 = O(log n))
  D1|A = n log 3 - H(O_k | A_k)  is >= D1 and <= D1 + H(A_k)  (not computed; H(A_k) = O(log k)).
usage: python e204_gcB_headH.py theta kappa nmin nmax
"""
import sys, math
import numpy as np


def head_law(theta, n, k):
    A = int(math.ceil(12 * math.log(10) / -math.log(theta))) + 1
    p = [(1 - theta) * theta ** (a - 1) for a in range(1, A + 1)]
    base = n - k
    law = np.zeros(3 ** base); law[0] = 1.0
    for j in range(1, k + 1):
        M = 3 ** (base + j)
        y = np.arange(M // 3, dtype=np.int64)       # previous level residues
        z = 3 * y + 1                               # 3y+1 mod M (exact, < M)
        new = np.zeros(M)
        inv2 = pow(2, -1, M); f = 1
        for a in range(A):
            f = (f * inv2) % M
            new[(z * f) % M] += p[a] * law      # injective in y for fixed a
        law = new / new.sum()
    return law


if __name__ == "__main__":
    theta, kappa = float(sys.argv[1]), float(sys.argv[2]); nmin, nmax = int(sys.argv[3]), int(sys.argv[4])
    H = (-(1 - theta) * math.log(1 - theta) - theta * math.log(theta)) / (1 - theta)
    H2 = math.log((1 + theta) / (1 - theta))
    print(f"theta={theta} kappa={kappa}  kappa*H={kappa*H:.4f}  kappa*H2={kappa*H2:.4f}  log3={math.log(3):.4f}")
    print("  n   k     D1 (Shannon)   D2 (Renyi-2 = log F_head)   symbolic Renyi-2 floor n log3 - k H2")
    for n in range(nmin, nmax + 1):
        k = min(n, int(math.ceil(kappa * n)))
        nu = head_law(theta, n, k)
        nz = nu[nu > 0]
        D1 = n * math.log(3) + float((nz * np.log(nz)).sum())
        D2 = math.log(3 ** n * float(np.dot(nu, nu)))
        print(f"{n:3d} {k:3d}     {D1:8.4f}        {D2:8.4f}                 {n*math.log(3) - k*H2:+8.4f}", flush=True)
