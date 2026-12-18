"""Exp 82b: relaxed adversary game, large k, letters truncated to a <= AMAX (dropping nonneg terms keeps the
lower bound rigorous: T_trunc <= T).  Also VALIDATION mode: compare W_n (k fixed) with true min_{x = r mod 3^k} D_n(x).
Usage: python e82b_relaxed_game_big.py game KMIN KMAX [ITERS]
       python e82b_relaxed_game_big.py validate K NMAX"""
import sys
import math
import numpy as np

AMAX = 64
W8 = np.array([3.0 * 2.0 ** -a for a in range(1, AMAX + 1)])

def tables(k):
    m = 3 ** k; M = 3 * m
    units = np.array([r for r in range(m) if r % 3], dtype=np.int64)
    idx = -np.ones(m, dtype=np.int32); idx[units] = np.arange(len(units), dtype=np.int32)
    pw = np.array([pow(2, a, M) for a in range(1, AMAX + 1)], dtype=np.int64)
    tabs = []
    for j in range(3):
        tb = np.empty((len(units), AMAX), dtype=np.int32)
        for i0 in range(0, len(units), 1 << 16):
            s = (units[i0:i0 + (1 << 16)] + j * m)[:, None]
            t = (pw[None, :] * s - 1) % M
            valid = t % 3 == 0
            ch = np.where(valid, (t // 3) % m, 0)
            tb[i0:i0 + len(s)] = np.where(valid, idx[ch], -1)
        tabs.append(tb)
    return units, tabs

def T(W, tabs):
    Wx = np.append(W, 0.0)
    out = None
    for tb in tabs:
        v = (W8[None, :] * Wx[tb]).sum(axis=1)
        out = v if out is None else np.minimum(out, v)
    return out

def density(n):
    d = None
    for lv in range(1, n + 1):
        M = 3 ** lv; new = np.zeros(M); y = np.arange(M, dtype=np.int64)
        for a in range(1, AMAX + 1):
            t = (pow(2, a, 3 * M) * y - 1) % (3 * M); ok = t % 3 == 0
            new[ok] += 2.0 ** -a * (d[(t[ok] // 3) % (M // 3)] if lv > 1 else 1.0)
        d = new
    u = np.arange(3 ** n) % 3 != 0
    return np.where(u, d / d[u].mean(), np.inf)

if sys.argv[1] == "game":
    K0, K1 = int(sys.argv[2]), int(sys.argv[3]); ITERS = int(sys.argv[4]) if len(sys.argv) > 4 else 300
    for k in range(K0, K1 + 1):
        units, tabs = tables(k)
        W = np.ones(len(units)); rho = None
        for it in range(ITERS):
            TW = T(W, tabs); rho = TW.sum() / W.sum(); W = TW / TW.max()
        cert = float(np.min(T(W, tabs) / W))
        print(f"k={k:2d} types={len(units)} rho~{rho:.6f} certified>={cert:.6f} beta<={1 + math.log(1 / cert) / math.log(3):.4f} "
              f"1-rho={1 - cert:.4f}", flush=True)
        del tabs
else:
    K, NMAX = int(sys.argv[2]), int(sys.argv[3])
    units, tabs = tables(K)
    W = density(K)[units]                      # W_K = D_K exactly
    for n in range(K + 1, NMAX + 1):
        W = T(W, tabs)
        D = density(n); m = 3 ** K
        trueMin = np.array([D[r::m].min() for r in units])
        viol = int((W > trueMin * (1 + 1e-9)).sum())
        print(f"K={K} n={n}: violations {viol}/{len(units)}; min W={W.min():.5f} vs true min D={trueMin.min():.5f}; "
              f"median ratio W/trueMin={float(np.median(W / trueMin)):.3f}", flush=True)
