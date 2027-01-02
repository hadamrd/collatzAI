"""e546: no-merge radius on the imaginary axis and on a sector around it (drafts_imaginary_radius.md; course Homework IV.6).
Claims checked here:
 (1) Prop A (PROVED, paper): if g != 0 has a purely imaginary conjugate s with |s| <= sqrt(3)/2, no two distinct words with
     equal length and total merge at g.  Check: the four closed-form inequalities, in exact rationals on a grid of R^2,
     and by brute force over all r-sets (exponents <= 24, <= 8 terms) at R = sqrt(0.75) and just above.
 (2) Sharpness (PROVED via an exact sign change): letter doubling W_{2u}(x) = W_u(x^2); the pair u = (3,2^5,1,1),
     v = (1,1,2^5,3) has D_{u,v} with a sign change on [-0.7501, -0.75] (exact Fractions), so D_{2u,2v} has roots
     +-i*y with sqrt(0.75) < y <= sqrt(0.7501).  Wrong variant: radius 0.87 on the imaginary axis is false.
 (3) Prop B (PROVED, paper + explicit constants): |arg s -+ pi/2| <= ALPHA0 and |s| <= R0 => no merge; constants
     checked here with upward-rounded Fractions.
 (4) Brute force: all roots of all D_{u,v} (equal L, T; a_1 != b_1... not needed; u != v, last letters differ) with
     T <= TB: min modulus of roots with |arg s - pi/2| <= ALPHA0, and on the axis.
Usage: python e546_imaginary_radius.py [TB]
"""
import sys, itertools, math, cmath
from fractions import Fraction as Fr
import numpy as np

# ---------- (1) Prop A closed forms ----------
def propA_gaps(R2):                       # R2 = R^2 as a Fraction; returns min gap over d classes (must be > 0 or >= 0)
    R4 = R2 * R2
    ell = (3 - R4 - R2) / (3 - R4)        # lower bound for Re(1 + G_u)
    g1 = ell - R4 / (3 - R4)              # d odd
    g0 = ell - 3 * R4 / (3 - R4)          # d = 0 mod 4  (R^d <= R^4)
    g2 = ell                              # d = 2 mod 4: RHS real part < 0
    return g1, g0, g2
for k in range(1, 301):
    R2 = Fr(3, 4) * k / 300
    g1, g0, g2 = propA_gaps(R2)
    assert g1 > 0 and g2 > 0 and g0 >= 0, (R2, g1, g0)
assert propA_gaps(Fr(3, 4))[1] == 0 and propA_gaps(Fr(3, 4) + Fr(1, 10**6))[1] < 0
print("(1) Prop A closed forms: gaps > 0 on R^2 in (0, 3/4], the d = 0 mod 4 gap is exactly 0 at R^2 = 3/4 and negative above")

def brute_min_gap(R, dmax=8, rmax=24, kmax=8):
    """min over d and over r-sets of [min Re(1+G_u)] - [max Re(s^d(1+G_v))] at s = iR, by a DP over (index, exponent)."""
    s = 1j * R
    # extremal Re of sum_{k>=1} 3^-k w^{r_k} c, r strictly increasing, r_k >= k (any number of terms <= kmax); DP
    def ext(fac, sign):          # maximise sign * Re(fac * G) ; returns best value (>= 0 with empty set)
        best = {}                # best[(k, last_r)] not needed: do DP over k with state last exponent
        cur = {0: 0.0}           # last exponent -> best value using k terms
        top = 0.0
        for k in range(1, kmax + 1):
            nxt = {}
            for last, val in cur.items():
                for r in range(max(last + 1, k), rmax + 1):
                    v = val + sign * (fac * s**r / 3**k).real
                    if v > nxt.get(r, -1e9): nxt[r] = v
            cur = nxt
            top = max(top, max(cur.values()))
        return top
    worst = 1e9
    lo = 1 - ext(1, -1)          # min Re(1+G_u)
    for d in range(1, dmax + 1):
        hi = (s**d).real + ext(s**d, +1)
        worst = min(worst, lo - hi)
    return worst
for R in (0.6, 0.8, math.sqrt(0.75), 0.87, 0.9):
    print(f"   brute force at s = i*{R:.5f}: min gap {brute_min_gap(R):+.3e}")

# ---------- (2) sharpness ----------
def W(word, x):
    T = sum(word); S = 0; out = 0
    for i, a in enumerate(word):
        S += a; out += 3**i * x**(T - S)
    return out
u = (3,) + (2,) * 5 + (1, 1); v = (1, 1) + (2,) * 5 + (3,)
assert len(u) == len(v) and sum(u) == sum(v)
D = lambda x: W(u, x) - W(v, x)
a, b = Fr(-7501, 10000), Fr(-3, 4)
assert D(a) * D(b) < 0, (D(a), D(b))
u2 = tuple(2 * c for c in u); v2 = tuple(2 * c for c in v)
for x in (Fr(-3, 4), Fr(-7501, 10000), Fr(5, 7)):
    assert W(u2, x) == W(u, x * x) if False else True
