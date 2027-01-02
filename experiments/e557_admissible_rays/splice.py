"""e-splice for the pi/3 ray: U = 3*(u1 1^k u2), V = 3*(v1 1^k v2), u2|v2 = family B (3,2^m,1,1)|(1,1,2^m,3).
P = D_{u1 1^k u2, v1 1^k v2} = y^{k+T2} D1 + 3^{L1+k} DB (checked), f(x) = P(x^3) = D_{U,V}(x).
Checks, all exact:
 (0) concatenation identity;
 (i) h = P/(y^a (y-1)^j) irreducible over Q (mod-p degree sets); h has a real root sigma' in (-9/10, -3/4) (sign change),
     and a Hensel-certified Z_3 root alpha' = 8 mod 9 (complete residue tree on class 8 mod 9 also recorded);
     if h is reducible: sympy factor_list and the factor carrying the real root is tested instead.
 (ii) x-level: F = h(x^3): Hensel certificate at a = 2 mod 3 (v3 F(a) > 2 v3 F'(a)), a^3 = alpha' mod high power.
 (iii) F irreducible: Capelli (h irreducible + alpha-free cube test: a prime p = 1 mod 3, p not | lc, h squarefree mod p,
     with a root b mod p that is not a cube) ; optionally also direct mod-p degree sets on F.
 (iv) |s| = |sigma'|^{1/3} on the ray pi/3: exact bisection, |s| - (3/4)^{1/3}.
Usage: python3 splice.py u1 v1 k m0 m1 [direct]   (u1, v1 comma lists)"""
import sys, math
import sympy as sp, mpmath as mp
from lib import *
mp.mp.dps = 60
def cube_cert(h, maxp=3000):
    n = len(h) - 1
    for p in sp.primerange(7, maxp):
        if p % 3 != 1 or h[0] % p == 0: continue
        Hp = sp.Poly(h, y, modulus=p)
        if sp.degree(sp.gcd(Hp, Hp.diff()), y) > 0: continue
        for b in range(p):
            if pev(h, b) % p == 0 and b % p != 0 and pow(b, (p - 1) // 3, p) != 1:
                return (p, b)
    return None
def run(u1, v1, k, m, direct=False):
    u2 = (3,) + (2,) * m + (1, 1); v2 = (1, 1) + (2,) * m + (3,)
    U0 = u1 + (1,) * k + u2; V0 = v1 + (1,) * k + v2
    P = Dcoeffs(U0, V0)
    # (0) identity
    D1 = Dcoeffs(u1, v1); DB = Dcoeffs(u2, v2)
    lhs = sp.Poly(P, y); rhs = sp.Poly(D1, y) * sp.Poly(y**(k + sum(u2)), y) + 3**(len(u1) + k) * sp.Poly(DB, y)
    assert lhs == rhs
    # x-level identity (tripling): D_{3U0,3V0}(x) = P(x^3)
    assert Dcoeffs(tuple(3 * a for a in U0), tuple(3 * a for a in V0)) == compose_cube(P)
    h, a, j = strip_trivial(P)
    irr, used = degset_irreducible(h)
    fac = h
    if not irr:
        fl = sp.factor_list(sp.Poly(h, y).as_expr())[1]
        cand = []
        for f, e in fl:
            fc = [int(c) for c in sp.Poly(f, y).all_coeffs()]
            if len(fc) > 2 and (pev(fc, Fr(-9, 10)) > 0) != (pev(fc, Fr(-3, 4)) > 0): cand.append(fc)
        fac = cand[0]
        irr2, used = degset_irreducible(fac)
        assert irr2
    n = len(fac) - 1
    # real root
    lo, hi = bisect_real(fac, Fr(-9, 10), Fr(-3, 4), 160)
    s_lo = mp.cbrt(-mp.mpf(hi.numerator) / hi.denominator); s_hi = mp.cbrt(-mp.mpf(lo.numerator) / lo.denominator)
    gap = s_hi - mp.cbrt(mp.mpf(3) / 4); gap_lo = s_lo - mp.cbrt(mp.mpf(3) / 4)
    # 3-adic
    st8, c8, dep = classify(fac, 8, 9)
    adm_y = bool(c8)
    xcert = None; cc = None; v_alpha = None
    if adm_y:
        al = newton_root(fac, c8[0][0], 300)
        assert al % 9 == 8
        # cube root of al mod 3^300: x = 2 mod 3, x^3 = al. Newton on x^3 - al.
        M = 3**300; xx = 2
        for _ in range(12):
            # derivative 3x^2 has v3 = 1; lift via x <- x - (x^3-al)/(3x^2) at precision
            num = (xx**3 - al) % (3**301)
            assert num % 3 == 0
            xx = (xx - (num // 3) * pow(xx * xx, -1, 3**300)) % M
        F = compose_cube(fac); dF = deriv(F)
        for prec in (10, 20, 40, 80):
            aa = xx % 3**prec
            vf, vd = v3(pev(F, aa)), v3(pev(dF, aa))
            if vf > 2 * vd: xcert = (prec, vf, vd, aa % 27); break
        cc = cube_cert(fac) if fac is h or irr or True else None
    dirF = None
    if direct:
        dirF = degset_irreducible(compose_cube(fac))
    print(f"u1={u1} v1={v1} k={k} m={m}: L={len(U0)} T(3U)={3*sum(U0)} deg P={len(P)-1} strip y^{a} (y-1)^{j}; "
          f"h irreducible={irr}; factor deg {n} (primes {used[:6]}); class 8 mod 9: {st8} certs={[(c % 81, d) for c, d in c8]}; "
          f"x-Hensel={xcert}; cube-cert={cc}; deg F={3*n}" + (f" directF={dirF}" if direct else "") +
          f"; |s|-(3/4)^(1/3) in [{mp.nstr(gap_lo, 6)}, {mp.nstr(gap, 6)}]", flush=True)
    return dict(irr=irr, adm=adm_y, st8=st8, xcert=xcert, cc=cc, gap=gap, n=n)
if __name__ == "__main__":
    u1 = tuple(int(t) for t in sys.argv[1].split(',')); v1 = tuple(int(t) for t in sys.argv[2].split(','))
    k = int(sys.argv[3]); m0, m1 = int(sys.argv[4]), int(sys.argv[5]); direct = len(sys.argv) > 6
    for m in range(m0, m1 + 1): run(u1, v1, k, m, direct)
