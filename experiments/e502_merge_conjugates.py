"""e502: conjugate sizes of exact-merge points (sharpness test for the small-conjugate no-merge lemma, e501).

Lemma (PROVED, paper; e1_theory §10). Let g in Z_3 be algebraic with a complex conjugate s. If |s| < 3/5, or
0 < s < 3/4, then no two distinct words with equal length and equal total merge exactly at g.
Test. For every pair of distinct words with equal L and T (T <= TMAX), factor D(x) = W_u(x) - W_v(x) over Z,
W_u(x) = sum_i 3^i x^{T - T_{i+1}}, and keep the irreducible factors q (degree >= 1, q != x, x - 1) with a Hensel
root = 2 mod 3 (q(2) = 0 mod 3, q'(2) != 0 mod 3). Report the smallest min_conj |s| and the smallest positive real
conjugate among them. Prediction: min |s| >= 3/5 and every positive real conjugate >= 3/4.
Control: the E1 factor x^2 + x + 3 must appear (min |s| = sqrt 3).
Usage: python e502_merge_conjugates.py TMAX
"""
import sys, itertools
import numpy as np
import sympy as sp

TMAX = int(sys.argv[1])
x = sp.symbols("x")


def comps(T):
    for cut in itertools.product([0, 1], repeat=T - 1):
        w, run = [], 1
        for c in cut:
            if c: w.append(run); run = 1
            else: run += 1
        w.append(run); yield tuple(w)


def Wpoly(w):
    T = sum(w); s = 0; out = {}
    for i, a in enumerate(w):
        s += a; out[T - s] = out.get(T - s, 0) + 3 ** i
    return out


seen = {}
npairs = 0
for T in range(2, TMAX + 1):
    byL = {}
    for w in comps(T): byL.setdefault(len(w), []).append(w)
    for L, ws in byL.items():
        polys = [Wpoly(w) for w in ws]
        for i in range(len(ws)):
            for j in range(i + 1, len(ws)):
                d = dict(polys[i])
                for k, v in polys[j].items(): d[k] = d.get(k, 0) - v
                expr = sum(v * x ** k for k, v in d.items() if v)
                npairs += 1
                for q, _ in sp.factor_list(expr)[1]:
                    q = sp.Poly(q, x)
                    if q.degree() < 1: continue
                    cs = tuple(int(c) for c in q.all_coeffs())
                    if cs in seen: seen[cs][1] += 1; continue
                    qq = q.as_expr()
                    hens = (qq.subs(x, 2) % 3 == 0) and (sp.diff(qq, x).subs(x, 2) % 3 != 0)
                    if not hens: seen[cs] = [None, 1]; continue
                    r = np.roots(cs)
                    minabs = float(min(abs(r)))
                    pos = [float(z.real) for z in r if abs(z.imag) < 1e-9 and z.real > 0]
                    seen[cs] = [(minabs, min(pos) if pos else None, (ws[i], ws[j])), 1]
good = {k: v for k, v in seen.items() if v[0] is not None}
print(f"T<={TMAX}: {npairs} pairs, {len(seen)} distinct irreducible factors, {len(good)} with a Hensel root = 2 mod 3")
for cs, (info, cnt) in sorted(good.items(), key=lambda kv: kv[1][0][0])[:15]:
    print(f"  {sp.Poly(cs, x).as_expr()}   min|s|={info[0]:.4f}  min pos real={info[1]}  pairs={cnt}  e.g. {info[2]}")
ms = min(v[0][0] for v in good.values())
mp = min([v[0][1] for v in good.values() if v[0][1] is not None], default=None)
print(f"smallest min|s| = {ms:.4f} (lemma needs >= 0.6); smallest positive real conjugate = {mp} (lemma needs >= 0.75)")
assert (1, 1, 3) in good, "control: x^2 + x + 3 missing"
assert ms >= 0.6 and (mp is None or mp >= 0.75), "LEMMA VIOLATED"
print("control x^2+x+3 present; no violation")
