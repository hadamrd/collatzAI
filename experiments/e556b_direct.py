"""e556b: direct check of e556 on the DOUBLED words (no reduction argument used).
For m in a list: U = 2*(u1 1^k u2), V = 2*(v1 1^k v2) letterwise; f = W_U - W_V in Z[x] (exact); factor over Z;
pick the factor with a root on the imaginary axis of modulus in (0.8660, 0.87) (numpy, |Re| < 1e-9 after polishing);
check: (a) the factor is even, (b) exact bisection of h(y) = factor(sqrt y) on the negative axis pins -sigma to 1e-30,
(c) Hensel root = 2 mod 3 of the factor itself (x-level). Also the minimal padding k that makes the factor admissible (m = 3).
Usage: python e556b_direct.py
"""
from fractions import Fraction as Fr
import sympy as sp, numpy as np, math
x = sp.symbols('x')
from e556_admissible_splice import hensel_roots, W as Wy, y
def Wx(u): return Wy(u).subs(y, x)
u1, v1 = (4, 1, 2), (1, 5, 1)
def pair(m, k):
    u2 = (3,) + (2,) * m + (1, 1); v2 = (1, 1) + (2,) * m + (3,)
    return tuple(2 * a for a in u1 + (1,) * k + u2), tuple(2 * a for a in v1 + (1,) * k + v2)
def ev(cs, q): 
    r = 0
    for c in cs: r = r * q + int(c)
    return r
def study(m, k, verbose=True):
    U, V = pair(m, k); f = sp.expand(Wx(U) - Wx(V))
    best = None
    for fac, e in sp.factor_list(f)[1]:
        cs = [complex(c) for c in sp.Poly(fac, x).all_coeffs()]
        if len(cs) < 3: continue
        rts = np.roots(cs)
        im = [r for r in rts if abs(r.real) < 1e-6 and 0.85 < abs(r) < 0.9]
        if im: best = (fac, im); break
    fac, im = best
    P = sp.Poly(fac, x); even = all(c == 0 for c in P.all_coeffs()[-2::-2])
    h = sp.Poly(sp.expand(fac.subs(x, sp.sqrt(y))), y).all_coeffs()      # h(y) with fac = h(x^2)
    lo, hi = Fr(-9, 10), Fr(-3, 4)
    assert (ev(h, lo) > 0) != (ev(h, hi) > 0)
    for _ in range(110):
        mid = (lo + hi) / 2
        if (ev(h, mid) > 0) == (ev(h, lo) > 0): lo = mid
        else: hi = mid
    adm = 2 in hensel_roots(sp.expand(fac.subs(x, y)), [2])
    if verbose:
        print(f"m={m} k={k}: len {len(U)}, T {sum(U)}, factor deg {P.degree()}, even {even}, "
              f"|s| = sqrt({float(-hi):.15f}) = {math.sqrt(-hi):.15f}, |s| - sqrt3/2 = {math.sqrt(-hi) - math.sqrt(3)/2:.3e}, "
              f"Hensel root = 2 mod 3: {adm}")
    return adm
for m in (2, 4, 6, 8, 10):
    study(m, 12)
print("minimal padding at m = 3:", [(k, study(3, k, False)) for k in range(0, 9)])
