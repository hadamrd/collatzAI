"""phd_C2 wrong variants / controls.
 W1: tilde h = (y-4) h_m. Same polygon shape except a third unit root (4 = 1 mod 3); coprime long segment still holds,
     but the unit root 4 lies in the small factor y - 4 for EVERY m: the theorem must fail, and the proof step that
     breaks is 'B(z) != 0' (tilde B = (y-4)B and tilde C = (y-4)C share the integral root 4). Check: gcd(B, C) = 1 for the
     real family, = y - 4 for the variant.
 W2: unstripped P_m = y(y-1)h_m: the Hensel root 1 = 1 mod 3 sits in the factor y - 1 (the e556 trap); the relation
     Q_m(z) = 0 does not hold at z = 1 (Q_m(1) != 0), so the height step does not apply; polygon of P has 3 unit roots.
 W3: m = 1, 2, 4 mod 6: long segment gcd > 1, the polygon step does not certify (method limit, not a counterexample).
 Also: independent sympy factor_list irreducibility for m = 3, 5, 9, 11 (not mod-p)."""
import sympy as sp
from math import gcd
from c2_proof_checks_lib import hcoef, hull, coeffs
y = sp.symbols('y')
E = sp.expand(-(y - 1) * (y**3 + 2*y**2 + 3*y + 3))
B = sp.expand(y**14 * (y**2 - 3) * E - 3**15 * (y + 4)); C = 3**16 * (4*y + 3)
print("gcd(B, C) real family:", sp.gcd(B, C), "; variant:", sp.gcd(sp.expand((y - 4) * B), sp.expand((y - 4) * C)))
for m in (3, 5, 9):
    ht = sp.Poly(sp.expand((y - 4) * sp.Poly(hcoef(m), y).as_expr()), y).all_coeffs()
    segs = hull([int(c) for c in ht][::-1])
    fl = sp.factor_list(sp.Poly(ht, y))[1]
    print(f"W1 m={m}: polygon {segs}; factor degrees {[sp.degree(f, y) for f, e in fl]}; unit root 4 in small factor y-4:",
          any(sp.expand(f.as_expr() - (y - 4)) == 0 for f, e in fl))
for m in (3, 5):
    P = coeffs(m, 12); segs = hull(P[::-1])
    Qm = sp.expand(y**(2*m + 3) * B + 3**m * C)
    print(f"W2 m={m}: polygon of P {segs}; Q_m(1) = {Qm.subs(y, 1)} (nonzero => 1 is not a root of the relation)")
print("W3 gcd(2m+16, m+14) for m=1..12:", [(m, gcd(2*m + 16, m + 14)) for m in range(1, 13)])
for m in (3, 5, 9, 11):
    fl = sp.factor_list(sp.Poly(hcoef(m), y))[1]
    print(f"factor_list m={m}: degrees {[(sp.degree(f, y), e) for f, e in fl]}")
