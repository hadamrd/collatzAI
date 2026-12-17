"""Exp 73c: bias-free phase indicator for Conjecture R.
g_q(N) = log M_q(N) - log M_q(N-1).  Local exponent alpha(N1->N2) = log(g(N1)/g(N2)) / log(N2/N1).
Thin side (A_q > 1): g -> log A_q > 0, so alpha decreases toward 0.  Thick/critical side: g -> 0, alpha increases
(at the exact critical point q = 2, theta = 1/2: S_N ~ 0.313 N + 0.78, alpha = N/(N+2.5) rising to 1).
Empirical threshold = theta where d(alpha)/dN changes sign (- to +).  Two window pairs give a finite-size spread.
The 'N*g crossing' estimator of e73b assumes alpha = 1 exactly at criticality and is biased upward (offsets at q<2).
Usage: python e73c_alpha_drift.py OUT.npz [...]"""
import sys
import numpy as np


def renyi(t, q):
    a = np.arange(1, 600); P = (1 - t) * t ** (a - 1); P = P[P > 1e-300]
    return float(-(P * np.log(P)).sum()) if abs(q - 1) < 1e-12 else float(np.log((P ** q).sum()) / (1 - q))


def root(f, lo, hi):
    flo = f(lo)
    for _ in range(80):
        mid = (lo + hi) / 2
        if f(mid) * flo > 0:
            lo, flo = mid, f(mid)
        else:
            hi = mid
    return (lo + hi) / 2


for path in sys.argv[1:]:
    z = np.load(path); p = int(z["p"]); done = int(z["done"])
    TH = z["thetas"][:done]; QS = list(z["qs"]); LM = z["logM"][:done]; NMAX = LM.shape[2]
    g = np.diff(LM, axis=2)                                    # g[..., N-2] for N = 2..NMAX

    def alpha(i, j, N1, N2):
        return np.log(g[i, j, N1 - 2] / g[i, j, N2 - 2]) / np.log(N2 / N1)

    step = 2 if NMAX >= 11 else 1
    wins = [(NMAX - 3 * step, NMAX - 2 * step, NMAX - step), (NMAX - 2 * step, NMAX - step, NMAX)]
    print(f"\n=== pair (2,{p}), N <= {NMAX}, windows {wins}")
    print("   q     predicted   threshold(window1)  threshold(window2)   spread  |emp-pred|  verdict")
    for j, q in enumerate(QS):
        if q <= 1:
            continue
        f = lambda t: renyi(t, q) - np.log(p)
        pred = root(f, 0.05, 0.97) if f(0.05) * f(0.97) < 0 else np.nan
        ths = []
        for (a, b, c) in wins:
            dal = np.array([alpha(i, j, b, c) - alpha(i, j, a, b) for i in range(len(TH))])
            cross = None
            for i in range(len(TH) - 1):
                if dal[i] < 0 <= dal[i + 1]:
                    cross = TH[i] + (TH[i + 1] - TH[i]) * (-dal[i]) / (dal[i + 1] - dal[i]); break
            ths.append(cross)
        ok = [t for t in ths if t is not None]
        if not ok:
            print(f"  {q:+5.2f}   {pred:8.4f}   no sign change: {ths}"); continue
        emp = ok[-1]; spread = max(ok) - min(ok) if len(ok) > 1 else np.nan
        tol = (0 if np.isnan(spread) else spread) + (TH[1] - TH[0])
        verdict = "consistent" if abs(emp - pred) <= tol else "MISS"
        print(f"  {q:+5.2f}   {pred:8.4f}   " + "   ".join(f"{t:.4f}" if t is not None else "  none" for t in ths) +
              f"          {spread:7.4f}  {abs(emp - pred):8.4f}   {verdict}")
