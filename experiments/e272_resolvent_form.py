"""e272: resolvent form of the Poisson identity (l2_geometry 7.10).
Claim (PROVED paper, elementary): with f_n = law of Y mod 3^n (vector on [0,3^n)), T(y) = (g^2(3y+1) mod 3^{n+1})//3
(a permutation of [0,3^n)), (Uf)(y) = f(Ty), R = (I - th^2 U)^{-1}:
    Q_{n+1}/Q_n = 3(1-th)^2(1+th^2) * ||R f_n||^2 / ||f_n||^2      (letters a >= 1, P(a) = (1-th) th^{a-1}).
Check against e260.level_laws (independent exact-fold computation). R f solved exactly via the cycle decomposition of T:
on a cycle of length m, R = (1 - th^{2m})^{-1} sum_{i<m} (th^2 U)^i.
WRONG variant: radius th instead of th^2 (must fail).  Also checks the Harnack band 3(1-th)^2/(1+th^2) <= ratio <= 3 rho0.
Usage: python e272_resolvent_form.py
"""
import numpy as np
from importlib.machinery import SourceFileLoader
e260 = SourceFileLoader('e260', 'e260_poisson_identity.py').load_module()
def Rf(f, T, q):
    N = len(f); out = np.zeros(N); seen = np.zeros(N, bool)
    for s in range(N):
        if seen[s]: continue
        cyc = [s]; seen[s] = True; y = T[s]
        while y != s: cyc.append(y); seen[y] = True; y = T[y]
        m = len(cyc); fc = f[cyc]
        for j in range(m):   # (R f)(c_j) = sum_i q^i f(T^i c_j) / (1 - q^m)
            out[cyc[j]] = sum(q**i * fc[(j+i) % m] for i in range(m)) / (1 - q**m)
    return out
worst = 0.0; worstw = np.inf
for th in (0.5, 0.6):
    lo, hi = 3*(1-th)**2/(1+th*th), 3*(1+th*th)/(1+th)**2
    for g in (2, 5, 8, 26, 80, 242):
        laws = e260.level_laws(g, th, 6)
        for n in range(1, 6):
            f = laws[n]; M = 3**(n+1)
            T = np.array([pow(g, 2, M) * (3*y+1) % M // 3 for y in range(3**n)])
            Qr = 3**(n+1)*np.sum(laws[n+1]**2) / (3**n*np.sum(f**2))
            pred = 3*(1-th)**2*(1+th*th)*np.sum(Rf(f, T, th*th)**2)/np.sum(f**2)
            wrong = 3*(1-th)**2*(1+th*th)*np.sum(Rf(f, T, th)**2)/np.sum(f**2)
            worst = max(worst, abs(pred - Qr)); worstw = min(worstw, abs(wrong - Qr))
            assert lo - 1e-12 <= Qr <= hi + 1e-12
print(f"max |resolvent form - Q_(n+1)/Q_n| = {worst:.2e}  (theta 1/2, 0.6; g in 2,5,8,26,80,242; n <= 5)")
print(f"WRONG radius theta: min mismatch = {worstw:.3e} (must be >> 0);  Harnack band holds for all cases")
