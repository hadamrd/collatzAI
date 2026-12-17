"""Exp 42: exponent certified by the Syracuse-form tree argument (Theorem 21, paper/syracuse_tilt.md).

H(lam, m) holds (up to a truncation that costs an arbitrarily small factor) if
    G(lam)^m * g_m(q) * (1-q^2) q^(alpha-1) > 1,   q = 1/lam,  G(lam) = lam^alpha / (3(lam-1)),
where g_m(q) = 3^m min_x P_q(Syrac_m = x) (Exp 41 law with Geom(q) letters).
Then pi_a(X) >= c_a X^(log2 lam).  Float computation, not interval arithmetic.
"""
import numpy as np
from e41_syracuse_atoms import atoms

AL = np.log2(3)


def margin(lam, m):
    q = 1 / lam
    G = lam ** AL / (3 * (lam - 1))
    best = -np.inf
    for n, mu, pw in atoms(m, q):
        val = n * np.log(G) + np.log(3.0 ** n * mu.min()) + np.log((1 - q * q) * q ** (AL - 1))
        best = max(best, val)
    return best


if __name__ == "__main__":
    for m in (8, 11, 14):
        lo, hi = 1.2, 2.0
        for _ in range(25):
            mid = (lo + hi) / 2
            (lo, hi) = (mid, hi) if margin(mid, m) > 0 else (lo, mid)
        print(f"levels <= {m}: certified lam = {lo:.4f}, exponent log2(lam) = {np.log2(lo):.4f}", flush=True)
