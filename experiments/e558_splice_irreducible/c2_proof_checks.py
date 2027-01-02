"""phd_C2: exact checks for the 'same factor' theorem (drafts_imaginary_radius §6 CONJ), k = 12.
Claims checked:
 (I)  (y^2-3) h_m = y^(2m+3) B(y) + 3^(m+k+4) (4y+3),  B = y^(k+2)(y^2-3)E(y) - 3^(k+3)(y+4),  E = -(y-1)(y^3+2y^2+3y+3)
 (NP) 3-adic Newton polygon of h_m = segments (len,height) (1,1),(2m+16,m+14),(2,1),(2,0); gcd(2m+16,m+14)=gcd(m+14,12)
 (R)  every complex root of h_m has |y| < R0 (all m >= 0), proved via an exact Sturm count on [R0, oo)
 (H)  explicit m1: small factor (deg <= 5) containing a real root in (-0.76,-0.75) or a 3-adic unit root => m < m1
 (S)  h_m has a real root in (-19/25, -3/4) for all m >= 2 (exact signs at m = 2 + monotonicity)
Usage: python3 c2_proof_checks.py
"""
import math, sys
from math import gcd
from fractions import Fraction as Fr
import sympy as sp
y = sp.symbols('y')
k = 12
def Wc(u):
    T = sum(u); S = 0; d = {}
    for i, a in enumerate(u):
        S += a; d[T - S] = d.get(T - S, 0) + 3**i
    return d
def coeffs(m, k):
    u2 = (3,) + (2,) * m + (1, 1); v2 = (1, 1) + (2,) * m + (3,)
    U = (4, 1, 2) + (1,) * k + u2; V = (1, 5, 1) + (1,) * k + v2
    a, b = Wc(U), Wc(V); n = max(list(a) + list(b))
    return [a.get(e, 0) - b.get(e, 0) for e in range(n, -1, -1)]
def divlin(cs, r):
    out = []; acc = 0
    for c in cs: acc = acc * r + c; out.append(acc)
    assert out[-1] == 0; return out[:-1]
def hcoef(m, k=12):
    cs = coeffs(m, k); assert cs[-1] == 0
    return divlin(divlin(cs, 0), 1)
def v3(n):
    k_ = 0
    while n % 3 == 0: n //= 3; k_ += 1
    return k_
def hull(low):
    pts = [(i, v3(c)) for i, c in enumerate(low) if c != 0]
    H = []
    for p in pts:
        while len(H) >= 2:
            (x1, y1), (x2, y2) = H[-2], H[-1]
            if (y2 - y1) * (p[0] - x1) >= (p[1] - y1) * (x2 - x1): H.pop()
            else: break
        H.append(p)
    return [(H[i+1][0] - H[i][0], H[i][1] - H[i+1][1]) for i in range(len(H) - 1)]
E = sp.expand(-(y - 1) * (y**3 + 2*y**2 + 3*y + 3))
def Bk(k): return sp.expand(y**(k + 2) * (y**2 - 3) * E - 3**(k + 3) * (y + 4))
# (I) identity, several k and m
bad = 0
for kk in (2, 6, 7, 12, 13):
    B = Bk(kk)
    for m in range(1, 41):
        h = sp.Poly(hcoef(m, kk), y)
        lhs = sp.expand((y**2 - 3) * h.as_expr())
        rhs = sp.expand(y**(2*m + 3) * B + 3**(m + kk + 4) * (4*y + 3))
        bad += (lhs != rhs)
print("(I) identity failures (k in 2,6,7,12,13; m=1..40):", bad)
# (NP) Newton polygon, k = 12
badnp = 0; good = []
for m in range(1, 301):
    segs = hull(hcoef(m)[::-1])
    if segs != [(1, 1), (2*m + 16, m + 14), (2, 1), (2, 0)]: badnp += 1; print("NP mismatch", m, segs)
    if gcd(2*m + 16, m + 14) == 1: good.append(m)
    assert gcd(2*m + 16, m + 14) == gcd(m + 14, 12)
print("(NP) polygon mismatches m=1..300:", badnp, "; coprime long segment for m in", good[:12], "... all = 3,5 mod 6:",
      all(m % 6 in (3, 5) for m in good) and all((m in good) for m in range(1, 301) if m % 6 in (3, 5)))
# (R) root bound: r^3 beta(r) - 3^16 (4r+3) > 0 on [R0, oo), with R0^2 >= 3
r = sp.symbols('r')
beta = r**14 * (r**6 - r**5 - 2*r**4 - 3*r**3 - 6*r**2 - 9) - 3**15 * (r + 4)
G = sp.Poly(sp.expand(r**3 * beta - 3**16 * (4*r + 3)), r)
R0 = None
for cand in [Fr(5, 2), Fr(13, 5), Fr(27, 10), Fr(14, 5), Fr(3, 1)]:
    nroots = G.count_roots(sp.Rational(cand.numerator, cand.denominator), None)
    val = G.eval(sp.Rational(cand.numerator, cand.denominator))
    print(f"(R) R0={cand} ({float(cand)}): real roots of r^3 beta - 3^16(4r+3) in [R0,oo): {nroots}, value at R0 > 0: {val > 0}")
    if nroots == 0 and val > 0 and cand**2 >= 3: R0 = cand; break
assert R0 is not None
# numeric cross-check of max root modulus
import numpy as np
mx = 0
for m in (1, 2, 3, 5, 9, 20, 40, 60):
    rts = np.roots([float(c) for c in hcoef(m)]); mx = max(mx, max(abs(rts)))
print("(R) chosen R0 =", R0, "; numeric max |root| over sample m:", round(float(mx), 4))
# (H) explicit m1
R = float(R0)
Cmax = 3**16 * (4*R + 3)
Bmax = R**3 * (R**14 * (R**6 + R**5 + 2*R**4 + 3*R**3 + 6*R**2 + 9) + 3**15 * (R + 4))
H = math.log(max(Cmax, Bmax))
d = 5
m1_unit = d * H / math.log(3); m1_sig = d * H / math.log(3 / 0.76**2)
print(f"(H) H = log max(|C|,|y^3 B|) on |y|<=R0: {H:.4f};  unit-root case m <= {m1_unit:.2f};  sigma case m <= {m1_sig:.2f}")
# (S) real root in (-19/25, -3/4) for all m >= 2
B = sp.Poly(Bk(12), y)
Bq = lambda q: sum(int(c) * q**(B.degree() - i) for i, c in enumerate(B.all_coeffs()))
b34, b76 = Bq(Fr(-3, 4)), Bq(Fr(-19, 25))
lhs2 = (Fr(361, 1875))**2 * (Fr(19, 25))**3 * abs(b76)
print("(S) B(-3/4) < 0:", b34 < 0, "; B(-19/25) < 0:", b76 < 0, "; m=2 domination (19/25)^(2m+3)|B| 3^-m < 3^16/25:", lhs2 < Fr(3**16, 25))
# direct sign check on h for a few m
for m in (2, 3, 5, 9, 11, 30):
    hc = hcoef(m); ev = lambda q: sum(c * q**(len(hc) - 1 - i) for i, c in enumerate(hc))
    assert (ev(Fr(-3, 4)) > 0) != (ev(Fr(-19, 25)) > 0), m
print("(S) direct sign change of h_m on (-19/25,-3/4) for m in 2,3,5,9,11,30: ok")
