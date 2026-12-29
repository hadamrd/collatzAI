"""e455b: directed spectral radius vs undirected expansion of the Collatz pair on the primitive layer mod q (duality.md section 9).
Klawe (FOCS 1981; SIAM J. Comput. 13 (1984)) shows that graphs on Z/n defined by finitely many rational affine maps are not
expanders.  So the symmetrized gap 1 - lambda_max((B+B*)/2) must tend to 0 as n grows, while the directed spectral radius
of B can stay below 1 (B is non-normal).  This measures both, plus the operator norm and the norm of B^t at t = log2 q
(transient growth), for q = p^m and for primes.
Usage: python e455b_klawe_check.py
"""
import numpy as np, math
from e455_prime_power_layers import prim_matrix
from sympy import primerange
def stats(p, m):
    B = prim_matrix(p, m); q = p ** m
    rho = abs(np.linalg.eigvals(B)).max()
    sym = np.linalg.eigvalsh((B + B.conj().T) / 2).max()
    t = max(1, round(math.log2(q))); Bt = np.linalg.matrix_power(B, t); nt = np.linalg.norm(Bt, 2)
    return q, rho, 1 - sym, nt, t
print("    q        rho(B)   1-lam_max(sym)   ||B^t||, t=log2 q   ||B^t||^(1/t)")
for p, m in [(5, 1), (5, 2), (5, 3), (5, 4), (5, 5), (7, 4), (11, 3), (13, 3)] + [(p, 1) for p in [101, 211, 401, 809, 1601, 3203]]:
    q, rho, g, nt, t = stats(p, m)
    print(f" {q:6d}   {rho:.4f}     {g:.5f}          {nt:.3e} (t={t})       {nt ** (1 / t):.4f}", flush=True)
