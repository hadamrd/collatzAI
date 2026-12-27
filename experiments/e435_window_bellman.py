"""e435: carry-window (W = 1) Bellman bound for the deep part (wall.md 7.20; CONJ Rep).  Exact digit recursion for
d_j(c) = sum_k 3^k T_k, T_k = C(S_k, j) c^(S_k - j) - C(S'_k, j) c^(S'_k - j):  with R_i = (sum_{k<i} 3^k T_k) / 3^i (an integer
under flatness), digit i vanishes iff R_i + T_i = 0 mod 3, and R_{i+1} = (R_i + T_i) / 3.  R_i mod 3 is a function of the
state; its next digit (R_i div 3 mod 3) depends on letters <= i-1 only through terms already fixed one step earlier, and we let
the adversary choose it (delta) BEFORE the letters a_{i+1}, b_{i+1} are drawn (the old carry is committed one digit ahead).
State (S mod 18, S' mod 18, R mod 3 per component); T_k mod 9 needs S mod 18 and c mod 9 (c = 2 or 5 for shell 1).
V(u,u',r) = max_delta sum_{a,b} 3 P(a)P(b) [r + t0 = 0 mod 3] V(u+a, u'+b, delta + t1 + carry).
Compared with e433 (adversary picks R mod 3 freely each digit).  Deep part closes if lambda[1] * lambda[1,2] < 1.
Control: FREE=1 must reproduce e433's lambda for the same component set.
Usage: python e435_window_bellman.py THETA COMPS(e.g. 1 or 1,2) [CENTRE=2] [ITERS]
"""
import sys, itertools
import numpy as np
from math import comb
th = float(sys.argv[1]); comps = [int(x) for x in sys.argv[2].split(',')]
c = int(sys.argv[3]) if len(sys.argv) > 3 else 2; IT = int(sys.argv[4]) if len(sys.argv) > 4 else 300
import os
FREE = os.environ.get('FREE') == '1'   # control: adversary sets next R mod 3 after seeing the new state (= e433 model)
L = 18; nc = len(comps); A2 = 3 * (1 - th) / (1 + th)
q = np.zeros(L); p = 1 - th
for a in range(1, 4000):
    q[a % L] += p; p *= th
    if p < 1e-22: break
def T9(S, j):                      # C(S, j) c^(S - j) mod 9 for S residue mod 18 (S >= 1)
    Sv = S if S > 0 else L
    if comb(Sv, j) % 9 == 0: return 0
    return comb(Sv, j) * pow(c, (Sv - j) % 6, 9) % 9
rs = list(itertools.product(range(3), repeat=nc)); ridx = {r: k for k, r in enumerate(rs)}; NR = len(rs)
pairs = [(ra, rb) for ra in range(L) for rb in range(L)]; W = np.array([3 * q[ra] * q[rb] for ra, rb in pairs])
V = np.ones((L, L, NR)); hist = []
pre = {}
for u in range(L):
    for up in range(L):
        X = np.array([(u + ra) % L for ra, rb in pairs]); Y = np.array([(up + rb) % L for ra, rb in pairs])
        T = np.array([[(T9((u + ra) % L, j) - T9((up + rb) % L, j)) % 9 for j in comps] for ra, rb in pairs])
        pre[(u, up)] = (X, Y, T % 3, T // 3)
for it in range(IT):
    NV = np.empty_like(V)
    for (u, up), (X, Y, t0, t1) in pre.items():
        for r in rs:
            s0 = (np.array(r)[None, :] + t0)
            ok = np.all(s0 % 3 == 0, axis=1); carry = (s0 == 3).astype(int)
            best = 0.0
            if FREE:
                NV[u, up, ridx[r]] = np.sum(W[ok] * V[X[ok], Y[ok], :].max(axis=1)); continue
            for d in rs:
                rn = (np.array(d)[None, :] + t1 + carry) % 3
                idx = np.zeros(len(pairs), dtype=int)
                for k in range(nc): idx = idx * 3 + rn[:, k]
                val = np.sum(W[ok] * V[X[ok], Y[ok], idx[ok]])
                best = max(best, val)
            NV[u, up, ridx[r]] = best
    m = NV.max(); hist.append(m); V = NV / m
print(f"{'FREE(control) ' if FREE else ''}theta={th} comps={comps} centre c={c} (mod 9): window-1 lambda = {hist[-1]:.5f} (prev {hist[-2]:.5f})  A2={A2:.4f}")
