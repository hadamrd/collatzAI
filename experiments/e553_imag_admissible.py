"""e553: admissible sharpness of the imaginary-axis radius sqrt3/2 (drafts_imaginary_radius, Homework IV.6).
Reduction (PROVED, one line): an irreducible f in Q[x] with a root iy (y > 0) also has the root -iy = conj, so f(-x) and
f(x) share a root, f(-x) = +-f(x), and irreducible => f = h(x^2) is even. An admissible g (root of f in Z_3, g = 2 mod 3)
exists iff f has a root = 2 mod 3 in Z_3.
Scan: all pruned pairs (equal L, T; first letters differ; last letters differ; unordered) with T <= TB; numpy roots;
pairs with a root of |Re| < 1e-7 and 0 < |s| < 1.2 are factored over Z (sympy); every irreducible even factor with an
imaginary root is tested for a Z_3-root = 2 mod 3, rigorously by Hensel: some a mod 3^k with a = 2 mod 3 and
v3(f(a)) > 2 v3(f'(a)).  Report: min imaginary-root modulus over all factors, and over admissible factors.
Wrong variant / control: the doubled family-B factor (root modulus 0.86604..., e546) must come out NOT admissible.
Usage: python e553_imag_admissible.py TB
"""
import sys, math
import numpy as np
import sympy as sp
TB = int(sys.argv[1]) if len(sys.argv) > 1 else 11
x = sp.symbols('x')
def comps(T):
    for msk in range(1 << (T - 1)):
        w, c = [], 1
        for i in range(T - 1):
            if msk >> i & 1: w.append(c); c = 1
            else: c += 1
        w.append(c); yield tuple(w)
def v3(n):
    if n == 0: return 99
    k = 0
    while n % 3 == 0: n //= 3; k += 1
    return k
def admissible(coeffs):                       # coeffs descending ints; Hensel-certified Z_3 root = 2 mod 3
    f = lambda a: sum(c * a**(len(coeffs) - 1 - i) for i, c in enumerate(coeffs))
    df = lambda a: sum(c * (len(coeffs) - 1 - i) * a**(len(coeffs) - 2 - i) for i, c in enumerate(coeffs[:-1]))
    cand = [2]
    for k in range(1, 14):
        M = 3**k
        for a in cand:
            if v3(f(a)) > 2 * v3(df(a)) and df(a) != 0: return True
        cand = [a + j * M for a in cand for j in range(3) if f(a + j * M) % (M * 3) == 0]
        if not cand: return False
    return None                                   # undecided
seen = {}
for T in range(3, TB + 1):
    byL = {}
    for w in comps(T): byL.setdefault(len(w), []).append(w)
    for L, ws in byL.items():
        for i in range(len(ws)):
            for j in range(i + 1, len(ws)):
                u, v = ws[i], ws[j]
                if u[0] == v[0] or u[-1] == v[-1]: continue
                c = [0] * (T + 1)
                for w, sg in ((u, 1), (v, -1)):
                    S = 0
                    for k, a in enumerate(w): S += a; c[T - S] += sg * 3**k
                p = np.trim_zeros(np.array(c[::-1], dtype=float), 'f')
                r = np.roots(p)
                if not any(abs(z.real) < 1e-7 and 1e-6 < abs(z) < 1.2 for z in r): continue
                for g, e in sp.Poly(c[::-1], x).factor_list()[1]:
                    co = [int(a) for a in g.all_coeffs()]
                    if co[0] < 0: co = [-a for a in co]
                    key = tuple(co)
                    if key in seen or len(co) < 3: continue
                    if any(co[k] for k in range(1, len(co), 2)): continue            # not even
                    ys = [abs(z) for z in np.roots(co) if abs(z.real) < 1e-9]
                    if not ys: continue
                    seen[key] = (min(ys), admissible(co), (u, v))
allf = sorted(seen.items(), key=lambda t: t[1][0])
print(f"T <= {TB}: {len(allf)} distinct even irreducible factors with an imaginary root")
for key, (y, adm, pr) in allf[:10]:
    print(f"   |s| = {y:.6f}  admissible: {adm}  factor {sp.factor(sp.Poly(key, x).as_expr())}  from {pr}")
adm = [t for t in allf if t[1][1]]
und = [t for t in allf if t[1][1] is None]
print(f"least imaginary modulus, all factors: {allf[0][1][0]:.6f}; admissible factors: "
      f"{adm[0][1][0] if adm else float('nan'):.6f} ({len(adm)} admissible, {len(und)} undecided)")
for key, (y, a_, pr) in adm[:6]:
    print(f"   admissible: |s| = {y:.6f}  {sp.factor(sp.Poly(key, x).as_expr())}  from {pr}")
# control: the doubled family-B pair (6,4,2,2)|(2,2,4,6) (letter scaling of (3,2,1,1)|(1,1,2,3), e546) carries the
# factor x^8 + 4x^6 + 3x^4 + 12x^2 + 9 (imaginary root 0.880372), which must be NOT admissible; a wrong admissibility
# test that only checks f(2) = 0 mod 3 must disagree somewhere (non-vacuity of the Hensel step)
cu, cv, T = (6, 4, 2, 2), (2, 2, 4, 6), 14
c = [0] * (T + 1)
for w, sg in ((cu, 1), (cv, -1)):
    S = 0
    for k, a in enumerate(w): S += a; c[T - S] += sg * 3**k
F = sp.Poly(x**8 + 4*x**6 + 3*x**4 + 12*x**2 + 9, x)
assert sp.Poly(c[::-1], x).rem(F).is_zero and admissible([1, 0, 4, 0, 3, 0, 12, 0, 9]) is False
naive = lambda co: sum(cc * 2**(len(co) - 1 - i) for i, cc in enumerate(co)) % 3 == 0
dis = sum(1 for key in seen if naive(list(key)) != bool(seen[key][1]))
print(f"control: doubled family-B factor divides D and is not admissible: OK; naive mod-3 test disagrees on {dis} factors")
