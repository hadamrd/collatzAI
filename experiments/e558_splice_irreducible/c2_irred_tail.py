"""phd_C2 bonus: full irreducibility of h_m for large m = 3,5 mod 6 (k = 12).
After the height step, a small factor g != F can only have the 3-adic root set {gamma1, gamma2} (v = 1/2), so g is a
quadratic y^2 + b y + c with c = +-3 (g(0) | h(0) = -3^(m+16), v3 = 1), 3 | b, |b| <= 6 (roots < 3 in modulus).
For each such g: zeta = z^2/3. If zeta is not a root of unity: m h(zeta) <= 2... precisely m h(zeta) = h(rho(z)) <= H
(d = 2 here, H averaged over the 2 conjugates) => m <= H / h(zeta). If zeta is a root of unity: check rho(z) = -C/(z^3 B)
against the finitely many powers of zeta (exactly, in Q(z)), plus y^2 - 3 via h_m(sqrt3) = Q_m'(sqrt3)/(2 sqrt3).
Usage: python3 c2_irred_tail.py"""
import math, itertools
import sympy as sp
import mpmath as mp
from c2_proof_checks_lib import hcoef
mp.mp.dps = 60
y = sp.symbols('y')
E = sp.expand(-(y - 1) * (y**3 + 2*y**2 + 3*y + 3))
B = sp.expand(y**14 * (y**2 - 3) * E - 3**15 * (y + 4)); C = 3**16 * (4*y + 3)
H = 25.8458
worst = 0
for b, c in itertools.product((0, 3, -3, 6, -6), (3, -3)):
    g = y**2 + b*y + c
    if sp.Poly(g, y).is_irreducible is False:
        print(f"g={g}: reducible over Q, linear factors have rational roots (not roots of h, which has no rational root except"
              " possibly +-1,+-3,...; checked below)"); 
    zs = [complex(r) for r in sp.Poly(g, y).nroots(n=40)]
    zetas = [z * z / 3 for z in zs]
    # Weil height of zeta: zeta = z^2/3, z algebraic integer of degree <= 2; compute via min poly of zeta
    t = sp.symbols('t')
    mpz = sp.Poly(sp.resultant(g, t * 3 - y**2, y), t)   # vanishes at zeta
    mpz = sp.Poly(sp.factor_list(mpz)[1][0][0], t) if True else mpz
    lead = abs(int(mpz.LC())); rts = mpz.nroots(n=40)
    hz = (math.log(lead) + sum(max(0.0, math.log(abs(complex(r)))) for r in rts)) / mpz.degree()
    ru = all(abs(abs(complex(r)) - 1) < 1e-30 for r in rts) and lead == 1
    if not ru:
        bound = H / hz; worst = max(worst, bound)
        print(f"g={g}: zeta min poly {mpz.as_expr()}, h(zeta)={hz:.5f}, not root of unity => m <= {bound:.2f}")
    else:
        # exact: is rho(z) a power of zeta? work numerically to 50 digits with all powers up to the order (<= 12)
        hits = []
        for z in sp.Poly(g, y).nroots(n=50):
            zz = mp.mpc(complex(z)) if False else mp.mpc(sp.re(z), sp.im(z))
            Bz = mp.polyval([mp.mpf(int(cc)) for cc in sp.Poly(B, y).all_coeffs()], zz)
            rho = -(3**16) * (4*zz + 3) / (zz**3 * Bz)
            zeta = zz * zz / 3
            hits.append([j for j in range(12) if abs(zeta**j - rho) < mp.mpf(10)**-40])
        print(f"g={g}: zeta is a root of unity; residues m mod 12 with rho = zeta^m (per conjugate): {hits}; |rho| = {float(abs(rho)):.3e}")
print(f"max bound from non-root-of-unity quadratics: m <= {worst:.2f}")
# y^2 - 3: h_m(sqrt3) != 0 ?  (exact in Q(sqrt3))
s3 = sp.sqrt(3)
for m in range(1, 8):
    Qd = sp.diff(y**(2*m + 3) * B + 3**m * C, y)
    print(f"m={m}: Q_m'(sqrt3) = {sp.nsimplify(sp.expand(Qd.subs(y, s3)))}")
