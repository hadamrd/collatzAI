"""e277: statement audit for BetGeomResInf.QgInf_geom_resolvent (infinite geometric letters).
Lean: g = 2 mod 3, 0 <= t < 1:  QgInf_{n+1} = 3^{n+1} (1+t^2) sum_{y<3^n} Oinf(y)^2,
      Oinf(y) = sum'_{a odd} Pgeo(a) lawInf_n(T_{a//2} y),  Pgeo(a) = (1-t) t^{a-1} (a >= 1), Pgeo(0) = 0,
      T_c(y) = (g^{2c}(3y+1) mod 3^{n+1}) // 3.
Check: lawInf from e260.level_laws (independent fold computation of the law of Y mod 3^n), Oinf by the literal odd-letter
series truncated at a < 400 (tail <= t^399), float64. Also t = 0 (Oinf = lawInf(y): degenerate but allowed by Lean).
WRONG variants (must FAIL): (i) factor (1+t) instead of (1+t^2); (ii) even letters instead of odd; (iii) T_a instead of
T_{a//2}; (iv) Pgeo exponent a instead of a-1.
(iii) is excluded when g^6 = 1 mod 3^{n+1} (U^3 = I, so U^2 = U^{-1} and a real f has the same norm: genuine invariance;
found at g = 17, n = 2).
Usage: python e277_geom_resolvent_inf_audit.py
"""
import numpy as np, contextlib, io
from importlib.machinery import SourceFileLoader
with contextlib.redirect_stdout(io.StringIO()):
    e260 = SourceFileLoader('e260', 'e260_poisson_identity.py').load_module()
def oinf(g, t, n, f, parity=1, idx=lambda a: a // 2, shift=1, A=400):
    N = 3**n; M = 3**(n+1); out = np.zeros(N)
    for a in range(1, A):
        if a % 2 != parity: continue
        w = (1-t) * t**(a-shift)
        c = idx(a); gc = pow(g, 2*c, M)
        T = np.array([gc * (3*y+1) % M // 3 for y in range(N)])
        out += w * f[T]
    return out
worst = 0.0; wv = [np.inf]*4
for g in (2, 5, 11, 17, 20, 23, 8, 26):
    for t in (0.0, 0.3, 0.5, 0.6, 0.9):
        L = e260.level_laws(g, t, 6)
        for n in range(0, 5):
            f = np.asarray(L[n], float); Q1 = 3**(n+1) * np.sum(np.asarray(L[n+1], float)**2)
            O = oinf(g, t, n, f); rhs = 3**(n+1) * (1+t*t) * np.sum(O**2)
            worst = max(worst, abs(Q1 - rhs) / Q1)
            if 0 < t:
                for k, R in enumerate((3**(n+1)*(1+t)*np.sum(O**2),
                                       3**(n+1)*(1+t*t)*np.sum(oinf(g, t, n, f, parity=0)**2),
                                       3**(n+1)*(1+t*t)*np.sum(oinf(g, t, n, f, idx=lambda a: a)**2),
                                       3**(n+1)*(1+t*t)*np.sum(oinf(g, t, n, f, shift=0)**2))):
                    if n < 2 or g in (8, 26): continue
                    if k == 2 and pow(g, 6, 3**(n+1)) == 1: continue   # U^3 = I: U^2 = U^-1, same norm for real f
                    wv[k] = min(wv[k], abs(Q1 - R) / Q1)
print(f"max rel err (true statement) = {worst:.2e}  (must be < 1e-12)")
print("min rel err of wrong variants (n>=2, g not -1 mod 9/27):", ", ".join(f"{x:.2e}" for x in wv), " (must exceed 1e6 x the true-statement error; closest case (iii): g=5, t=0.6, n=4)")
print("AUDIT", "PASSED" if worst < 1e-12 and min(wv) > 1e6 * max(worst, 1e-16) else "FAILED")
