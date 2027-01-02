"""Shared exact tools: word polynomials (integer coeff lists, high->low), v3, Z_3 root tree, mod-p degree sets."""
from fractions import Fraction as Fr
import sympy as sp
y = sp.symbols('y')
def Wc(u):
    T = sum(u); S = 0; d = {}
    for i, a in enumerate(u):
        S += a; d[T - S] = d.get(T - S, 0) + 3**i
    return d
def Dcoeffs(u, v):
    assert len(u) == len(v) and sum(u) == sum(v)
    a, b = Wc(u), Wc(v); n = max(list(a) + list(b))
    cs = [a.get(e, 0) - b.get(e, 0) for e in range(n, -1, -1)]
    while cs and cs[0] == 0: cs.pop(0)
    return cs
def v3(n):
    if n == 0: return 10**9
    k = 0
    while n % 3 == 0: n //= 3; k += 1
    return k
def pev(cs, a):
    r = 0
    for c in cs: r = r * a + c
    return r
def deriv(cs):
    n = len(cs) - 1; return [c * (n - i) for i, c in enumerate(cs[:-1])]
def classify(cs, r, mod0=3, cap=200000, K=400):
    """Complete residue tree for Z_3 roots of cs in the class r mod mod0 (mod0 a power of 3).
    Returns (status, certified list of residues a (each a Hensel-certified root class: v3 f(a) > 2 v3 f'(a)), depth).
    status 'done' = tree exhausted: every Z_3 root in the class r + mod0 Z_3 is in a certified ball."""
    dcs = deriv(cs)
    j0 = v3(mod0)
    frontier = [r] if v3(pev(cs, r)) >= j0 else []
    cert = []
    for j in range(j0, K):
        nf = []
        for a in frontier:
            fa = pev(cs, a); da = pev(dcs, a)
            if fa == 0 or (da != 0 and v3(fa) > 2 * v3(da)): cert.append((a, j)); continue
            for t in range(3):
                b = a + t * 3**j
                if v3(pev(cs, b)) >= j + 1: nf.append(b)
        frontier = nf
        if not frontier: return ('done', cert, j)
        if len(frontier) > cap: return ('cap', cert, j)
    return ('K', cert, K)
def newton_root(cs, a, prec=400):
    """Hensel/Newton lift of a certified approx root a to precision 3^prec (integer)."""
    M = 3**prec; dcs = deriv(cs)
    for _ in range(12):
        fa, da = pev(cs, a), pev(dcs, a); vd = v3(da)
        assert v3(fa) > 2 * vd
        a = (a - (fa // 3**vd) * pow(da // 3**vd, -1, 3**(prec + vd))) % M
    return a
def degset_irreducible(cs, primes=None, var=y, maxp=600):
    """Rigorous irreducibility over Q via mod-p factor degree sets (p not dividing lc, squarefree mod p).
    Returns (bool, primes used). Requires content 1 for the claim 'irreducible over Z'; over Q it is enough."""
    n = len(cs) - 1
    poss = set(range(n + 1)); used = []
    for p in (primes or sp.primerange(2, maxp)):
        if cs[0] % p == 0: continue
        Hp = sp.Poly(cs, var, modulus=p)
        if sp.degree(sp.gcd(Hp, Hp.diff()), var) > 0: continue
        s = {0}
        for f, e in Hp.factor_list()[1]:
            d = sp.degree(f, var) * e; s |= {t + d for t in s}
        poss &= s; used.append(p)
        if poss == {0, n}: return True, used
    return False, used
def divide_linear(cs, r):
    out = []; acc = 0
    for c in cs:
        acc = acc * r + c; out.append(acc)
    assert out[-1] == 0; return out[:-1]
def strip_trivial(cs):
    """remove factors y and (y-1) (all multiplicities). returns (h, a, j)"""
    a = 0
    while cs[-1] == 0: cs = cs[:-1]; a += 1
    j = 0
    while pev(cs, 1) == 0: cs = divide_linear(cs, 1); j += 1
    return cs, a, j
def compose_cube(cs):
    """h(y) -> h(x^3) coefficient list"""
    out = []
    for i, c in enumerate(cs):
        out.append(c)
        if i < len(cs) - 1: out += [0, 0]
    return out
def bisect_real(cs, lo, hi, steps=140):
    lo, hi = Fr(lo), Fr(hi)
    slo = pev(cs, lo) > 0; shi = pev(cs, hi) > 0
    assert slo != shi and pev(cs, lo) != 0 and pev(cs, hi) != 0
    for _ in range(steps):
        mid = (lo + hi) / 2
        vm = pev(cs, mid)
        if vm == 0: return mid, mid
        if (vm > 0) == slo: lo = mid
        else: hi = mid
    return lo, hi
