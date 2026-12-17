"""Exp 24: the 3-fold symmetry bound on kappa_n.

Rigorous chain (paper, Prop 9):  B = B0 + B2 (classes 0, 2); T moves class c -> c+1, so the T-spectral measures of B0, B2
are invariant under rotation by 2pi/3.  Cross coefficients X(m) = <T^m B0, B2> vanish unless m = 2 mod 3.
With gamma = sup_m |X(m)| / (||B0|| ||B2||):
  kappa <= (K_sym + delta) / (1 - delta),  delta = gamma * rho0 * c3 / m3,
  K_sym = max_theta sum_t cos(th_t) w(th_t) / sum_t w(th_t),  w = 1/|1-p1 e^{i th}|^2,
  rho0 = 2 p2 p3/(p2^2+p3^2), c3 = (p1+p1^2)/(1-p1^3), m3 = (1-p1^3)/(1+p1^3).
  E_n/E_{n-1} <= Phi = 3(p2^2+p3^2) / (1 + p1^2 - 2 p1 kappa_max).
Part 1: table over lambda of K_sym, kappa*, Phi(gamma=0), and gamma0 = largest gamma with Phi < 1.
Part 2: measured gamma_n (all lags |m| < 3^n... truncated at |m| <= 60) and check kappa_n <= bound (n = 6..10).
"""
import math
import numpy as np

ALPHA = math.log2(3)


def probs(lam):
    g = lam ** -2 + (lam ** (ALPHA - 2) + lam ** (ALPHA - 1)) / 3
    return lam ** -2 / g, lam ** (ALPHA - 2) / (3 * g), lam ** (ALPHA - 1) / (3 * g)


def Ksym(p1):
    th = np.linspace(0, 2 * np.pi / 3, 20001)
    num = den = 0
    for t in range(3):
        tt = th + 2 * np.pi * t / 3
        w = 1 / (1 - 2 * p1 * np.cos(tt) + p1 ** 2)
        num = num + np.cos(tt) * w; den = den + w
    return float((num / den).max())


def bound(lam, gam):
    p1, p2, p3 = probs(lam)
    rho0 = 2 * p2 * p3 / (p2 ** 2 + p3 ** 2); c3 = (p1 + p1 ** 2) / (1 - p1 ** 3); m3 = (1 - p1 ** 3) / (1 + p1 ** 3)
    d = gam * rho0 * c3 / m3
    if d >= 1: return float('nan'), float('inf')
    kmax = (Ksym(p1) + d) / (1 - d)
    den = 1 + p1 ** 2 - 2 * p1 * kmax
    return kmax, (3 * (p2 ** 2 + p3 ** 2) / den if den > 0 else float('inf'))


print("Part 1: lambda | K_sym  kappa*  | Phi(gamma=0) | gamma0 (Phi<1)")
for lam in (1.05, 1.2, 1.4, 1.6, 1.7, 1.8, 1.9, 1.95, 2.0):
    p1, p2, p3 = probs(lam)
    ks = Ksym(p1); kst = (1 + p1 ** 2 - 3 * (p2 ** 2 + p3 ** 2)) / (2 * p1)
    _, ph0 = bound(lam, 0.0)
    lo, hi = 0.0, 1.0
    if ph0 < 1:
        for _ in range(50):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if bound(lam, mid)[1] < 1 else (lo, mid)
    print(f"  {lam:4}: K_sym={ks:.4f} kappa*={kst:.4f}  Phi0={ph0:.4f}  gamma0={lo if ph0 < 1 else float('nan'):.4f}")

print("\nPart 2: measured gamma_n and check kappa_n <= bound")
N = 10; M = 3 ** N
x = np.arange(M, dtype=np.int64); i4, i2 = pow(4, -1, M), pow(2, -1, M)
G1, G2, G3 = ((x - 2) * i4) % M, (3 * x * i4) % M, ((3 * x + 1) * i2) % M
for lam in (2.0, 1.8, 1.5):
    p1, p2, p3 = probs(lam)
    rho = np.full(M, 1.0 / M)
    for _ in range(3000):
        new = np.zeros(M); np.add.at(new, G1, p1 * rho); np.add.at(new, G2, p2 * rho); np.add.at(new, G3, p3 * rho)
        if np.abs(new - rho).sum() < 1e-15: rho = new; break
        rho = new
    f = lambda k: 3 ** k * np.bincount(x % 3 ** k, weights=rho, minlength=3 ** k)
    for n in (6, 8, 10):
        m = 3 ** n; y = np.arange(m, dtype=np.int64)
        a = f(n) - f(n - 1)[y % 3 ** (n - 1)]
        Ta = a[(4 * y + 2) % m]; B = a - p1 * Ta
        B0 = np.where(y % 3 == 0, B, 0.0); B2 = np.where(y % 3 == 2, B, 0.0)
        n0, n2 = math.sqrt(np.mean(B0 * B0)), math.sqrt(np.mean(B2 * B2))
        u = B0.copy(); gam = 0.0; imax = 0
        for k in range(1, 61):                      # T^k B0, positive lags
            u = u[(4 * y + 2) % m]
            if k % 3 == 2:
                v = abs(np.mean(u * B2)) / (n0 * n2)
                if v > gam: gam, imax = v, k
        u = B0.copy(); inv = ((y - 2) * pow(4, -1, m)) % m
        for k in range(1, 61):                      # negative lags
            u = u[inv]
            if (-k) % 3 == 2:
                v = abs(np.mean(u * B2)) / (n0 * n2)
                if v > gam: gam, imax = v, -k
        kap = float(np.mean(Ta * a) / np.mean(a * a))
        kb, ph = bound(lam, gam)
        print(f"  lam={lam} n={n:2d}: gamma={gam:.4f} (lag {imax:+d})  kappa={kap:.4f} <= bound {kb:.4f}: {kap <= kb + 1e-12}   Phi(gamma)={ph:.4f}")
