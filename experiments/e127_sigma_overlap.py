"""e127 (queue item 70): sigma = lim R_n at theta = 1/2 through the overlap formula
   R_n = (2 th/(1+th)) L_n,  L_n = 3 sum_{j>=1} p_{2j} K_{n-1}(T_j),  T_j = 4^j Z + (4^j - 1)/3.
Per-j sequences K_m(T_j), m = 5..N-1, are extrapolated (Aitken delta^2 on consecutive triples) and summed.
Error bar per j = |Aitken(last triple) - Aitken(previous triple)| (heuristic, not rigorous).
usage: e127_sigma_overlap.py law.bin N theta [JMAX]"""
import sys, numpy as np
path, N, th = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]); JMAX = int(sys.argv[4]) if len(sys.argv) > 4 else 10
mu = np.fromfile(path, dtype=np.float32).astype(np.float64); mu /= mu.sum()
lv = {}; nu = mu
for m in range(N, 0, -1): lv[m] = nu; nu = nu.reshape(3, -1).sum(axis=0)
def K(m, A, C):
    M = 3**m; x = np.arange(M, dtype=np.int64); return M*np.dot(lv[m], lv[m][(A*x + C) % M])
p = lambda a: (1-th)*th**(a-1)
c = 2*th/(1+th)
ms = list(range(5, N))
def aitken(a, b, d):
    den = (d - b) - (b - a)
    return d if abs(den) < 1e-15 else d - (d - b)**2/den
tot, tot_err, tot_last = 0.0, 0.0, 0.0
for j in range(1, JMAX+1):
    A, C = 4**j, (4**j - 1)//3
    seq = [K(m, A, C) for m in ms]
    a1 = aitken(*seq[-3:]); a0 = aitken(*seq[-4:-1]); w = 3*c*p(2*j)
    tot += w*a1; tot_err += w*abs(a1 - a0); tot_last += w*seq[-1]
    print(f"j={j}: K_m(T_j) m={ms[0]}..{ms[-1]}: " + ' '.join(f"{v:.5f}" for v in seq[-6:]) +
          f"  | Aitken={a1:.5f} (prev {a0:.5f})  weight={w:.3e}", flush=True)
y = np.arange(3**(N-1), dtype=np.int64)
R_direct = c*3**N*np.dot(lv[N][(1+3*y) % 3**N], lv[N-1])
print(f"R_N direct (N={N}) = {R_direct:.6f};  overlap sum with K_{{N-1}} (j<={JMAX}) = {tot_last:.6f}")
print(f"sigma estimate (per-j Aitken, j<={JMAX}) = {tot:.5f} +- {tot_err:.5f} (heuristic);  tail j>{JMAX} <= {3*c*sum(p(2*j) for j in range(JMAX+1, 60))*max(1,N):.1e} x K_max")
