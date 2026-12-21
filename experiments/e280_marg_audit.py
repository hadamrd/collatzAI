"""e280: statement audit for BetLayerInf (marginal consistency in N coordinates).
Lean: (1) syrg_marg (3 does not divide g, any P, K): sum_{y<3^{n+1}, y = z mod 3^n} syrg_{n+1}(y) = (sum_{a<K} P a) syrg_n(z);
      (2) lawInf_marg (geometric P, 0 <= t < 1): sum over the fibre of lawInf_{n+1} = lawInf_n(z).
(1) exact Fractions with the e270 syrg mirror (random rational P, P != 0 beyond K); (2) floats with e260.level_laws.
WRONG variants (must FAIL): (i) no fibre sum (the single point y = z); (ii) mass factor dropped
in (1) with sum P != 1; (iii) 3 | g in (1) (g = 3, 6).
Usage: python e280_marg_audit.py
"""
from fractions import Fraction as F
import random, contextlib, io
import numpy as np
from importlib.machinery import SourceFileLoader
with contextlib.redirect_stdout(io.StringIO()):
    e = SourceFileLoader('e270', 'e270_poisson_elem_audit.py').load_module()
    e260 = SourceFileLoader('e260', 'e260_poisson_identity.py').load_module()
random.seed(280)
fails = checks = 0; w = [0, 0, 0]
for g in (2, 4, 5, 7, 8, 11, 13, 3, 6):
    for K in (1, 2, 3, 5):
        tab = [F(random.randint(1, 9), random.randint(1, 9)) for _ in range(K + 5)]
        P = lambda a, tab=tab: tab[a]; m = sum(tab[:K])
        S = e.make(g, K, P, 4)
        for n in range(4):
            for z in range(3**n):
                fib = sum(S[n+1].get(z + 3**n * j, F(0)) for j in range(3))
                rhs = m * S[n].get(z, F(0))
                if g % 3:
                    checks += 1; fails += fib != rhs
                    w[0] += S[n+1].get(z, F(0)) != rhs
                    w[1] += fib != S[n].get(z, F(0))
                else:
                    w[2] += fib != rhs
worst = 0.0
for g in (2, 5, 11, 17, 4, 7):
    for t in (0.0, 0.3, 0.5, 0.9):
        L = e260.level_laws(g, t, 6)
        for n in range(5):
            a, b = np.asarray(L[n+1], float), np.asarray(L[n], float)
            worst = max(worst, np.max(np.abs(a.reshape(3, 3**n).sum(0) - b)))
print(f"(1) exact checks={checks} failures={fails}; wrong variants (i),(ii),(iii): {w} (all > 0)")
print(f"(2) lawInf fibre sums vs level n: max abs err = {worst:.2e} (must be < 1e-13)")
print("AUDIT", "PASSED" if fails == 0 and min(w) > 0 and worst < 1e-13 else "FAILED")
