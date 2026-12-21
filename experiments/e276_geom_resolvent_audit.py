"""e276: statement audit for BetGeomRes.lean (finite resolvent form for geometric-type letters).
Exact Fractions mirror (syrg/Qgm from e270, twist T_c(y) = (g^{2c}(3y+1) mod 3^{n+1}) // 3):
  vec_p(m, y) = sum_{a<m, a%2=p} P(a) f(T_{a//2} y);
  even_eq_shift_odd: if P(0) = 0 and P(2i+2) = t P(2i+1): vec_0(m+1, y) = t * vec_1(m, T_1 y)   (any f, g coprime to 3)
  Q_geom_resolvent (g = 2 mod 3, L >= 1): Q_{n+1} = 3^{n+1}(|vec_1(L)|^2 + t^2 |vec_1(L-1)|^2), f = syrg_n (alphabet L).
Test weights: geometric P(a) = (1-t)t^{a-1} (a >= 1), and the general family P(0)=0, P(2i+1) random, P(2i+2) = t P(2i+1).
WRONG variants (must FAIL): (i) factor t instead of t^2; (ii) vec_1(L) instead of vec_1(L-1) in the second term;
(iii) P(0) != 0; (iv) recursion broken (P(2i+2) random).
Usage: python e276_geom_resolvent_audit.py
"""
from fractions import Fraction as F
import random, contextlib, io
from importlib.machinery import SourceFileLoader
with contextlib.redirect_stdout(io.StringIO()):
    e = SourceFileLoader('e270', 'e270_poisson_elem_audit.py').load_module()
random.seed(276)
T = lambda g, n, c, y: pow(g, 2*c) * (3*y+1) % 3**(n+1) // 3
def vec(g, n, P, f, p, m, y):
    return sum(P(a) * f(T(g, n, a // 2, y)) for a in range(m) if a % 2 == p)
def rhs(g, L, P, S, n, fac=2, second=lambda L: L - 1, t=None):
    f = lambda y: S[n].get(y, F(0))
    n1 = sum(vec(g, n, P, f, 1, L, y)**2 for y in range(3**n))
    n2 = sum(vec(g, n, P, f, 1, second(L), y)**2 for y in range(3**n))
    return 3**(n+1) * (n1 + t**fac * n2)
def weights(kind, t, L):
    if kind == 'geom':   tab = [F(0)] + [(1-t)*t**(a-1) for a in range(1, L + 6)]
    else:
        tab = [F(0)] * (L + 6)
        for a in range(1, L + 6):
            tab[a] = F(random.randint(1, 9), random.randint(1, 9)) if a % 2 == 1 else (t*tab[a-1] if kind == 'rec' else F(random.randint(1, 9), 7))
        if kind == 'p0': tab[0] = F(1, 3); [tab.__setitem__(a, t*tab[a-1]) for a in range(2, L + 6, 2)]
    return lambda a, tab=tab: tab[a]
checks = fails = 0; w = [0, 0, 0, 0]
for g in (2, 5, 11, 17, 20, 23, 8, 4, 7):
    for L in (1, 2, 3, 4, 5, 7):
        for t in (F(1, 2), F(3, 5), F(2, 7)):
            for kind in ('geom', 'rec'):
                P = weights(kind, t, L)
                # even_eq_shift_odd for an arbitrary f (any g coprime to 3)
                for n in range(3):
                    fr = [F(random.randint(-5, 5), 3) for _ in range(3**n)]
                    f = lambda y, fr=fr: fr[y] if y < len(fr) else F(0)
                    for m in range(L + 1):
                        for y in range(3**n):
                            checks += 1
                            fails += vec(g, n, P, f, 0, m + 1, y) != t * vec(g, n, P, f, 1, m, T(g, n, 1, y))
                if g % 3 != 2: continue
                S = e.make(g, L, P, 4)
                for n in range(4):
                    checks += 1; Q = e.Q(S, n + 1)
                    fails += Q != rhs(g, L, P, S, n, t=t)
                    w[0] += Q != rhs(g, L, P, S, n, fac=1, t=t)
                    w[1] += Q != rhs(g, L, P, S, n, second=lambda L: L, t=t)
            if g % 3 == 2 and L >= 2:
                for k, kind in ((2, 'p0'), (3, 'brk')):
                    P = weights(kind, t, L); S = e.make(g, L, P, 3)
                    w[k] += sum(e.Q(S, n + 1) != rhs(g, L, P, S, n, t=t) for n in range(1, 3))
print(f"checks={checks} failures={fails} (must be 0)")
print(f"WRONG (i) t not t^2: {w[0]}; (ii) L not L-1: {w[1]}; (iii) P(0)!=0: {w[2]}; (iv) recursion broken: {w[3]}  (all > 0)")
print("AUDIT", "PASSED" if fails == 0 and min(w) > 0 else "FAILED")
