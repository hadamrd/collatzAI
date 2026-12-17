"""Exp 19: physical-space structure of the energy recursion (lambda = 2 and 1.8).

Densities f_n on Z/3^n (x-coordinates, chain x -> (x-2)/4, 3x/4, (3x+1)/2), detail h_n = f_n - lift(f_{n-1}).
Physical operators on level-n functions:  (T u)(x) = u(g1^{-1} x),  g1^{-1} x = 4x+2.
 B_n(x) = 3 p2 h_{n-1}(4x/3) [x=0 mod 3] + 3 p3 h_{n-1}((2x-1)/3) [x=2 mod 3].
Claims checked:
 (1) h_n = p1 T h_n + B_n                         (control: T with 4x+1)
 (2) class-1 part: h_n|_{x=1} = p1 T(h_n|_{x=0}) exactly, so ||a_1|| = p1 ||a_0||
 (3) <B_0, T B_2> = 3 p2 p3 <D, D o phi>, D = h_{n-1}, phi(y) = 2y+1   (inner products = means over Z/3^n)
 (4) kappa - p1 = [p1 Re<T^2 a_0, B_2> + Re<T a_2, B_0>] / ||a||^2
 and reports rho(phi) = <D, D o phi>/||D||^2.
"""
import sys, math
import numpy as np

ALPHA = math.log2(3)
N = 10; M = 3 ** N
x = np.arange(M, dtype=np.int64)
i4, i2 = pow(4, -1, M), pow(2, -1, M)
g1, g2, g3 = ((x - 2) * i4) % M, (3 * x * i4) % M, ((3 * x + 1) * i2) % M

for lam in (2.0, 1.8):
    g = lam ** -2 + (lam ** (ALPHA - 2) + lam ** (ALPHA - 1)) / 3
    p1, p2, p3 = lam ** -2 / g, lam ** (ALPHA - 2) / (3 * g), lam ** (ALPHA - 1) / (3 * g)
    rho = np.full(M, 1.0 / M)
    for it in range(3000):
        new = np.zeros(M)
        np.add.at(new, g1, p1 * rho); np.add.at(new, g2, p2 * rho); np.add.at(new, g3, p3 * rho)
        if np.abs(new - rho).sum() < 1e-15: rho = new; break
        rho = new
    f = lambda n: 3 ** n * np.bincount(x % 3 ** n, weights=rho, minlength=3 ** n)
    def h(n):
        fn = f(n); m = 3 ** n; y = np.arange(m)
        return fn - f(n - 1)[y % 3 ** (n - 1)]
    ip = lambda u, v: float(np.mean(u * v))
    print(f"lam={lam}  p=({p1:.4f},{p2:.4f},{p3:.4f})")
    for n in (6, 8, 10):
        m = 3 ** n; y = np.arange(m, dtype=np.int64); a = h(n); D = h(n - 1); m1 = 3 ** (n - 1)
        T = lambda u, c=2: u[(4 * y + c) % m]
        B = np.zeros(m)
        c0, c2 = y % 3 == 0, y % 3 == 2
        B[c0] = 3 * p2 * D[((4 * y[c0]) // 3) % m1]          # 4x/3 for x = 0 mod 3
        B[c2] = 3 * p3 * D[((2 * y[c2] - 1) // 3) % m1]      # (2x-1)/3 for x = 2 mod 3
        r1 = np.abs(a - (p1 * T(a) + B)).max(); r1c = np.abs(a - (p1 * T(a, 1) + B)).max()
        a0 = np.where(c0, a, 0); a1 = np.where(y % 3 == 1, a, 0); a2 = np.where(c2, a, 0)
        r2 = np.abs(a1 - p1 * T(a0)).max()
        B0, B2 = np.where(c0, B, 0), np.where(c2, B, 0)
        phi = (2 * np.arange(m1) + 1) % m1
        lhs3 = ip(B0, T(B2)); rhs3 = 3 * p2 * p3 * ip(D, D[phi]) / 3 * 3   # mean over Z/3^n vs Z/3^(n-1): see note
        rhs3 = p2 * p3 * float(np.mean(D * D[phi])) * 3
        kap = ip(T(a), a) / ip(a, a)
        pred4 = p1 + (p1 * ip(T(T(a0)), B2) + ip(T(a2), B0)) / ip(a, a)
        print(f"  n={n}: (1) resid {r1:.1e} (control {r1c:.1e})  (2) resid {r2:.1e}  ||a1||/||a0||={math.sqrt(ip(a1,a1)/ip(a0,a0)):.4f}"
              f"  (3) {lhs3:.6e} vs {rhs3:.6e}  (4) kappa {kap:.5f} vs {pred4:.5f}  rho(phi)={ip(D, D[phi])/ip(D, D):+.4f}")
