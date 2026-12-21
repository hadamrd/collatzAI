"""e278: statement audit for BetBarrier.QgInf_barrier.
Lean: g = 2 mod 3, g^2 = 1 mod 3^{n+1}, 0 <= t < 1:  QgInf_{n+1} = 3(1+t^2)/(1+t)^2 * QgInf_n.
Check with e260.level_laws (independent law of Y_g mod 3^n, letters a >= 1, P(a) = (1-t)t^{a-1}), g = 3^{n+1}k - 1.
Also: the identity holds at level n+1 whenever g = -1 mod 3^{n+1}, even if g is not -1 mod higher powers.
WRONG variants (must FAIL): (i) hypothesis dropped (g = 2, 5, 11); (ii) the theta-free factor 5/3 at t != 1/2;
(iii) hypothesis weakened to g = -1 mod 3^n only (one level short).
Wrong variants skip t = 0: the law is then a point mass, Q_n = 3^n for every g and the factor is 3, so the identity
holds without the hypothesis (degenerate, consistent with Lean allowing 0 <= t).
Also BetBarrier.QgInf_succ_le: Q_{n+1} <= 3(1+t^2)/(1+t)^2 Q_n for every g = 2 mod 3 (exhaustive mod 3^{n+1}, n <= 3);
wrong variant: the factor 0.99*3rho0 must be violated.
Usage: python e278_barrier_audit.py
"""
import numpy as np, contextlib, io
from importlib.machinery import SourceFileLoader
with contextlib.redirect_stdout(io.StringIO()):
    e260 = SourceFileLoader('e260', 'e260_poisson_identity.py').load_module()
Q = lambda L, n: 3**n * np.sum(np.asarray(L[n], float)**2)
worst = 0.0; w = [np.inf, np.inf, np.inf]
for t in (0.0, 0.3, 0.5, 0.6, 0.9):
    fac = 3*(1+t*t)/(1+t)**2
    for n in range(0, 5):
        for k in (1, 2, 4):
            g = 3**(n+1)*k - 1; L = e260.level_laws(g, t, n+1)
            worst = max(worst, abs(Q(L, n+1) - fac*Q(L, n)) / Q(L, n+1))
            if t not in (0.5,): w[1] = min(w[1], abs(Q(L, n+1) - 5/3*Q(L, n)) / Q(L, n+1))
        for g in (2, 5, 11):
            if n >= 1 and t > 0:
                L = e260.level_laws(g, t, n+1); w[0] = min(w[0], abs(Q(L, n+1) - fac*Q(L, n)) / Q(L, n+1))
        if n >= 1 and t > 0:
            for g in (3**n*2 - 1, 3**n*4 - 1):   # -1 mod 3^n but not mod 3^{n+1}
                L = e260.level_laws(g, t, n+1); w[2] = min(w[2], abs(Q(L, n+1) - fac*Q(L, n)) / Q(L, n+1))
print(f"max rel err (true statement) = {worst:.2e}  (must be < 1e-12)")
print("min rel err of wrong variants (i) no hyp, (ii) 5/3, (iii) mod 3^n only:", ", ".join(f"{x:.2e}" for x in w))
# QgInf_succ_le: Q_{n+1} <= 3 rho0 Q_n for every g = 2 mod 3 (all g mod 3^{n+1}); wrong variant 0.99 * 3 rho0 must fail.
viol = 0; tight = 0; ncase = 0
for t in (0.3, 0.5, 0.6, 0.9):
    fac = 3*(1+t*t)/(1+t)**2
    for n in range(0, 4):
        for g in range(2, 3**(n+1), 3):
            L = e260.level_laws(g, t, n+1); r = Q(L, n+1) / Q(L, n); ncase += 1
            viol += r > fac * (1 + 1e-12); tight += r > 0.99 * fac
print(f"QgInf_succ_le: {ncase} cases, violations = {viol} (must be 0); wrong variant 0.99*3rho0 violated in {tight} (must be > 0)")
print("AUDIT", "PASSED" if worst < 1e-12 and min(w) > 1e6 * max(worst, 1e-16) and viol == 0 and tight > 0 else "FAILED")
