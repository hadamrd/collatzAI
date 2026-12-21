"""e293: director's orders 18, item 3: do the cascade's bad branches point at overlap roots?

Exhaustive over shell-1 residues g mod 3^K (g = 2 mod 3, g != 8 mod 9; Q_K depends only on g mod 3^K):
S_j(g) = sum_{k=2}^{j} log lambda_k (l2_geometry 6.6 convention), j <= K-1.
Reports: count and fraction of branches with S_j >= 0 per depth j (cascade growth / dimension estimate);
the best branches at depth K-1; for each, the 3-adic agreement depth with
  (a) the barrier -1, (b) the strongest certified overlap roots (e291, theta_c >= threshold), (c) all catalogue roots.
Control: the same agreement statistics for random shell-1 g (uniform), and the expected value by counting.
Prediction under the overlap-locus conjecture (orders 18, item 6): bad branches at theta = 0.51 approach overlap
roots with theta_c > 0.51 (only the quadratic point g^2+g+3 = 0 in the catalogue) or -1.
Usage: python e293_branches_vs_overlaps.py THETA K TOP
"""
import sys, numpy as np
from importlib.machinery import SourceFileLoader
E = SourceFileLoader('e283', 'e283_g2_layers.py').load_module()

th, K, TOP = float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
MK = 3**K
gs = [g for g in range(2, MK, 3) if g % 9 != 8]
pw, dl = E.tables(K)
bs = max(1, int(1e8 // 3**K)); S = []
for i in range(0, len(gs), bs):
    L = E.lams(E.Q_batch(gs[i:i+bs], th, K, pw, dl))     # L[:, k-1] = lambda_k, k = 1..K-1
    S.append(np.cumsum(np.log(L[:, 1:]), axis=1))         # S[:, j-2] = sum_{k=2}^{j} log lambda_k
S = np.concatenate(S); gs = np.array(gs, dtype=np.int64)
print(f"theta={th} K={K}: {len(gs)} shell-1 residues mod 3^{K}")
print(" j  #(S_j>=0)  fraction   count ratio")
prev = None
for j in range(2, K):
    c = int((S[:, j-2] >= 0).sum()); f = c/len(gs)
    print(f"{j:2d} {c:9d}  {f:.5f}   {'' if prev in (None, 0) else f'{c/prev:.3f} (x3 per level -> {3*f/pf:.3f})'}")
    prev, pf = c, f

def v3(x):
    if x == 0: return 99
    k = 0
    while x % 3 == 0: x //= 3; k += 1
    return k
roots = [(int(l.split()[0]), float(l.split()[1])) for l in open('data/e291_roots.txt')]
def agree(g, R): return max(min(v3(g - r), K) for r in R) if R else 0
sets = {'theta_c>=0.51': [r for r, t in roots if t >= 0.51], 'theta_c>=0.505': [r for r, t in roots if t >= 0.505],
        'theta_c>0.501': [r for r, t in roots if t > 0.501], 'certified(>0.5)': [r for r, t in roots if t > 0.5],
        'all': [r for r, t in roots]}
order = np.argsort(-S[:, -1])
print(f"\nbest {TOP} branches at depth {K-1}: g mod 3^{K}, S_{K-1}, agreement with -1 and with root sets")
top = [int(gs[i]) for i in order[:TOP]]
for i in order[:TOP]:
    g = int(gs[i]); print(f"{g:>8d}  S={S[i, -1]:+.4f}  v(g+1)={min(v3(g+1), K)}  " +
                         "  ".join(f"{k}:{agree(g, R)}" for k, R in sets.items() if k != 'all'))
rng = np.random.default_rng(0); ctrl = [int(g) for g in rng.choice(gs, 300, replace=False)]
print(f"\nmean agreement depth: best-{TOP} vs 300 random shell-1 residues")
for k, R in sets.items():
    if k == 'all' and len(R) > 5000: R = R  # full set: exact but slower
    a = np.mean([agree(g, R) for g in top]); b = np.mean([agree(g, R) for g in ctrl])
    print(f"  {k:16s} ({len(R):5d} roots): best {a:.2f}   random {b:.2f}")
print(f"  barrier -1: best {np.mean([min(v3(g+1), K) for g in top]):.2f}   random {np.mean([min(v3(g+1), K) for g in ctrl]):.2f}")
np.save(f"data/e293_S_t{th}_K{K}.npy", S)
