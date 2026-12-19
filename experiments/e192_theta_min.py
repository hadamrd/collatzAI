"""e192 (item 199): exponential vs polynomial decay of the least atom min_x D_n(x) (D_n = 2*3^(n-1) mu_n on units)
for several theta (law14 files).  Fits over a window: log D = a + b n (exp) vs log D = a + b log n (poly); RSS compared.
usage: dir "th1,th2,..." N"""
import sys, numpy as np
d, ths, N = sys.argv[1], sys.argv[2].split(','), int(sys.argv[3])
def fit(xs, ys):
    A = np.vstack([np.ones_like(xs), xs]).T; c, res, *_ = np.linalg.lstsq(A, ys, rcond=None)
    return c[1], float(np.sum((A@c - ys)**2))
for th in ths:
    mu = np.fromfile(f"{d}/law{N}_{th}.bin", dtype=np.float32).astype(np.float64); mu /= mu.sum()
    lv = {N: mu}
    for k in range(N-1, 0, -1): lv[k] = lv[k+1].reshape(3, -1).sum(axis=0)
    mins = {}
    for n in range(2, N+1):
        v = lv[n].copy(); v[0::3] = np.inf; mins[n] = 2*3**(n-1)*v.min()
    out = [f"theta={th}: min D_n n=7..{N}: " + ' '.join(f"{mins[n]:.3e}" for n in range(7, N+1))]
    for lo in (9, 7):
        ns = np.arange(lo, N+1, dtype=float); y = np.log([mins[int(n)] for n in ns])
        be, re = fit(ns, y); bp, rp = fit(np.log(ns), y)
        out.append(f"   window {lo}..{N}: exp rate e^b={np.exp(be):.4f} RSS={re:.2e} | poly exponent {bp:+.3f} RSS={rp:.2e} | winner: {'EXP' if re < rp else 'POLY'} (RSS ratio exp/poly {re/rp:.2f})")
    print('\n'.join(out), flush=True)
