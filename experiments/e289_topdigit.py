"""e289: top-digit averaging identity (DRAFT, deep_dive_2026-12-21 item 2).

Claim: for g = 2 mod 3, lifts g_t = g + t 3^{n+1} (t = 0,1,2) share f_{n+1} and the new layer h = f_{n+1} - lift(f_n)/3,
and  (1/3) sum_t delta_{n+2}(g_t) = 3^{n+2}(1+th^2)(1-th)^2(1-q^6)/(1-q^2) * ||(I - q^3 U^3)^{-1} h||^2,  q = th^2,
U h = h o T_g on Z/3^{n+1}.  Wrong variants that must fail: (W1) no average (t = 0 alone); (W2) U instead of U^3
with q instead of q^3 (no averaging).  Laws from e284 ladder (exact up to float).
Usage: python e289_topdigit.py
"""
import numpy as np
from importlib.machinery import SourceFileLoader
import contextlib, io
with contextlib.redirect_stdout(io.StringIO()):
    E = SourceFileLoader('e284', 'e284_double_resolvent.py').load_module()

def Qs(g, th, N):
    fs, _ = E.laws(g, th, N); return fs, [3**k*np.sum(f*f) for k, f in enumerate(fs)]

def res(h, T, q, terms=400):
    out = np.zeros_like(h); cur = h.copy(); w = 1.0
    for _ in range(terms): out += w*cur; cur = cur[T]; w *= q
    return out

worst = [0, 0, 0]
for th in (0.3, 0.5, 0.6, 0.8):
    q = th*th
    for g in (2, 5, 11, 17, 23, 71316464 % 3**8, 2433713 % 3**8):
        for n in range(1, 6):
            M1 = 3**(n+1)
            lifts = [(g % M1) + t*M1 for t in range(3)]
            d = []
            for gt in lifts:
                fs, Q = Qs(gt, th, n+2); d.append(Q[n+2] - Q[n+1])
            fs, _ = Qs(lifts[0], th, n+1)
            f1, f0 = fs[n+1], fs[n]
            h = f1 - f0[np.arange(M1) % 3**n]/3
            T = E.twist(lifts[0], n+1); T3 = T[T[T]]
            K = 3**(n+2)*(1+q)*(1-th)**2/(1-q*q)
            rhs = K*(1-q**6)*np.sum(res(h, T3, q**3)**2)
            w1 = abs(d[0] - rhs)/rhs; w2 = abs(np.mean(d) - K*(1-q*q)*np.sum(res(h, T, q)**2))/rhs
            err = abs(np.mean(d) - rhs)/rhs
            worst = [max(worst[0], err), max(worst[1], w1), max(worst[2], w2)]
print(f"identity max rel err {worst[0]:.2e}   wrong variants max rel diff: W1 {worst[1]:.2e}, W2 {worst[2]:.2e}")
