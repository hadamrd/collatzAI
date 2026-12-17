"""Exp 63: MASS side of 'is the true tree more uniform than the random model?'

Decoupled (Lagarias-Weiss) 2-type BRW with the exact local rule (e62): node type tau in {1,2}, letters a0+2i
(a0 = 2 if tau = 1 else 1), child types (c0+i) % 3 with c0 fresh uniform, type 0 dead.
Mass with Tao's weights: W_n(tau) = 3 * sum_{live i} 2^-(a0+2i) * W_{n-1}(child_i),  W_0 = 1.
(3^n * nu_n(x) for Tao's Syracuse law nu is the TRUE analogue, x ranging over units mod 3^n.)
Laplace transform recursion on a log grid of s:
    phi_n(tau, s) = (1/3) sum_{c0} prod_{live i} phi_{n-1}(type_i, 3 s 2^-(a0+2i)).
Chernoff: P(W_n <= eps) <= exp(s eps) phi_n(s). Predicted minimum over N = 2*3^(n-1) independent roots:
    eps_n = max{eps : inf_s [s eps + log phi_n(s)] <= -log N}   (rough; the min is typically >= eps_n).
Compare with the true minimum of 3^n nu_n over units (Exp 41: 0.0771 n=7, 0.0609 n=10, 0.0529 n=12, 0.0469 n=14;
mean of 3^n nu_n over units = 3/2) and with Exp 41's polynomial fit ~ n^-0.7.
Usage: python e63_mass_brw.py NMAX
"""
import sys
import numpy as np

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 30
ls = np.linspace(np.log(1e-4), np.log(1e7), 4000)           # log s grid
s = np.exp(ls)
A0 = {1: 2, 2: 1}
logphi = {t: -s.copy() for t in (1, 2)}                     # W_0 = 1  ->  log phi = -s


def interp(lp, x):
    """log phi at s = x (array), linear in log s; beyond grid: s->0 gives 0, s->inf extrapolate linearly."""
    lx = np.log(x)
    out = np.interp(lx, ls, lp)
    lo = lx < ls[0]
    out[lo] = lp[0] * x[lo] / s[0]                         # log phi ~ -s E W for small s
    hi = lx > ls[-1]
    if hi.any():
        slope = (lp[-1] - lp[-2]) / (ls[-1] - ls[-2])
        out[hi] = lp[-1] + slope * (lx[hi] - ls[-1])
    return out


true_min = {7: 0.0771, 10: 0.0609, 12: 0.0529, 14: 0.0469}
print(" n | mean W (types 1,2) | Chernoff-predicted min over 2*3^(n-1) indep roots (eps_n) | eps_n/mean | true min 3^n nu (Exp 41) / 1.5")
for n in range(1, NMAX + 1):
    new = {}
    for tau in (1, 2):
        acc = []
        for c0 in range(3):
            tot = np.zeros_like(s)
            for i in range(0, 40):
                ct = (c0 + i) % 3
                if ct == 0:
                    continue
                w = 3.0 * 2.0 ** -(A0[tau] + 2 * i)
                tot += interp(logphi[ct], s * w)
            acc.append(tot)
        acc = np.array(acc)
        mx = acc.max(axis=0)
        new[tau] = mx + np.log(np.exp(acc - mx).sum(axis=0) / 3)
    logphi = new
    # mean from small-s slope
    means = {t: -logphi[t][0] / s[0] for t in (1, 2)}
    lp = np.logaddexp(logphi[1], logphi[2]) - np.log(2)
    mean = (means[1] + means[2]) / 2
    N = 2 * 3 ** (n - 1)
    eps_grid = np.exp(np.linspace(np.log(1e-6), np.log(2.0), 600))
    bound = np.array([np.min(e * s + lp) for e in eps_grid])
    ok = eps_grid[bound <= -np.log(N)]
    eps = float(ok.max()) if len(ok) else 0.0
    tm = true_min.get(n)
    tms = f"{tm/1.5:.4f}" if tm else ""
    einf = -lp[-1] / s[-1]                                   # ~ essential inf of W (large-s slope)
    print(f"{n:3d} | {means[1]:.3f} {means[2]:.3f} | {eps:.5f} | {eps/mean:.5f} | {tms} | ess.inf~{einf:.5f}", flush=True)
