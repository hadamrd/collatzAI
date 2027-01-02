"""Irreducibility certificates of h_m = P_m / (y (y-1)) (k = 12) for a range of m, rigorous mod-p degree sets;
plus exact rational bracket of the real root near -3/4 and the Hensel certificate at the lift of alpha.
Usage: python3 r4.py m0 m1 k"""
import sys, math
from fractions import Fraction as Fr
import sympy as sp, mpmath as mp
y = sp.symbols('y')
def Wc(u):
    T = sum(u); S = 0; d = {}
    for i, a in enumerate(u):
        S += a; d[T - S] = d.get(T - S, 0) + 3**i
    return d
def v3(n):
    if n == 0: return 10**9
    k = 0
    while n % 3 == 0: n //= 3; k += 1
    return k
def pev(cs, a):
    r = 0
    for c in cs: r = r * a + c
    return r
def coeffs(m, k):
    u2 = (3,) + (2,) * m + (1, 1); v2 = (1, 1) + (2,) * m + (3,)
    U = (4, 1, 2) + (1,) * k + u2; V = (1, 5, 1) + (1,) * k + v2
    a, b = Wc(U), Wc(V); n = max(list(a) + list(b))
    return [a.get(e, 0) - b.get(e, 0) for e in range(n, -1, -1)]   # high to low
def divide_linear(cs, r):  # synthetic division by (y - r), assert remainder 0
    out = []; acc = 0
    for c in cs:
        acc = acc * r + c; out.append(acc)
    assert out[-1] == 0; return out[:-1]
M = 3**300
cub = [1, 2, 3, 3]; dcub = [3, 4, 3]; al = 1
for _ in range(12): al = (al - pev(cub, al) * pow(pev(dcub, al), -1, M)) % M
m0, m1, k = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
primes = list(sp.primerange(5, 400))
mp.mp.dps = 50
for m in range(m0, m1 + 1):
    cs = coeffs(m, k)
    assert cs[-1] == 0
    h = divide_linear(cs[:-1] + [], 0) if False else cs[:-1]   # divide by y (constant term 0)
    h = divide_linear(h, 1)
    assert pev(h, 1) != 0 and h[-1] != 0                          # (y-1) simple, y simple
    n = len(h) - 1
    H = sp.Poly(h, y)
    poss = set(range(n + 1)); used = []
    for p in primes:
        if h[0] % p == 0: continue
        Hp = sp.Poly(h, y, modulus=p)
        if sp.degree(sp.gcd(Hp, Hp.diff()), y) > 0: continue
        s = {0}
        for f, e in Hp.factor_list()[1]:
            d = sp.degree(f, y) * e; s |= {t + d for t in s}
        poss &= s; used.append(p)
        if poss == {0, n}: break
    irr = poss == {0, n}
    # exact bracket of the real root near -3/4
    lo, hi = Fr(-9, 10), Fr(-3, 4)
    slo, shi = pev(h, lo) > 0, pev(h, hi) > 0
    assert slo != shi and pev(h, hi) != 0
    for _ in range(140):
        mid = (lo + hi) / 2
        if (pev(h, mid) > 0) == slo: lo = mid
        else: hi = mid
    up = mp.sqrt(-mp.mpf(lo.numerator) / lo.denominator) - mp.sqrt(3) / 2
    # Hensel at the Newton lift of alpha
    dh = [c * (n - i) for i, c in enumerate(h[:-1])]
    a = al
    for _ in range(10):
        fa, da = pev(h, a), pev(dh, a); vd = v3(da)
        a = (a - (fa // 3**vd) * pow(da // 3**vd, -1, M)) % M
    vf, vd = v3(pev(h, a)), v3(pev(dh, a))
    print(f"m={m:>2} k={k} deg h={n:>3} irreducible={irr} (primes {used}) |s|-sqrt3/2 <= {mp.nstr(up, 6)}  "
          f"Hensel v3 h={vf} v3 h'={vd} ok={vf > 2*vd} a mod 27={a % 27}", flush=True)
