"""e309: window test of the Collatz-tile conjecture (adelic.md section 4).  Monte Carlo, VERIFIED-numerics probe.

If mu_{1/2} (law of (Y_R, Y_3) on R x Q_3) = c * 1_K * Haar (tile form), then for EVERY region W the mu-average of the
density over W equals c:   D_W := (1/mu(W)) * integral_W f^2 dm = c.   At finite resolution (3-adic level n, real bin h)
the coarse version D_W(n,h) = sum_{cells in W} mu(cell)^2/vol / mu(W) increases to c (Jensen), for every W alike.
A non-uniform a.c. density gives W-dependent limits (typically lower where the real marginal is thin); a singular law
gives D_W -> infinity.
Windows: real dyadic shells W_j = [2^{j-1}, 2^j) x Z_3 (and [0, 1/2)).  Same (n, h) grid in every window; unbiased
factorial-moment estimator.  Controls: theta = 0.45, 0.6 (singular by adelic.md section 3).
Also prints mu(W) and the real marginal tail (Kesten prediction at 1/2: P(Y_R > t) ~ C/t).
Usage: python e309_tile_windows.py theta [Nmillions]
"""
import sys, numpy as np
th = float(sys.argv[1]); NM = int(sys.argv[2]) if len(sys.argv) > 2 else 20
NMAX = 10; M = 3**NMAX; inv2 = (M + 1)//2
rng = np.random.default_rng(309)
L = 300
B = 200_000
yr_all, res_all = [], []
pw = np.array([3**i for i in range(NMAX)], dtype=np.int64)
for b in range(NM*1_000_000 // B):
    a = rng.geometric(1-th, size=(B, L)).astype(np.int64)
    A = np.cumsum(a, 1)
    lg = np.arange(L)*np.log2(3) - A
    yr = np.exp2(np.minimum(lg, 200)).sum(1)
    r = np.zeros(B, dtype=np.int64)
    for i in range(NMAX):
        p = np.ones(B, dtype=np.int64); base = np.full(B, inv2, dtype=np.int64); e = A[:, i].copy()
        while (e > 0).any():
            odd = (e & 1) == 1
            p[odd] = (p[odd]*base[odd]) % M
            base = (base*base) % M; e >>= 1
        r = (r + pw[i]*p) % M
    yr_all.append(yr.astype(np.float64)); res_all.append(r)
    del a, A, lg
yr = np.concatenate(yr_all); res = np.concatenate(res_all); N = len(yr)
print(f"e309 theta={th} samples={N}")
print(" real tail: t, P(Y_R>t), t*P(Y_R>t):  " + "  ".join(f"{t}:{(yr > t).mean():.4f},{t*(yr > t).mean():.3f}" for t in (1, 4, 16, 64, 256)))
wins = [(0.0, 0.5)] + [(2.0**(j-1), 2.0**j) for j in range(0, 6)]       # ... [8,16), [16,32)
GRID = [(n, f) for n in (4, 6, 8, 9, 10) for f in (20, 80)]                  # h = window width / f
print(" window        mu(W)    D_W(n, h=width/f) for (n,f) = " + " ".join(f"({n},{f})" for n, f in GRID))
for lo, hi in wins:
    sel = (yr >= lo) & (yr < hi); Nw = sel.sum(); muW = Nw/N
    ysel = yr[sel]; rsel = res[sel]
    out = []
    for n, f in GRID:
        h = (hi-lo)/f; nb = f
        key = (rsel % 3**n)*nb + np.minimum(((ysel-lo)/h).astype(np.int64), nb-1)
        c = np.bincount(key).astype(np.float64)
        vol = h*3.0**(-n)
        occ = Nw/max(1, (c > 0).sum())
        D = (c*(c-1)).sum()/(N*(N-1.0))/vol/muW
        out.append(f"{D:6.3f}{'*' if occ < 3 else ' '}")
    print(f" [{lo:5.2f},{hi:5.1f})  {muW:.4f}  " + " ".join(out))
print(" (* = mean occupancy < 3 per occupied cell: noisy)")
