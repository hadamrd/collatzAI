"""Exp 70: archimedean drift as the thin/thick knob.  Collatz branches child = (2^a y - 1)/3 (so every rational has an
INFINITE closure, NoTrap.lean), but tilted weights w_a = theta^a.  Along weighted backward paths log|x| drifts by
E[a] log 2 - log 3 with E[a] = 1/(1 - theta); drift = 0 at theta* = 1 - log2/log3 = 0.3691.
theta = 1/2 is Collatz/Tao (drift log 4/3 > 0).
Q-TRAP (I23) predicts no exponential thinness for any theta (no finite traps).  The DRIFT picture predicts thinness
for theta < theta* (archimedean recurrence) and polynomial behaviour for theta > theta*.
Exact density on units mod 3^n, normalized to mean 1.  Usage: python e70_drift.py NMAX theta1 theta2 ..."""
import sys
import numpy as np

NMAX = int(sys.argv[1]); THETAS = [float(t) for t in sys.argv[2:]] or [0.2, 0.3, 0.37, 0.45, 0.5, 0.6]
AMAX = 60


def ratrec(am, N):
    bound = int((N // 2) ** 0.5)
    r0, r1, s0, s1 = N, am % N, 0, 1
    while r1 > bound:
        k = r0 // r1
        r0, r1, s0, s1 = r1, r0 - k * r1, s1, s0 - k * s1
    if s1 == 0 or abs(s1) > bound:
        return None
    return (r1, s1) if s1 > 0 else (-r1, -s1)


res = {}
for th in THETAS:
    drift = np.log(2) / (1 - th) - np.log(3)
    d = None; mins = []; row = []
    for n in range(1, NMAX + 1):
        N = 3 ** n; y = np.arange(N, dtype=np.int64); new = np.zeros(N)
        for a in range(1, AMAX + 1):
            t = (pow(2, a, N) * y - 1) % N
            ok = (t % 3 == 0) & (y % 3 != 0)
            new[ok] += th ** a * (d[(t[ok] // 3) % (N // 3)] if n > 1 else 1.0)
        units = y % 3 != 0
        new[units] /= new[units].mean(); d = new
        mn = d[units].min(); mins.append(mn)
        row.append(f"{n}:{mn:.3g}" + (f"({mn / mins[-2]:.2f})" if n > 1 else ""))
    am = int(np.flatnonzero(units)[np.argmin(d[units])])
    rr = ratrec(am, 3 ** NMAX)
    ns = np.arange(1, NMAX + 1); k = ns >= NMAX // 2; lm = np.log(np.array(mins)[k])
    fits = []
    for X in (np.log(ns[k]), ns[k].astype(float)):
        A = np.vstack([np.ones(k.sum()), X]).T; c, *_ = np.linalg.lstsq(A, lm, rcond=None)
        fits.append((c[1], np.sqrt(np.mean((A @ c - lm) ** 2))))
    print(f"theta={th:.3f} drift={drift:+.3f}\n   " + "  ".join(row) +
          f"\n   fit poly s={fits[0][0]:.2f} (rms {fits[0][1]:.3f}) | exp r={np.exp(fits[1][0]):.4f} (rms {fits[1][1]:.3f})"
          f" | argmin {''.join(str((am // 3 ** j) % 3) for j in range(NMAX))} ~ {rr}", flush=True)
