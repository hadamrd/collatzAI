"""Exp 9b: exact enumeration (three-gap theorem) of ALL admissible shapes k <= K for the min+size squeeze.
delta(k) = {k beta}, beta = -log2 3 mod 1.  Admissible <=> delta <= log2(1 + Xmax(k)/(3M)), Xmax(k) = k/(2 ln 2).
Validated against brute force for small M."""
import sys, os, math, json
import mpmath as mp
import numpy as np
sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
mp.mp.dps = 60
ALPHA = mp.log(3, 2); BETA = mp.ceil(ALPHA) - ALPHA; LN2 = mp.log(2)

def gaps(eps):
    """smallest ga with {ga beta} < eps (value u) and smallest gb with {gb beta} > 1-eps (value 1-w)."""
    gp, p, gn, n = 1, BETA, 0, mp.mpf(1)
    ga = gb = None
    while ga is None or gb is None:
        if p < eps and ga is None: ga, u = gp, p
        if n < eps and gb is None and gn > 0: gb, w = gn, n
        if p > n: gp, p = gp + gn, p - n
        else:     gn, n = gn + gp, n - p
    return ga, u, gb, w

def returns(K, eps):
    """all k in [1, K] with {k beta} < eps, by three-gap stepping from k = 0."""
    ga, u, gb, w = gaps(eps)
    k, x, out = 0, mp.mpf(0), []
    while True:
        opts = []
        if x + u < eps: opts.append((ga, x + u))
        if x - w >= 0:  opts.append((gb, x - w))
        if not opts:    opts.append((ga + gb, x + u - w))
        g, x = min(opts)
        k += g
        if k > K: return out
        out.append((k, x))

def thresh(k, M): return mp.log(1 + (k / (2 * LN2)) / (3 * M), 2)

def admissible_upto(K, M, kmin=1):
    res, lo = [], max(1, kmin)
    while lo <= K:
        hi = min(K, 2 * lo)
        for k, x in returns(hi, thresh(hi, M)):
            if k >= lo and (k < hi or hi == K or k == hi) and x <= thresh(k, M) and k not in {r[0] for r in res[-5:]}:
                res.append((k, x))
        lo = hi + 1
    return sorted(set(res))

# validation
M = mp.mpf(2) ** 22; K = 200_000
kk = np.arange(1, K + 1, dtype=np.float64)
d = np.ceil(kk * math.log2(3)) - kk * math.log2(3)
brute = set(int(x) for x in kk[d <= np.log2(1 + kk / (2 * math.log(2)) / (3 * float(M)))])
got = set(k for k, _ in admissible_upto(K, M))
print(f"validation M=2^22 k<=2e5: brute {len(brute)}, three-gap {len(got)}, missing {sorted(brute-got)[:5]}, extra {sorted(got-brute)[:5]}")

M = mp.mpf(2) ** 71
rows = []
for k, x in admissible_upto(3 * 10**13, M, kmin=10**9):
    B = k / (2 * LN2) - 3 * (mp.power(2, x) - 1) * M
    rows.append(dict(k=k, L=int(mp.ceil(k * ALPHA)), delta=float(x), B_over_k=float(B / k)))
bk = [r['B_over_k'] for r in rows]
print(f"M=2^71, 1e9 <= k <= 3e13: {len(rows)} admissible shapes")
for r in rows[:6]: print(f"   k={r['k']:,}  L={r['L']:,}  B/k={r['B_over_k']:.4f}")
print(f"   B/k: min {min(bk):.4f}, 1% quantile {np.percentile(bk,1):.4f}, median {np.median(bk):.4f};"
      f" fraction with B/k < 0.01: {np.mean(np.array(bk) < 0.01):.2e}")
json.dump(rows, open(os.path.join(HERE, 'data', 'e9b_results.json'), 'w'))
