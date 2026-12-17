"""Exp 47: exact integer certificate for max_x Lmin_n(x) <= (c/k) n + C.

U_n(s) := max over lifts x of s (mod 3^m) of Lmin_n(x) satisfies U_n <= F(U_{n-1}) with the game operator F of e46
(monotone, commutes with constants; letters restricted to a <= 2*3^m only weakens the bound).
If F^k(V) <= V + c pointwise for an integer V, then U_n <= V + c*floor((n-m)/k) + const, all n.
All arithmetic is in exact integers (numpy int64).
"""
import sys
import numpy as np

def build(m):
    M, M1, P1 = 3 ** m, 3 ** (m + 1), 2 * 3 ** m
    units = np.array([s for s in range(M) if s % 3])
    idx = -np.ones(M, dtype=np.int64); idx[units] = np.arange(len(units))
    a = np.arange(1, P1 + 1, dtype=np.int64)
    p2 = np.array([pow(2, int(t), M1) for t in a], dtype=np.int64)
    nxt, cost = [], []
    for d in range(3):
        z = (p2[None, :] * (units + d * M)[:, None]) % M1
        y = ((z - 1) // 3) % M
        ok = (z % 3 == 1) & (y % 3 != 0)
        nxt.append(np.where(ok, idx[y], 0)); cost.append(np.where(ok, a[None, :], 10 ** 12))
    return nxt, cost

def F(V, nxt, cost):
    return np.maximum.reduce([np.min(cost[d] + V[nxt[d]], axis=1) for d in range(3)])

if __name__ == "__main__":
    m = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    nxt, cost = build(m)
    V = np.zeros(len(nxt[0]), dtype=np.int64)
    for _ in range(300):                      # relative value iteration to get a good potential
        W = F(V, nxt, cost); V = W - W.min()
    best = None
    W = V.copy()
    for k in range(1, 61):
        W = F(W, nxt, cost)
        c = int((W - V).max())
        if best is None or c / k < best[0] / best[1]:
            best = (c, k)
    c, k = best
    print(f"m={m}: certificate F^{k}(V) <= V + {c}  =>  max Lmin_n <= {c}/{k} n + C = {c/k:.4f} n + C ; range(V)={V.max()}")
