"""e318: orders (23) Z1 - exact check of the Collatz Dirichlet-series identity.

T(n) = n/2 (n even), (3n+1)/2 (n odd).  For r in [1, 2^k] with m_r odd steps among the first k:
  T^k(r + 2^k t) = T^k(r) + 3^{m_r} t           (shift law),
so Z_k(s) = sum_{n>=1} T^k(n)^{-s} = sum_r 3^{-m_r s} zeta(s, beta_r), beta_r = T^k(r)/3^{m_r}.
Res_{s=1} = sum_r 3^{-m_r} = (4/3)^k.  Hurwitz zeta(0, b) = 1/2 - b gives Z_k(0) = 2^{k-1} - S_k, S_k = sum beta_r,
and S_{k+1} = (4/3) S_k + 2^k/3, S_0 = 1  =>  S_k = 2^{k-1} + (4/3)^k/2  =>  Z_k(0) = -(1/2)(4/3)^k.
Checks: exact Fractions for k <= 14; random shift-law tests; wrong variant (zeta(0,b) = -b) must fail.
Usage: python e318_zeta_identity.py [--kmax 14]
"""
import argparse
import random
from fractions import Fraction as F


def Tk(n, k):
    m = 0
    for _ in range(k):
        if n % 2:
            n = (3 * n + 1) // 2
            m += 1
        else:
            n //= 2
    return n, m


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--kmax", type=int, default=14)
    a = ap.parse_args()
    for k in range(a.kmax + 1):
        S, res = F(0), F(0)
        for r in range(1, 2 ** k + 1):
            t, m = Tk(r, k)
            S += F(t, 3 ** m)
            res += F(1, 3 ** m)
        assert 2 ** k * F(1, 2) - S == -F(1, 2) * F(4, 3) ** k and res == F(4, 3) ** k, k
        if k >= 1:
            assert S == F(4, 3) * Sprev + F(2 ** (k - 1), 3), k
        Sprev = S
        wrong = -S
        assert wrong != -F(1, 2) * F(4, 3) ** k or k == 0
    rnd = random.Random(318)
    for _ in range(5000):
        k = rnd.randint(1, 20); r = rnd.randint(1, 2 ** k); t = rnd.randint(0, 10 ** 9)
        x, m = Tk(r, k)
        assert Tk(r + 2 ** k * t, k)[0] == x + 3 ** m * t
    print(f"Z_k(0) = -(1/2)(4/3)^k, Res = (4/3)^k, recursion: exact for k <= {a.kmax}; shift law 5000/5000;"
          " wrong variant fails for k >= 1")


if __name__ == "__main__":
    main()
