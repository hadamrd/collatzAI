"""Exp 84: falsification test of the 'rho_k ~ 1 - 1/k' pattern (Exp 82/83) across (2, p) pairs and theta.
Law: p_n(x) = sum_a P(a) p_{n-1}((2^a x - 1)/p), P(a) = (1-theta) theta^(a-1), units mod p^n.
Normalized D_n = (p-1) p^(n-1) p_n satisfies D_n(x) = p * sum_a P(a) D_{n-1}(pre_a x).
Relaxed game at horizon k: types = units mod p^k, adversary picks one of p lifts mod p^(k+1);
letters truncated at A (theta^A < 1e-12; dropping nonneg terms keeps the lower bound valid).
Prints rho_k (certified min ratio of T v / v for the power-iteration v), k*(1-rho_k), the implied bound
beta <= 1 + log(1/rho_k)/log p, and the TRUE per-level decay of min D_n for comparison.
Thin phase (H(letters) < log p): the true min decays exponentially, so rho_k must stay below that rate --
if k*(1-rho_k) ~ const appeared there too, the 1/k pattern would be an artifact.
Usage: python e84_relaxed_game_p.py p theta KMAX NTRUE"""
import sys
import math
import numpy as np

p = int(sys.argv[1]); th = float(sys.argv[2]); KMAX = int(sys.argv[3]); NTRUE = int(sys.argv[4])
A = int(math.ceil(12 / -math.log10(th)))
P = np.array([(1 - th) * th ** (a - 1) for a in range(1, A + 1)])
H = -sum(q * math.log(q) for q in P if q > 0)
print(f"p={p} theta={th} letters A={A} Shannon H={H:.4f} vs log p={math.log(p):.4f} -> "
      f"{'THICK (H > log p)' if H > math.log(p) else 'THIN (H < log p)'}", flush=True)

# true minimum decay
d = None
for n in range(1, NTRUE + 1):
    M = p ** n; new = np.zeros(M); y = np.arange(M, dtype=np.int64)
    for a in range(1, A + 1):
        t = (pow(2, a, p * M) * y - 1) % (p * M); ok = t % p == 0
        new[ok] += P[a - 1] * (d[(t[ok] // p) % (M // p)] if n > 1 else 1.0)
    d = new
    u = y % p != 0; D = d[u] / d[u].mean(); mn = float(D.min())
    if n > 1:
        print(f"  true: n={n:2d} min D={mn:.4e}  per-level ratio={mn / prev:.4f}", flush=True)
    prev = mn

wp = p * P
for k in range(1, KMAX + 1):
    m = p ** k; M = p * m
    units = np.array([r for r in range(m) if r % p], dtype=np.int64)
    idx = -np.ones(m, dtype=np.int64); idx[units] = np.arange(len(units))
    pw = np.array([pow(2, a, M) for a in range(1, A + 1)], dtype=np.int64)
    tabs = []
    for j in range(p):
        s = (units + j * m)[:, None]
        t = (pw[None, :] * s - 1) % M
        valid = t % p == 0
        tabs.append(np.where(valid, idx[np.where(valid, (t // p) % m, 0)], -1))
    def T(W):
        Wx = np.append(W, 0.0)
        out = None
        for tb in tabs:
            v = (wp[None, :] * Wx[tb]).sum(1); out = v if out is None else np.minimum(out, v)
        return out
    W = np.ones(len(units))
    for _ in range(400):
        TW = T(W); W = TW / TW.max()
    rho = float(np.min(T(W) / W))
    print(f"k={k} types={len(units)} rho_k={rho:.6f} k*(1-rho)={k * (1 - rho):.4f} "
          f"beta<={1 + math.log(1 / rho) / math.log(p):.4f}", flush=True)
    del tabs