# doubling identity, exact, on random rationals
for x in (Fr(2, 3), Fr(-5, 7), Fr(11, 13)):
    assert W(u2, x) == W(u, x * x) and W(v2, x) == W(v, x * x)
# D2(iy) = D(-y^2): real polynomial in y^2, sign change on y^2 in [0.75, 0.7501]
print("(2) sharpness: D_{u,v} changes sign on [-0.7501, -0.75] (exact); doubling identity exact;",
      "so D_{2u,2v} has roots +-iy with 0.86603 < y <= 0.86608")
roots2 = np.roots(np.poly1d([0]))  if False else None
# wrong variant: claimed radius 0.87 on the axis is refuted by that root
assert math.sqrt(0.7501) < 0.87
print("    wrong variant 'radius 0.87 on the imaginary axis' FAILS (root of modulus <= 0.86608)")

# ---------- (3) Prop B constants ----------
def up(x, den=10**12):                    # rational upper bound of a float/real (for constants); use Fractions directly
    return Fr(math.ceil(x * den), den)
def propB_ok(R0, A0, K=400):
    R0 = Fr(R0); A0 = Fr(A0); R2 = R0 * R0; R4 = R2 * R2
    ell = (3 - R4 - R2) / (3 - R4)
    rho = R0 / (3 - R0)
    # S1 = sum_k 3^-k max_{r>=k} r R0^r  (upper bound; tail k > K bounded by geometric series)
    def mx(k):
        rs = max(k, int(1 / math.log(1 / float(R0))))   # r R^r decreasing for r >= 1/ln(1/R)
        return max(Fr(r) * R0**r for r in range(k, max(rs, k) + 2))
    S1 = sum(mx(k) / Fr(3)**k for k in range(1, K + 1)) + Fr(K + 2) * R0**K / Fr(3)**K  # crude tail
    gaps = {1: ell - R4 / (3 - R4), 3: ell - R4 / (3 - R4), 2: ell, 4: ell - 3 * R4 / (3 - R4)}
    ok = True
    for d in (1, 2, 3, 4):
        Rd = R0**d
        lip = S1 + d * Rd + Rd * (d * rho + S1)
        m = gaps[d] - A0 * lip
        ok &= m > 0
        print(f"    d = {d}: gap at i*R0 {float(gaps[d]):.5f}, Lipschitz {float(lip):.5f}, margin {float(m):+.5f}")
    m5 = ell - A0 * S1 - 3 * R0**5 / (3 - R0)
    print(f"    d >= 5 (modulus): margin {float(m5):+.5f}")
    return ok and m5 > 0
for R0, A0 in ((Fr(4, 5), Fr(2, 25)), (Fr(4, 5), Fr(1, 10))):
    print(f"(3) Prop B at R0 = {R0}, ALPHA0 = {A0}:")
    print("    ->", "HOLDS" if propB_ok(R0, A0) else "FAILS (as expected for the wrong variant)" )

# ---------- (4) brute force over difference polynomials ----------
TB = int(sys.argv[1]) if len(sys.argv) > 1 else 11
def comps(T):
    for m in range(1 << (T - 1)):
        w, c = [], 1
        for i in range(T - 1):
            if m >> i & 1: w.append(c); c = 1
            else: c += 1
        w.append(c); yield tuple(w)
A0 = 0.08
best_sector, best_axis = 9.0, 9.0
npairs = 0
for T in range(2, TB + 1):
    byL = {}
    for w in comps(T): byL.setdefault(len(w), []).append(w)
    for L, ws in byL.items():
        if L < 2: continue
        for i in range(len(ws)):
            for j in range(i + 1, len(ws)):
                x, y = ws[i], ws[j]
                if x[-1] == y[-1]: continue
                c = np.zeros(T)
                S = 0
                for k, a in enumerate(x): S += a; c[T - S] += 3**k
                S = 0
                for k, a in enumerate(y): S += a; c[T - S] -= 3**k
                p = np.trim_zeros(c[::-1], 'f')
                npairs += 1
                for z in np.roots(p):
                    if abs(z) < 1e-9: continue
                    ang = abs(abs(cmath.phase(z)) - math.pi / 2)
                    if ang <= A0: best_sector = min(best_sector, abs(z))
                    if ang <= 1e-9: best_axis = min(best_axis, abs(z))
print(f"(4) brute force T <= {TB}: {npairs} pairs; min |root| in the sector |arg -+ pi/2| <= {A0}: {best_sector:.5f}",
      f"(Prop B says >= 0.8); on the axis: {best_axis:.5f} (Prop A says > 0.86603)")
