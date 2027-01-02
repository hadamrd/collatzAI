"""Generic admissibility check for a letter-tripled pair (3u, 3v): D_{3u,3v}(x) = P(x^3), P = D_{u,v}.
sign = -1: real root of P in (-9/10, -3/4) -> conjugates on the rays +-pi/3; sign = +1: real root in (3/4, 9/10) -> rays +-2pi/3.
Checks: carrying factor h irreducible (mod-p degree sets); Z_3 root tree of h on class 8 mod 9 (rigorous, complete);
Capelli cube certificate for h(x^3); x-level Hensel on F = h(x^3) at the cube root xi = 2 mod 3; |s| - (3/4)^{1/3}."""
import sympy as sp, mpmath as mp
from lib import *
from splice import cube_cert
mp.mp.dps = 60
rho3 = mp.cbrt(mp.mpf(3) / 4)
def check(u, v, sign, directF=False, quiet=False):
    P = Dcoeffs(u, v)
    assert Dcoeffs(tuple(3 * a for a in u), tuple(3 * a for a in v)) == compose_cube(P)
    lo0, hi0 = (Fr(-9, 10), Fr(-3, 4)) if sign < 0 else (Fr(3, 4), Fr(9, 10))
    h, a, j = strip_trivial(P)
    irr, used = degset_irreducible(h); fac = h; note = 'h irreducible'
    if not irr:
        fl = sp.factor_list(sp.Poly(h, y).as_expr())[1]
        cand = [[int(c) for c in sp.Poly(f, y).all_coeffs()] for f, e in fl]
        cand = [c for c in cand if len(c) > 2 and (pev(c, lo0) > 0) != (pev(c, hi0) > 0)]
        assert len(cand) == 1, cand
        fac = cand[0]; ok, used = degset_irreducible(fac); assert ok
        note = 'h split, carrying factor irreducible'
    n = len(fac) - 1
    lo, hi = bisect_real(fac, lo0, hi0, 200)
    # count sign changes check: unique root bracket ok
    st8, c8, dep = classify(fac, 8, 9)
    out = dict(deg=n, note=note, st8=st8, adm=bool(c8))
    if c8:
        al = newton_root(fac, c8[0][0], 200); assert al % 9 == 8
        xi = 2; M = 3**200
        for _ in range(12):
            num = (xi**3 - al) % 3**201; xi = (xi - (num // 3) * pow(xi * xi, -1, M)) % M
        F = compose_cube(fac); aa = xi % 3**20
        xh = (v3(pev(F, aa)), v3(pev(deriv(F), aa))); assert xh[0] > 2 * xh[1]
        out.update(xh=xh, cc=cube_cert(fac), v_al1=v3(al + 1), shell=v3(xi + 1))
        if directF: out['directF'] = degset_irreducible(F)[0]
    else:
        # x-level rigorous: F has no Z_3 root = 2 mod 3
        F = compose_cube(fac)
        out['x_tree_2mod3'] = classify(F, 2, 3)[:2]
    a_, b_ = (hi, lo) if sign < 0 else (lo, hi)
    s_lo = mp.cbrt(abs(mp.mpf(a_.numerator) / a_.denominator)); s_hi = mp.cbrt(abs(mp.mpf(b_.numerator) / b_.denominator))
    out['gap'] = (s_lo - rho3, s_hi - rho3)
    return out
