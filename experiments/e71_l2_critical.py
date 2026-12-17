"""Exp 71: is Collatz (theta = 1/2) exactly L2-critical in the tilted family w_a = theta^a (Exp 70)?
Density D_n on units mod 3^n, normalized to mean 1.  Second moment S_n = mean D_n^2 splits as
    S_n = A * S_{n-1} + (off-diagonal: correlations <D, D o T> under the ladder maps c -> 4^k c + const),
with the diagonal (same branch twice) factor A = 3(1-theta)/(1+theta)   [A = 1 exactly at theta = 1/2].
Prediction: S_n grows like A^n for theta < 1/2, linearly for theta = 1/2, stays bounded for theta > 1/2.
Also reports the median and min (typical vs worst point).  Usage: python e71_l2_critical.py NMAX theta..."""
import sys
import numpy as np

NMAX = int(sys.argv[1]); THETAS = [float(t) for t in sys.argv[2:]] or [0.4, 0.45, 0.5, 0.55, 0.6]
AMAX = 60

for th in THETAS:
    A = 3 * (1 - th) / (1 + th)
    d = None; S = []; diag = []; med = []; mn = []
    p = np.array([th ** a for a in range(1, AMAX + 1)])
    for n in range(1, NMAX + 1):
        N = 3 ** n; y = np.arange(N, dtype=np.int64); new = np.zeros(N); dg = np.zeros(N)
        for a in range(1, AMAX + 1):
            t = (pow(2, a, N) * y - 1) % N
            ok = (t % 3 == 0) & (y % 3 != 0)
            v = p[a - 1] * (d[(t[ok] // 3) % (N // 3)] if n > 1 else 1.0)
            new[ok] += v; dg[ok] += v ** 2
        units = y % 3 != 0
        c = new[units].mean(); new[units] /= c; dg[units] /= c ** 2; d = new
        S.append(float((d[units] ** 2).mean())); diag.append(float(dg[units].mean()))
        med.append(float(np.median(d[units]))); mn.append(float(d[units].min()))
    print(f"theta={th:.3f}  A={A:.4f}")
    print("   n   S_n=mean D^2   S_n/S_{n-1}   S_n-S_{n-1}   diag/S_{n-1} (->A)   median    min")
    for n in range(1, NMAX + 1):
        r = S[n - 1] / S[n - 2] if n > 1 else float("nan"); dlt = S[n - 1] - S[n - 2] if n > 1 else float("nan")
        dr = diag[n - 1] / S[n - 2] if n > 1 else float("nan")
        print(f"  {n:2d}   {S[n-1]:10.5f}   {r:8.4f}   {dlt:9.5f}   {dr:8.4f}   {med[n-1]:.4f}   {mn[n-1]:.3g}")
    sys.stdout.flush()
