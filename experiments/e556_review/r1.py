"""Independent referee check of drafts_imaginary_radius §6. Own code; only sympy/mpmath/fractions."""
import random, sys, math
from fractions import Fraction as Fr
import sympy as sp, mpmath as mp
x, y = sp.symbols('x y')

def Wc(u):
    """coefficient dict exponent->coeff of W_u(x) = sum_i 3^i x^{T - S_{i+1}}"""
    T = sum(u); S = 0; d = {}
    for i, a in enumerate(u):
        S += a; d[T - S] = d.get(T - S, 0) + 3**i
    return d
def evalW(u, q):
    return sum(c * q**e for e, c in Wc(u).items())
def poly(u, var):
    return sum(c * var**e for e, c in Wc(u).items())

# 1. concatenation identity, random exact checks at rational points
random.seed(1)
bad = 0
for t in range(500):
    u = tuple(random.randint(1, 6) for _ in range(random.randint(1, 6)))
    up = tuple(random.randint(1, 6) for _ in range(random.randint(1, 6)))
    q = Fr(random.randint(-50, 50), random.randint(1, 40))
    lhs = evalW(u + up, q); rhs = q**sum(up) * evalW(u, q) + 3**len(u) * evalW(up, q)
    bad += lhs != rhs
print("concat identity: mismatches", bad, "of 500")
# wrong variant: 3^{L'} instead of 3^L
badw = 0
for t in range(200):
    u = tuple(random.randint(1, 6) for _ in range(random.randint(1, 6)))
    up = tuple(random.randint(1, 6) for _ in range(random.randint(1, 6)))
    if len(u) == len(up): continue
    q = Fr(random.randint(-50, 50), random.randint(1, 40))
    badw += evalW(u + up, q) != q**sum(up) * evalW(u, q) + 3**len(up) * evalW(up, q)
print("wrong variant (3^{L'}) mismatches:", badw)

def v3(n):
    n = int(n)
    if n == 0: return 10**9
    k = 0
    while n % 3 == 0: n //= 3; k += 1
    return k

u1, v1 = (4, 1, 2), (1, 5, 1)
D1 = sp.expand(poly(u1, y) - poly(v1, y))
print("D1 factored:", sp.factor(D1))
cub = y**3 + 2*y**2 + 3*y + 3
N = 200
# 3-adic root alpha of cubic mod 3^N, alpha = 1 mod 3, by Newton
mod = 3**N
cp = sp.Poly(cub, y); dcp = cp.diff()
def pev(P, a, M=None):
    r = 0
    for c in P.all_coeffs():
        r = r * a + int(c)
        if M: r %= M
    return r
a = 1
for _ in range(12):
    a = (a - pev(cp, a, mod) * pow(pev(dcp, a, mod), -1, mod)) % mod
assert pev(cp, a, mod) == 0
alpha = a
print("alpha mod 27 =", alpha % 27, " v3(alpha-1) =", v3(alpha - 1))
D1p = sp.Poly(D1, y)
c = v3(pev(D1p.diff(), alpha, mod))
print("c = v3(D1'(alpha)) =", c, "(threshold 3+k > 2c means k >", 2*c - 3, ")")
