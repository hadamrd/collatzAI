"""Exp 73b: analyze e73 grids (Stage 2, Conjecture R).
For each pair (2,p) and q:
  - predicted threshold theta_q: H_q(P) = log p (Renyi entropy of the letter law, nats); for q < 0 we compare with
    the Shannon point (q = 1), which the Renyi bound (PhaseEdgesRenyi.lean) proves is a sufficient thin edge.
  - empirical threshold: finite-size crossing of N*g_q(theta, N) for pairs (N1, N2): at a critical point M_q grows
    ~linearly so N*g is ~constant; thin phase: N*g grows; thick phase: N*g -> 0.  Spread = spread over pairs.
  - LEAN lower bound check: g_q >= log A_q for q >= 1 (must hold at every N; any violation = code/theory bug).
Falsification rule (mission): |empirical - predicted| > finite-size spread (+ grid step) => Conjecture R REFUTED.
Usage: python e73b_lq_analyze.py OUT.npz [OUT2.npz ...]"""
import sys
import numpy as np


def renyi(theta, q):
    a = np.arange(1, 600); P = (1 - theta) * theta ** (a - 1); P = P[P > 1e-300]
    if abs(q - 1) < 1e-12:
        return float(-(P * np.log(P)).sum())
    return float(np.log((P ** q).sum()) / (1 - q))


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
    z = np.load(path)
    p = int(z["p"]); TH = z["thetas"]; QS = z["qs"]; LM = z["logM"]; done = int(z["done"])
    TH = TH[:done]; LM = LM[:done]; NMAX = LM.shape[2]
    g = np.diff(LM, axis=2)                     # g[:, :, k] = log M(N=k+2) - log M(N=k+1)
    Ns = np.arange(2, NMAX + 1)
    shannon = root(lambda t: renyi(t, 1.0) - np.log(p), 0.05, 0.97)
    print(f"\n=== pair (2,{p}): N <= {NMAX}, {done} thetas in [{TH[0]}, {TH[-1]}];  Shannon point theta_1 = {shannon:.4f}")
    # LEAN bound check
    viol = 0; worst = 0.0
    for j, q in enumerate(QS):
        if q < 1:
            continue
        for i, th in enumerate(TH):
            logA = (q - 1) * (np.log(p) - renyi(th, q))
            d = g[i, j, :] - logA
            viol += int((d < -1e-9).sum()); worst = min(worst, d.min())
    print(f"  LEAN check g_q >= log A_q (q >= 1): violations {viol}, most negative slack {worst:.2e}")
    pairs = [(NMAX - 4, NMAX - 2), (NMAX - 3, NMAX - 1), (NMAX - 2, NMAX)] if NMAX >= 6 else [(NMAX - 2, NMAX)]
    print("   q     predicted   empirical crossings (N1,N2)->theta        spread   |emp-pred|   verdict")
    for j, q in enumerate(QS):
        pred = shannon if q < 1 else (root(lambda t: renyi(t, q) - np.log(p), 0.05, 0.97)
                                      if (renyi(0.05, q) - np.log(p)) * (renyi(0.97, q) - np.log(p)) < 0 else np.nan)
        cr = []
        for N1, N2 in pairs:
            f = N1 * g[:, j, N1 - 2] - N2 * g[:, j, N2 - 2]     # >0 thick side (decays), <0 thin side (grows)
            c = None
            for i in range(len(TH) - 1):
                if f[i] < 0 <= f[i + 1]:
                    c = TH[i] + (TH[i + 1] - TH[i]) * (-f[i]) / (f[i + 1] - f[i]); break
            cr.append(c)
        ok = [c for c in cr if c is not None]
        if not ok or np.isnan(pred):
            print(f"  {q:+5.2f}   {pred:8.4f}   {cr}   (no crossing in range)"); continue
        emp = ok[-1]; spread = (max(ok) - min(ok)) if len(ok) > 1 else np.nan
        tol = (spread if not np.isnan(spread) else 0) + (TH[1] - TH[0])
        verdict = "consistent" if abs(emp - pred) <= tol else "MISS"
        crs = ", ".join(f"({a},{b})->{c:.4f}" if c is not None else f"({a},{b})->none" for (a, b), c in zip(pairs, cr))
        print(f"  {q:+5.2f}   {pred:8.4f}   {crs}   {spread:7.4f}   {abs(emp - pred):8.4f}   {verdict}")

    for j, q in enumerate(QS):
        if q in (1.2, 1.5):
            print(f"  g_q(N) for q={q} (rows theta; columns N=2..{NMAX}); predicted threshold above")
            for i, th in enumerate(TH):
                if abs(th - round(th, 2)) < 1e-9 and (round(th * 100) % 2 == 0):
                    print(f"    theta={th:.2f}: " + " ".join(f"{v:.4f}" for v in g[i, j, -6:]))
