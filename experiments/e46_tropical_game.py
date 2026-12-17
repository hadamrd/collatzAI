"""Exp 46: tropical covering game.  Upper-bounds the growth rate of max_x Lmin_n(x).

State s = unit residue mod 3^m. Adversary picks lift x = s + d 3^m (d = 0,1,2) mod 3^(m+1); we pick a letter a >= 1 with
y = (2^a x - 1)/3 a unit mod 3^m (minimal a per class mod 2*3^m); cost a; next state y.
Relative value iteration: V <- max_d min_a [a + V(y)];  rate v_m = lim (V_t - V_{t-1}).  v_m >= true growth rate of
max Lmin_n, and v_m is nonincreasing in m.  If v_m = 2 then max Lmin_n <= 2n + C (finite certificate).
"""
import sys
import numpy as np

def game(m, iters=400):
    M, M1 = 3 ** m, 3 ** (m + 1)
    P1 = 2 * 3 ** m                                    # order of 2 mod 3^(m+1)
    units = np.array([s for s in range(M) if s % 3])
    idx = -np.ones(M, dtype=np.int64); idx[units] = np.arange(len(units))
    nxt, cost = [], []
    a = np.arange(1, P1 + 1)
    p2 = np.array([pow(2, int(t), M1) for t in a], dtype=np.int64)
    for d in range(3):
        x = units + d * M                               # lifts, shape (U,)
        z = (p2[None, :] * x[:, None]) % M1             # 2^a x mod 3^(m+1)
        ok = (z % 3 == 1)
        y = ((z - 1) // 3) % M
        ok &= (y % 3 != 0)
        nxt.append(np.where(ok, idx[y], 0)); cost.append(np.where(ok, a[None, :], 10 ** 9))
    V = np.zeros(len(units)); off = 0.0; half = None
    for t in range(1, iters + 1):
        cand = [np.min(cost[d] + V[nxt[d]], axis=1) for d in range(3)]
        W = np.maximum.reduce(cand)
        off += W.min(); V = W - W.min()
        if t == iters // 2: half = (V + off).copy()
    tot = V + off
    r = (tot - half) / (iters - iters // 2)              # average rate per step, per start state
    return r.min(), r.max(), (tot.max()) / iters

if __name__ == "__main__":
    for m in range(1, int(sys.argv[1]) + 1 if len(sys.argv) > 1 else 7):
        lo, hi, t = game(m)
        print(f"m={m}: avg rate in [{lo:.4f}, {hi:.4f}]  (max total / T = {t:.4f})", flush=True)
