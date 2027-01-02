"""Independent check (no reduction through P, no Capelli): factor D_{U,V}(x) for the tripled spliced words directly with
sympy factor_list; find the factor with a root on the ray pi/3 (numpy + mpmath polish); complete Z_3 tree of THAT factor on
class 2 mod 3 (x-level). Also the 5-scaled variant (rays pi/5, 3pi/5) as a bonus, via direct mod-p degree sets."""
import sympy as sp, numpy as np, mpmath as mp
from lib import *
x = sp.symbols('x')
mp.mp.dps = 50
def words(m, k, sc):
    u2 = (3,) + (2,) * m + (1, 1); v2 = (1, 1) + (2,) * m + (3,)
    U0 = (1, 3) + (1,) * k + u2; V0 = (3, 1) + (1,) * k + v2
    return tuple(sc * a for a in U0), tuple(sc * a for a in V0)
for m in (1, 2, 3, 4):
    U, V = words(m, 0, 3)
    f = sp.Poly(Dcoeffs(U, V), x)
    for fac, e in sp.factor_list(f.as_expr())[1]:
        cs = [int(c) for c in sp.Poly(fac, x).all_coeffs()]
        if len(cs) < 5: continue
        rts = np.roots([float(c) for c in cs])
        ray = [r for r in rts if abs(np.angle(r) - np.pi / 3) < 1e-6]
        if not ray: continue
        z = mp.findroot(lambda t: mp.polyval([mp.mpf(c) for c in cs], t), mp.mpc(ray[0]))
        st, cert, j = classify(cs, 2, 3)
        print(f"tripled m={m}: factor deg {len(cs)-1} (of deg D {f.degree()}), ray root |z|={mp.nstr(abs(z), 20)} arg-pi/3={mp.nstr(mp.arg(z) - mp.pi/3, 3)}, "
              f"x-tree class 2 mod 3: {st}, certs mod 27 {[a % 27 for a, _ in cert]}")
print("bonus: 5-scaled words (rays pi/5, 3pi/5, pi), modulus -> (3/4)^(1/5) =", mp.nstr(mp.root(mp.mpf(3)/4, 5), 12))
for m in (2, 3, 4):
    P = Dcoeffs(*words(m, 0, 1)); h, a, j = strip_trivial(P)
    irr_h = degset_irreducible(h)[0]
    F5 = []
    for i, c in enumerate(h):
        F5.append(c)
        if i < len(h) - 1: F5 += [0, 0, 0, 0]
    irr = degset_irreducible(F5)
    st, cert, _ = classify(F5, 2, 3)
    lo, hi = bisect_real(h, Fr(-9, 10), Fr(-3, 4), 200)
    print(f"  m={m}: h irreducible {irr_h}; h(x^5) deg {len(F5)-1} irreducible {irr[0]} (primes {irr[1][:6]}); x-tree class 2 mod 3 {st} certs {len(cert)}; "
          f"|s| - (3/4)^(1/5) = {mp.nstr(mp.root(-mp.mpf(lo.numerator)/lo.denominator, 5) - mp.root(mp.mpf(3)/4, 5), 6)}")
