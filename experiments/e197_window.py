"""Item 209: level-window ratios rho(n, n+b) = min_x f_{n+b}(x) / f_n(x mod 3^n) over units.
Checks the window-shift inequality (PROVED, doubling_route par. 9):
  rho(a, a+b1+b2) >= rho(a, a+b1) * rho(b1, b1+b2)
and compares it with the trivial chain rho(a,a+b1)*rho(a+b1, a+b1+b2).
usage: law.bin N Nuse"""
import sys, numpy as np
path, N, Nuse = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
mu = np.fromfile(path, dtype=np.float32); mu /= np.float32(np.sum(mu, dtype=np.float64))
lv = {N: mu}; del mu
for k in range(N-1, 0, -1):
    lv[k] = lv[k+1].reshape(3, -1).sum(axis=0)
    if k + 1 > Nuse: del lv[k+1]
rho = {}
for top in range(2, Nuse+1):
    for n in range(1, top):
        b = top - n
        A = lv[top].reshape(3**b, 3**n)
        B = lv[n].astype(np.float64)
        cols = np.arange(3**n) % 3 != 0
        r = float((A[:, cols].min(axis=0).astype(np.float64) * 3**b / B[cols]).min())
        rho[(n, top)] = r
print("rho(n, n+b): rows b, columns n")
for b in range(1, Nuse):
    print(f"b={b:2d} " + " ".join(f"{rho[(n, n+b)]:.4f}" for n in range(1, Nuse-b+1)), flush=True)
worst_ws = np.inf; gain = 0; tot = 0
for a in range(1, Nuse):
    for b1 in range(1, Nuse):
        for b2 in range(1, Nuse):
            if a+b1+b2 > Nuse or b1+b2 > Nuse: continue
            lhs = rho[(a, a+b1+b2)]
            ws = rho[(a, a+b1)] * rho[(b1, b1+b2)]
            ch = rho[(a, a+b1)] * rho[(a+b1, a+b1+b2)]
            worst_ws = min(worst_ws, lhs/ws); tot += 1; gain += ws > ch
print(f"window-shift check: min lhs/rhs = {worst_ws:.6f} (must be >= 1); window-shift beats chain in {gain}/{tot} triples")
