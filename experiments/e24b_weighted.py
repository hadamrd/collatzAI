"""Exp 24b: lag-weighted version of the 3-fold bound (rigorous given the measured cross coefficients).
  D(1-p1^2) >= S0 - 2 sum_{m=2 (3)} |X(m)| p1^|m|
  N(1-p1^2) <= K_sym S0 + sum_{m=2 (3)} |X(m)| (p1^|m-1| + p1^|m+1|)
  kappa <= (K_sym S0 + cN) / (S0 - cD),   Phi = 3(p2^2+p3^2)/(1+p1^2-2 p1 kappa_max)
with S0 = sum_e s(3e) p1^{3|e|} computed exactly (|m| <= 60; tail < p1^60).  Also reports rho_D(2y+1).
"""
import math, sys
import numpy as np
sys.path.insert(0, '.')
src = open('e24_threefold.py').read().split('print("Part 1')[0]
ns = {}; exec(src, ns); probs, Ksym = ns['probs'], ns['Ksym']

N = 11; M = 3 ** N
x = np.arange(M, dtype=np.int64); i4, i2 = pow(4, -1, M), pow(2, -1, M)
G1, G2, G3 = ((x - 2) * i4) % M, (3 * x * i4) % M, ((3 * x + 1) * i2) % M
L = 45
for lam in (2.0, 1.95, 1.9, 1.8, 1.5):
    p1, p2, p3 = probs(lam); ks = Ksym(p1)
    rho = np.full(M, 1.0 / M)
    for _ in range(3000):
        new = np.zeros(M); np.add.at(new, G1, p1 * rho); np.add.at(new, G2, p2 * rho); np.add.at(new, G3, p3 * rho)
        if np.abs(new - rho).sum() < 1e-15: rho = new; break
        rho = new
    f = lambda k: 3 ** k * np.bincount(x % 3 ** k, weights=rho, minlength=3 ** k)
    out = []
    for n in (7, 9, 11):
        m = 3 ** n; y = np.arange(m, dtype=np.int64); fw = (4 * y + 2) % m; bw = ((y - 2) * pow(4, -1, m)) % m
        a = f(n) - f(n - 1)[y % 3 ** (n - 1)]; Ta = a[fw]; B = a - p1 * Ta
        B0 = np.where(y % 3 == 0, B, 0.0); B2 = np.where(y % 3 == 2, B, 0.0)
        X = {}; S = {0: np.mean(B0 * B0) + np.mean(B2 * B2)}
        u = B0.copy(); v = B2.copy()
        for k in range(1, L + 1):
            u = u[fw]; v = v[fw]
            if k % 3 == 2: X[k] = np.mean(u * B2)
            if k % 3 == 0: S[k] = np.mean(u * B0) + np.mean(v * B2)
        u = B0.copy()
        for k in range(1, L + 1):
            u = u[bw]
            if (-k) % 3 == 2: X[-k] = np.mean(u * B2)
        S0 = S[0] + 2 * sum(S[k] * p1 ** k for k in S if k > 0)
        cD = 2 * sum(abs(v_) * p1 ** abs(k) for k, v_ in X.items())
        cN = sum(abs(v_) * (p1 ** abs(k - 1) + p1 ** abs(k + 1)) for k, v_ in X.items())
        kmax = (ks * S0 + cN) / (S0 - cD)
        phi = 3 * (p2 ** 2 + p3 ** 2) / (1 + p1 ** 2 - 2 * p1 * kmax)
        kap = float(np.mean(Ta * a) / np.mean(a * a)); En = np.mean(a * a)
        D = f(n - 1) - f(n - 2)[np.arange(3 ** (n - 1)) % 3 ** (n - 2)]; m1 = 3 ** (n - 1)
        rphi = np.mean(D * D[(2 * np.arange(m1) + 1) % m1]) / np.mean(D * D)
        out.append(f"n={n}: kappa {kap:.4f} <= {kmax:.4f} [{kap <= kmax}]  Phi={phi:.4f}  cross/S0 = {cD/S0:.4f},{cN/S0:.4f}  rho_D(2y+1)={rphi:+.4f}")
    print(f"lam={lam} (K_sym={ks:.4f}, kappa*={(1 + p1**2 - 3*(p2**2+p3**2))/(2*p1):.4f})")
    for o in out: print("   " + o)
