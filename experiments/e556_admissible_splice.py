"""e556: admissible sharpness of sqrt3/2 on the imaginary axis by splicing (drafts_imaginary_radius §6).
Concatenation identity (PROVED, one line): W_{uu'}(x) = x^{T'} W_u(x) + 3^{L} W_{u'}(x)  (L = len u, T' = total of u').
Splice: u = u1 1^k u2, v = v1 1^k v2 with (u1, v1) a pair whose D1 = W_u1 - W_v1 has a Hensel root alpha = 1 mod 3 in Z_3 on a factor other than y, y - 1
(y = 1 is a root of EVERY equal-L pair polynomial, W_u(1) = sum 3^i, and sits in its own factor),
(u2, v2) = family B (3, 2^m, 1, 1) | (1, 1, 2^m, 3) (real root sigma_m -> -3/4 from below). Then
  P(y) = y^{k + T2} D1(y) + 3^{L1 + k} DB(y).
 Complex place: near sigma_m the 3^{L1+k} DB term dominates (|y|^k -> 0), so P has a real root sigma' near sigma_m (IVT, exact
 sign check with rationals). 3-adic place: P(alpha) = 3^{L1+k} DB(alpha), P'(alpha) = alpha^{..} D1'(alpha) + O(3^{L1+k}), so
 Hensel gives a root = alpha once L1 + k > 2 v3(D1'(alpha)).
Doubling x -> x^2 (all letters doubled): f(x) = P(x^2). The irreducible factor h of P carrying sigma' gives h(x^2), which is
irreducible when h has a simple negative real root (a real factor k(x) of h(x^2) = c k(x) k(-x) would contain both +-i r).
Its roots: +-i sqrt|sigma'| (modulus -> sqrt3/2) and +-sqrt(alpha'), one of which = 2 mod 3 (Hensel: f' = 2x h'(x^2)).
So admissibility of the doubled factor <=> h has a Hensel root = 1 mod 3. THIS is checked exactly by factoring P over Z.
Wrong variant: with k = 0 (no padding) or with a D1 lacking a root = 1 mod 3, the factor must fail the test.
Usage: python e556_admissible_splice.py
"""
import sys
from fractions import Fraction as Fr
import sympy as sp
y = sp.symbols('y')
def W(u):
    T = sum(u); S = 0; p = 0
    for i, a in enumerate(u):
        S += a; p += 3**i * y**(T - S)
    return sp.expand(p)
def v3(n):
    if n == 0: return 99
    k = 0
    while n % 3 == 0: n //= 3; k += 1
    return k
def hensel_roots(poly, res, K=30):
    """residues r mod 3 (r in res) such that some a = r mod 3^j has v3(f(a)) > 2 v3(f'(a)): certified Z_3 root."""
    c = sp.Poly(poly, y).all_coeffs(); dc = sp.Poly(sp.diff(poly, y), y).all_coeffs()
    ev = lambda cs, a: sum(int(ci) * a**(len(cs) - 1 - i) for i, ci in enumerate(cs))
    out = set()
    for r in res:
        frontier = [r]
        for j in range(1, K):
            nf = []
            for a in frontier:
                fa, da = ev(c, a), ev(dc, a)
                if fa == 0 or (da != 0 and v3(fa) > 2 * v3(da)): out.add(r); nf = []; break
                if v3(fa) >= j: nf += [a + t * 3**j for t in range(3)]
            if r in out or not nf: break
            frontier = nf[:2000]
    return out
def comps(T):
    for msk in range(1 << (T - 1)):
        w, c = [], 1
        for i in range(T - 1):
            if msk >> i & 1: w.append(c); c = 1
            else: c += 1
        w.append(c); yield tuple(w)
# 1) find the smallest ingredient (u1, v1): equal L, T, first and last letters differ, D1 has Hensel root = 1 mod 3
ing = None
for T in range(3, 11):
    byL = {}
    for u in comps(T): byL.setdefault(len(u), []).append(u)
    for L, ws in byL.items():
        for i in range(len(ws)):
            for j in range(i + 1, len(ws)):
                u, v = ws[i], ws[j]
                if u[0] == v[0] or u[-1] == v[-1]: continue
                D = sp.expand(W(u) - W(v))
                if D == 0: continue
                Dr = sp.factor_list(D)[1]
                core = sp.Integer(1)
                for f, e in Dr:
                    if sp.degree(f, y) >= 1 and f not in (y, y - 1): core *= f**e
                if sp.degree(core, y) >= 1 and 1 in hensel_roots(sp.expand(core), [1]): ing = (u, v, D); break
            if ing: break
        if ing: break
    if ing: break
u1, v1, D1 = ing
print("ingredient", u1, v1, "D1 =", sp.factor(D1))
def real_root_near(P, lo, hi, steps=4000):
    """exact sign change of P on a rational grid in [lo, hi]; returns bracket or None."""
    f = sp.lambdify(y, P, 'math')
    Pp = sp.Poly(P, y)
    ev = lambda q: sum(int(c) * q**(Pp.degree() - i) for i, c in enumerate(Pp.all_coeffs()))
    prev = None
    for t in range(steps + 1):
        q = Fr(lo) + (Fr(hi) - Fr(lo)) * t / steps; s = ev(q)
        if prev is not None and (s > 0) != (prev[1] > 0) and s != 0: return (prev[0], q)
        prev = (q, s)
    return None
print(f"{'m':>2} {'k':>3} {'deg P':>5} {'sigma bracket':>28} {'|x| = sqrt|sigma|':>18} {'factor deg':>10} {'Hensel 1 mod 3':>14}")
for m in range(2, 9):
    u2 = (3,) + (2,) * m + (1, 1); v2 = (1, 1) + (2,) * m + (3,)
    DB = sp.expand(W(u2) - W(v2))
    for k in ([0, 12] if m == 2 else [12]):
        uu = u1 + (1,) * k + u2; vv = v1 + (1,) * k + v2
        P = sp.expand(W(uu) - W(vv))
        assert sp.expand(P - (y**(k + sum(u2)) * D1 + 3**(len(u1) + k) * DB)) == 0   # concatenation identity
        br = real_root_near(P, Fr(-9, 10), Fr(-3, 4), 6000)
        if br is None: print(m, k, "no sign change"); continue
        mid = (br[0] + br[1]) / 2
        facs = sp.factor_list(P)[1]
        h = [f for f, e in facs if real_root_near(f, br[0] - Fr(1, 10**9), br[1] + Fr(1, 10**9), 1)]
        h = h[0]
        ok = 1 in hensel_roots(h, [1])
        print(f"{m:>2} {k:>3} {int(sp.degree(P, y)):>5} [{float(br[0]):.9f},{float(br[1]):.9f}] {float(abs(mid))**0.5:>18.9f} {int(sp.degree(h, y)):>10} {str(ok):>14}")
