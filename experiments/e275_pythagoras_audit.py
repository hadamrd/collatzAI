"""e275: statement audit for BetPythagoras.lean (Pythagoras form of the elementary Poisson identity).
Exact Fractions mirror (syrg/Qgm/twist reused from e270):
  autocorr : sum_{y<3^n} f(T_i y) f(T_j y) = C_n(|i-j|),  f = syrg_n;
  Q_pythagoras (g = 2 mod 3): Q_{n+1} = 3^{n+1} (sum_y psi_0(y)^2 + sum_y psi_1(y)^2),
     psi_p(y) = sum_{a<L, a%2=p} P(a) f(T_{a//2} y).
g in {2,5,8,11,17,20,23,26,242}, L in {2,3,5,8}, random rational P (nonzero beyond L), n <= 3; autocorr for i,j <= 5 and also
for g = 1 mod 3 (Lean: only Coprime 3 g is needed).
WRONG variants (must FAIL): (i) T_a instead of T_{a//2}; (ii) one merged vector (no parity split); (iii) g = 1 mod 3
in Q_pythagoras; (iv) autocorr with lag i+j.
(i) is blind when n <= 1, L = 2 (one letter per class) or U = id (g = -1 mod 3^{n+1}): T_k permutes the level,
so the norm of a single class is invariant; it is discriminating only for n >= 2 with T_1 of order >= 9.
Usage: python e275_pythagoras_audit.py
"""
from fractions import Fraction as F
import random
from importlib.machinery import SourceFileLoader
import contextlib, io
with contextlib.redirect_stdout(io.StringIO()):
    e = SourceFileLoader('e270', 'e270_poisson_elem_audit.py').load_module()
random.seed(275)
T = lambda g, n, c, y: pow(g, 2*c) * (3*y+1) % 3**(n+1) // 3
def psi(g, L, P, S, n, p, y, idx=lambda a: a // 2, split=True):
    return sum(P(a) * S[n].get(T(g, n, idx(a), y), F(0)) for a in range(L) if (a % 2 == p or not split))
def rhs(g, L, P, S, n, **kw):
    ps = (0, 1) if kw.get('split', True) else (0,)
    return 3**(n+1) * sum(psi(g, L, P, S, n, p, y, **kw)**2 for p in ps for y in range(3**n))
checks = fails = 0; w = [0, 0, 0, 0]
for g in (2, 5, 8, 11, 17, 20, 23, 26, 242, 4, 7):
    for L in (2, 3, 5, 8):
        tab = [F(random.randint(1, 9), random.randint(1, 9)) for _ in range(L + 5)]
        P = lambda a, tab=tab: tab[a]
        S = e.make(g, L, P, 4)
        for n in range(4):
            f = lambda y: S[n].get(y, F(0))
            for i in range(6):
                for j in range(6):
                    lhs = sum(f(T(g, n, i, y)) * f(T(g, n, j, y)) for y in range(3**n))
                    checks += 1; fails += lhs != e.C(g, S, n, abs(i-j))
                    w[3] += lhs != e.C(g, S, n, i+j)
            if g % 3 == 2:
                checks += 1; fails += e.Q(S, n+1) != rhs(g, L, P, S, n)
                w[0] += e.Q(S, n+1) != rhs(g, L, P, S, n, idx=lambda a: a)
                w[1] += e.Q(S, n+1) != rhs(g, L, P, S, n, split=False)
            else:
                w[2] += e.Q(S, n+1) != rhs(g, L, P, S, n)
print(f"checks={checks} failures={fails} (must be 0)")
print(f"WRONG (i) T_a: {w[0]}; (ii) merged: {w[1]}; (iii) g=1 mod 3: {w[2]}; (iv) lag i+j: {w[3]}  (all must be > 0)")
print("AUDIT", "PASSED" if fails == 0 and min(w) > 0 else "FAILED")
