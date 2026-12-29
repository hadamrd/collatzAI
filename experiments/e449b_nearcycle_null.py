"""e449b: near-cycle count |m_v - c_v/|D|| < X against a shuffled null (m permuted across words), small-m counts, gcd(c,|D|)>1 fraction; shapes L=19..24 (duality.md section 1, B3; was a scratch script, committed after review)."""
import math, itertools, random
import numpy as np
random.seed(1)
print(" L  k side  W        X/3^k scale:  near(|m-c/|D||<X)/(2XW/3^k) at X = 3^k W^-a, a=0.6 0.8 1.0 | shuffled null a=0.8 1.0 | small-m (m<X) a=0.8 | gcd(c,|D|)>1 frac")
for L, k in [(19, 12), (20, 12), (21, 13), (22, 13), (22, 14), (23, 14), (23, 15), (24, 15), (24, 16)]:
    D = 2 ** L - 3 ** k; Dm = abs(D); M = 3 ** k; inv = pow(Dm % M, -1, M); W = math.comb(L - 1, k - 1)
    cs = []
    for rest in itertools.combinations(range(1, L), k - 1):
        c = 0
        for j in (0,) + rest: c = 3 * c + 2 ** j
        cs.append(c)
    cs = np.array(cs, dtype=object)
    m = np.array([int(c) * inv % M for c in cs], dtype=float); tgt = np.array([int(c) / Dm for c in cs])
    perm = np.random.default_rng(1).permutation(len(m))
    out = []
    for a in (0.6, 0.8, 1.0):
        X = M * W ** (-a); out.append((np.abs(m - tgt) < X).sum() / (2 * X * W / M))
    nul = []
    for a in (0.8, 1.0):
        X = M * W ** (-a); nul.append((np.abs(m[perm] - tgt) < X).sum() / (2 * X * W / M))
    X = M * W ** (-0.8); sm = (m < X).sum() / (X * W / M)
    g = np.mean([math.gcd(int(c), Dm) > 1 for c in cs[:20000]])
    print(f"{L:2d} {k:2d}  {'+1' if D > 0 else '-1'} {W:8d}        " + ' '.join(f'{x:7.3f}' for x in out) + "   | " + ' '.join(f'{x:6.3f}' for x in nul) + f"  | {sm:6.3f}  | {g:.3f}", flush=True)
