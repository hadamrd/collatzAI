"""e548: are irreducible factors of collision polynomials q-Weil polynomials (Frobenius of abelian varieties over F_q)?
Generalized construction W_u^{(q)}(x) = sum_i q^i x^{T - S_{i+1}} (q = 3 is the collision polynomial; q = 5 is the control).
For every pruned pair (equal L, T; first letters differ; last letters differ; unordered) with T <= TB, factor
D = W_u - W_v over Z (sympy), strip x and (x - 1), dedupe irreducible factors, and test: all complex roots have
|z| = sqrt(q) (tolerance 1e-8, then exact self-duality check x^n f(q/x) = +-q^{n/2} f(x) for even n).
Claim to test (from the elliptic-curve dictionary): q = 3 factors are q-Weil much more often than in the q = 5 control.
Usage: python e548_weil_factors.py TB
"""
import sys, math
import numpy as np
import sympy as sp
TB = int(sys.argv[1]) if len(sys.argv) > 1 else 10
x = sp.symbols('x')
def comps(T):
    for msk in range(1 << (T - 1)):
        w, c = [], 1
        for i in range(T - 1):
            if msk >> i & 1: w.append(c); c = 1
            else: c += 1
        w.append(c); yield tuple(w)
def is_weil(f, q):
    c = [int(a) for a in sp.Poly(f, x).all_coeffs()]
    n = len(c) - 1
    if n % 2 or n == 0: return False
    if abs(c[0]) != 1: return False
    r = np.roots(c)
    if np.max(np.abs(np.abs(r) - math.sqrt(q))) > 1e-6: return False
    # exact self-duality: c[n-k] = +- q^{n/2-k} c[k]
    c = c[::-1] if c[0] == 1 else [-a for a in c[::-1]]          # ascending, monic
    return all(c[k] == q ** (n // 2 - k) * c[n - k] for k in range(n + 1))
for q in (3, 5):
    fac = {}                                                      # factor -> number of pairs it divides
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
                        for k, a in enumerate(w): S += a; c[T - S] += sg * q**k
                    f = sp.Poly(c[::-1], x)
                    for g, e in f.factor_list()[1]:
                        ge = g.as_expr()
                        if sp.degree(ge, x) == 0 or ge in (x, x - 1, 1 - x): continue
                        if g.LC() < 0: ge = sp.expand(-ge)
                        fac[ge] = fac.get(ge, 0) + 1
    tot = len(fac); weil = {f: m for f, m in fac.items() if is_weil(f, q)}
    bydeg = {}
    for f in fac: d = sp.degree(f, x); bydeg.setdefault(d, [0, 0])[0] += 1
    for f in weil: bydeg[sp.degree(f, x)][1] += 1
    print(f"q = {q}, T <= {TB}: {tot} distinct irreducible factors, {len(weil)} are {q}-Weil")
    print("   by degree (distinct, Weil):", {d: tuple(v) for d, v in sorted(bydeg.items()) if d <= 12})
    top = sorted(weil.items(), key=lambda t: -t[1])[:12]
    for f, m in top: print(f"   Weil factor in {m:6d} pairs: {sp.factor(f)}")
    # pair-weighted: fraction of factor incidences that are Weil, by degree 2
    inc = sum(fac.values()); winc = sum(weil.values())
    print(f"   incidences: {inc}, Weil incidences: {winc} ({winc / inc:.4f})", flush=True)
