"""pi/3-ray admissible sharpness by splicing (front pair (1,3)|(3,1), D1 = y(y-1)(y+1), Hensel root y = -1, c = 0).
U_m = 3*((1,3) 1^k (3,2^m,1,1)), V_m = 3*((3,1) 1^k (1,1,2^m,3)).  P_m = y^{k+2m+6}(y^2-1) + 3^{2+k} D_B.
Per (m, k), all exact:
 A. D_B(-1) = 3^{m+1} - 3; v3 P(-1) = 3+k; P'(-1) unit (paper Hensel certificate).
 B. independent: words -> D_{U,V}(x) directly; xi = cube root of alpha' (xi = 2 mod 3) to 3^250; v3 D_{U,V}(xi) >= 240;
    v3(xi + 1) = 2 + k (shell).
 C. factor h carrying the real root in (-9/10,-3/4) (irreducible via degree sets; else factor_list), contains alpha'
    (h(alpha') = 0 mod 3^240 and Hensel-certified in class 8 mod 9).
 D. F = h(x^3) irreducible: Capelli cube certificate (p = 1 mod 3, root b of h mod p non-cube); for m <= MD also direct
    degree sets on F.
 E. mpmath: F has a root at |s| e^{i pi/3} (polished, residual), |s| from exact bisection; |s| - (3/4)^(1/3).
Usage: python3 main.py k m0 m1 MD"""
import sys
import sympy as sp, mpmath as mp
from lib import *
from splice import cube_cert
mp.mp.dps = 80
k, m0, m1, MD = map(int, sys.argv[1:5])
PR = 250; M = 3**PR
rho3 = mp.cbrt(mp.mpf(3) / 4)
prev = None
for m in range(m0, m1 + 1):
    u2 = (3,) + (2,) * m + (1, 1); v2 = (1, 1) + (2,) * m + (3,)
    U0 = (1, 3) + (1,) * k + u2; V0 = (3, 1) + (1,) * k + v2
    U = tuple(3 * a for a in U0); V = tuple(3 * a for a in V0)
    assert len(U) == len(V) and sum(U) == sum(V) and U != V
    P = Dcoeffs(U0, V0); DB = Dcoeffs(u2, v2)
    assert pev(DB, -1) == 3**(m + 1) - 3
    assert v3(pev(P, -1)) == 3 + k and v3(pev(deriv(P), -1)) == 0
    al = newton_root(P, -1 % 3**(3 + k + 1), PR)
    assert al % 9 == 8 and v3(al + 1) == 3 + k
    xi = 2
    for _ in range(12):
        num = (xi**3 - al) % 3**(PR + 1); xi = (xi - (num // 3) * pow(xi * xi, -1, M)) % M
    assert (xi**3 - al) % 3**(PR - 2) == 0 and xi % 3 == 2
    Dx = Dcoeffs(U, V)
    assert Dx == compose_cube(P)
    vD = v3(pev(Dx, xi) % 3**(PR - 5))
    shell = v3(xi + 1)
    h, a, j = strip_trivial(P)
    irr, used = degset_irreducible(h)
    fac = h; note = "h=P/(y^%d(y-1)^%d) irreducible" % (a, j)
    if not irr:
        fl = sp.factor_list(sp.Poly(h, y).as_expr())[1]
        cand = [[int(c) for c in sp.Poly(f, y).all_coeffs()] for f, e in fl]
        cand = [c for c in cand if len(c) > 2 and (pev(c, Fr(-9, 10)) > 0) != (pev(c, Fr(-3, 4)) > 0)]
        assert len(cand) == 1
        fac = cand[0]; ok, used = degset_irreducible(fac); assert ok
        others = [sp.Poly(f, y).as_expr() for f, e in fl if [int(c) for c in sp.Poly(f, y).all_coeffs()] != fac]
        note = f"h splits; other factors {others}"
    n = len(fac) - 1
    assert pev(fac, al) % 3**(PR - 10) == 0          # alpha' on the same factor
    st8, c8, _ = classify(fac, 8, 9); assert c8
    cc = cube_cert(fac); assert cc
    dF = degset_irreducible(compose_cube(fac))[0] if m <= MD else None
    # x-level Hensel on F at xi mod 3^20
    F = compose_cube(fac); aa = xi % 3**20
    xh = (v3(pev(F, aa)), v3(pev(deriv(F), aa))); assert xh[0] > 2 * xh[1]
    lo, hi = bisect_real(fac, Fr(-9, 10), Fr(-3, 4), 200)
    slo = mp.cbrt(-mp.mpf(hi.numerator) / hi.denominator); shi = mp.cbrt(-mp.mpf(lo.numerator) / lo.denominator)
    gap = shi - rho3
    # mpmath polish of root of F near |s| e^{i pi/3}
    z = mp.polyroots if False else None
    z0 = slo * mp.expj(mp.pi / 3)
    Fm = [mp.mpf(c) for c in F]
    z1 = mp.findroot(lambda t: mp.polyval(Fm, t), z0)
    ang = mp.arg(z1) - mp.pi / 3
    print(f"k={k} m={m:>2}: |U|={len(U)} T={sum(U)} deg P={len(P)-1} deg h={n} deg F={3*n} [{note}; primes {used[:5]}] "
          f"shell v3(g+1)={shell} v3 D(xi)>={vD} xHensel v3F={xh[0]} v3F'={xh[1]} cube-cert(p,b)={cc} directF={dF} "
          f"|s|-rho3={mp.nstr(gap, 8)} (bracket width {mp.nstr(shi - slo, 2)}) ratio={mp.nstr(gap / prev, 5) if prev else '-'} "
          f"root-check |arg-pi/3|={mp.nstr(abs(ang), 3)} ||z|-|s||={mp.nstr(abs(abs(z1) - slo), 3)}", flush=True)
    prev = gap
