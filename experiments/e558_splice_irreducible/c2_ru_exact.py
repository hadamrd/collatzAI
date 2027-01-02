"""phd_C2: exact exclusion of the root-of-unity quadratics (zeta = z^2/3 a root of unity) as factors of h_m, all m.
 y^2+3, y^2+3y+3, y^2-3y+3: rho(z) = -C(z)/(z^3 B(z)) has norm N(rho) != 1 (exact), so |rho| != 1 = |zeta^m|: never a factor.
 y^2-3: h_m(sqrt3) = Q_m'(sqrt3)/(2 sqrt3) and Q_m'(sqrt3) = 3^(m+1) [ (2m+3) B(sqrt3) + sqrt3 B'(sqrt3) + 4*3^15 ]; both
 Q(sqrt3)-coordinates are affine in m with nonzero slope and cannot vanish simultaneously (exact)."""
import sympy as sp
y, m = sp.symbols('y m')
E = sp.expand(-(y - 1) * (y**3 + 2*y**2 + 3*y + 3))
B = sp.expand(y**14 * (y**2 - 3) * E - 3**15 * (y + 4)); C = 3**16 * (4*y + 3)
for g in (y**2 + 3, y**2 + 3*y + 3, y**2 - 3*y + 3):
    # norm of rho = prod over roots; compute via resultants: N(num)/N(den)
    Nnum = sp.resultant(g, -C, y); Nden = sp.resultant(g, sp.expand(y**3 * B), y)
    print(f"g={g}: N(rho) = {sp.Rational(Nnum, Nden)} ; equals 1? {sp.Rational(Nnum, Nden) == 1}")
s3 = sp.sqrt(3)
Bs = sp.expand(B.subs(y, s3)); Bd = sp.expand(sp.diff(B, y).subs(y, s3))
br = sp.expand((2*m + 3) * Bs + s3 * Bd + 4 * 3**15)
rat = br.subs(s3, 0) if False else sp.expand(br).as_independent(s3)[0]
irr = sp.expand((br - rat) / s3)
print("bracket rational part:", rat, "; sqrt3 part:", irr)
sol = sp.solve([rat, irr], m)
print("simultaneous zero in m:", sol)
