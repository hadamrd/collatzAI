"""e436: carry-window Bellman for general W (wall.md 7.20-7.21).  As e435, with R_i mod 3^W tracked exactly per component and
the adversary choosing digit W of R_i (delta) before the letters a_{i+1}, b_{i+1} are drawn.  T_k mod 3^(W+1) needs
S mod M = 2*3^(W+1) and the centre c mod 3^(W+1).  Condition: (r + 3^W delta + T) = 0 mod 3; next r = (r + 3^W delta + T mod 3^(W+1)) / 3.
Check: W = 1 must reproduce e435.  Usage: python e436_window_W.py THETA COMPS W CENTRE [ITERS]
"""
import sys, itertools
import numpy as np
from math import comb
th = float(sys.argv[1]); comps = [int(x) for x in sys.argv[2].split(',')]; Wn = int(sys.argv[3]); c = int(sys.argv[4])
IT = int(sys.argv[5]) if len(sys.argv) > 5 else 120
M = 2 * 3 ** (Wn + 1); P3 = 3 ** (Wn + 1); nc = len(comps); A2 = 3 * (1 - th) / (1 + th)
q = np.zeros(M); p = 1 - th
for a in range(1, 6000):
    q[a % M] += p; p *= th
    if p < 1e-22: break
def Tmod(S, j):
    Sv = S if S > 0 else M
    return comb(Sv, j) * pow(c, (Sv - j) % (2 * 3 ** Wn), P3) % P3
NRc = 3 ** Wn; NR = NRc ** nc
rvec = np.array(list(itertools.product(range(NRc), repeat=nc)))          # NR x nc
deltas = np.array(list(itertools.product(range(3), repeat=nc)))          # 3^nc x nc
ra = np.repeat(np.arange(M), M); rb = np.tile(np.arange(M), M); W8 = 3 * q[ra] * q[rb]
Tt = {j: np.array([Tmod(s, j) for s in range(M)]) for j in comps}
V = np.ones((M, M, NR)); hist = []
pw = NRc ** np.arange(nc - 1, -1, -1); PI = np.arange(M * M)[None, :]
for it in range(IT):
    NV = np.zeros_like(V)
    for u in range(M):
        X = (u + ra) % M
        for up in range(M):
            Y = (up + rb) % M
            T = np.stack([(Tt[j][X] - Tt[j][Y]) % P3 for j in comps], axis=1)      # npairs x nc
            Vn = V[X, Y, :]                                                       # npairs x NR
            best = np.zeros(NR)
            for d in deltas:
                s = (rvec[:, None, :] + (3 ** Wn) * d[None, None, :] + T[None, :, :]) % P3   # NR x npairs x nc
                ok = np.all(s % 3 == 0, axis=2)
                idx = ((s // 3) * pw).sum(axis=2)
                val = (np.where(ok, Vn[PI, idx], 0.0) * W8[None, :]).sum(axis=1)
                best = np.maximum(best, val)
            NV[u, up, :] = best
    m = NV.max(); hist.append(m); V = NV / m
    if it > 20 and abs(hist[-1] - hist[-2]) < 1e-7: break
print(f"theta={th} comps={comps} W={Wn} centre c={c} (mod {P3}): lambda = {hist[-1]:.5f} (prev {hist[-2]:.5f}, iters {len(hist)})  A2={A2:.4f}")
