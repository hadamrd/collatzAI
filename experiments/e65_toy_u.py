"""Exp 65: CONJ U on the linear toy (Exp 31): shared digit WITHOUT the (-1)^cost sign.
Toy: child = (y - a)/3 for a = y mod 3 (a >= 1), weights p_a = 2^-a; digit shifts propagate with sign +1 on every
branch (no factor 2^a). Exp 31: exponentially thin point. Here: true min density vs the Chernoff-predicted minimum
over 3^n INDEPENDENT roots of the decoupled model (fresh child type per node; child types cycle c0, c0-1, c0-2).
If U's mechanism is the sign hedging, the toy should be THINNER than its independent model (opposite of Collatz)."""
import sys
import numpy as np

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 12
AMAX = 60
pa = np.array([2.0 ** -a for a in range(1, AMAX + 1)]); pa /= pa.sum()

# true toy densities (e31)
true_min = {}
d = np.ones(1)
for n in range(1, NMAX + 1):
    N = 3 ** n; y = np.arange(N, dtype=np.int64); new = np.zeros(N)
    for a in range(1, AMAX + 1):
        ok = (y - a) % 3 == 0
        new[ok] += 3 * pa[a - 1] * d[((y[ok] - a) // 3) % (N // 3)]
    d = new; true_min[n] = (d.min(), d.mean())

# decoupled model: Laplace recursion
ls = np.linspace(np.log(1e-4), np.log(1e8), 5000); s = np.exp(ls)
def interp(lp, x):
    lx = np.log(x); out = np.interp(lx, ls, lp)
    lo = lx < ls[0]; out[lo] = lp[0] * x[lo] / s[0]
    hi = lx > ls[-1]
    if hi.any():
        out[hi] = lp[-1] + (lp[-1] - lp[-2]) / (ls[-1] - ls[-2]) * (lx[hi] - ls[-1])
    return out
logphi = {t: -s.copy() for t in range(3)}
print(" n | true min (mean) | Chernoff min over 3^n indep. roots | true/indep")
for n in range(1, NMAX + 1):
    new = {}
    for tau in range(3):
        a0 = tau if tau >= 1 else 3
        acc = []
        for c0 in range(3):
            tot = np.zeros_like(s); c = c0
            for i in range(0, 20):
                a = a0 + 3 * i
                tot += interp(logphi[c], s * 3 * pa[a - 1])
                c = (c - 1) % 3
            acc.append(tot)
        acc = np.array(acc); mx = acc.max(axis=0)
        new[tau] = mx + np.log(np.exp(acc - mx).sum(axis=0) / 3)
    logphi = new
    lp = np.logaddexp(np.logaddexp(logphi[0], logphi[1]), logphi[2]) - np.log(3)
    N = 3 ** n
    eps_grid = np.exp(np.linspace(np.log(1e-9), np.log(2.0), 800))
    bound = np.array([np.min(e * s + lp) for e in eps_grid])
    ok = eps_grid[bound <= -np.log(N)]
    eps = float(ok.max()) if len(ok) else 0.0
    tm, mean = true_min[n]
    print(f"{n:3d} | {tm:.3e} ({mean:.3f}) | {eps:.3e} | {tm / eps if eps else float('nan'):.3g}", flush=True)
