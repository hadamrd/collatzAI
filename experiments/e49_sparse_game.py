"""Exp 49: e47's integer certificate with letters capped at a <= A (fewer moves for the minimizer => still a valid
upper bound on max_x Lmin_n).  Memory O(3^m * A) instead of O(9^m).  Usage: python e49_sparse_game.py m [A]"""
import sys
import numpy as np

def build(m, A):
    M, M1 = 3 ** m, 3 ** (m + 1)
    units = np.array([s for s in range(M) if s % 3], dtype=np.int64)
    idx = -np.ones(M, dtype=np.int64); idx[units] = np.arange(len(units))
    a = np.arange(1, A + 1, dtype=np.int64)
    p2 = np.array([pow(2, int(t), M1) for t in a], dtype=np.int64)
    nxt, cost = [], []
    for d in range(3):
        z = (p2[None, :] * (units + d * M)[:, None]) % M1
        y = ((z - 1) // 3) % M
        ok = (z % 3 == 1) & (y % 3 != 0)
        nxt.append(np.where(ok, idx[y], 0).astype(np.int32)); cost.append(np.where(ok, a[None, :], 10 ** 6).astype(np.int32))
    return nxt, cost

def F(V, nxt, cost):
    return np.maximum.reduce([np.min(cost[d] + V[nxt[d]], axis=1) for d in range(3)])

if __name__ == "__main__":
    m = int(sys.argv[1]); A = int(sys.argv[2]) if len(sys.argv) > 2 else 40
    nxt, cost = build(m, A)
    V = np.zeros(len(nxt[0]), dtype=np.int32)
    for _ in range(400):
        W = F(V, nxt, cost); V = W - W.min()
    best, W = None, V.copy()
    for k in range(1, 81):
        W = F(W, nxt, cost)
        c = int((W - V).max())
        if best is None or c * best[1] < best[0] * k:
            best = (c, k)
    c, k = best
    # exact re-check of the certificate from scratch
    W = V.copy()
    for _ in range(k): W = F(W, nxt, cost)
    assert (W <= V + c).all()
    print(f"m={m} A={A}: F^{k}(V) <= V + {c}  =>  max Lmin_n <= {c/k:.4f} n + C ; range(V)={V.max()}", flush=True)
