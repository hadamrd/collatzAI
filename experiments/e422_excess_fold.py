"""e422: CONJ E test (wall.md 7.4): does frozen excess phi'(D_K) - K >= t force a fold (walk value Z_i = 0 mod 2*3^m, m ~ t)?
Exhaustive over prefix pairs (distinct first letters) with letters <= LMAX at length K; keeps those flat to depth K at a root
ball (shell s) and tabulates (excess, max v3 over even nonzero Z_i) with exact probability weights at THETA.
Usage: python e422_excess_fold.py THETA S K LMAX
"""
import sys, itertools
from math import comb
from collections import defaultdict
th, s, K, LM = float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
J = 8; P = K + 3 * J + 10; MOD = 3 ** P
def v3(x):
    x %= MOD
    if x == 0: return P
    k = 0
    while x % 3 == 0: x //= 3; k += 1
    return k
def v3i(x):
    k = 0
    while x % 3 == 0: x //= 3; k += 1
    return k
centres = [c for c in range(3 ** (s + 1)) if c % 3 == 2 and v3i(c + 1) == s]
def comps(S, Sp, c):
    return [v3((k + 1) * sum(3 ** i * (comb(a, k + 1) * pow(c, a - k - 1, MOD) * (a > k) - comb(b, k + 1) * pow(c, b - k - 1, MOD) * (b > k))
                          for i, (a, b) in enumerate(zip(S, Sp)))) for k in range(J)]
p = lambda a: (1 - th) * th ** (a - 1)
tab = defaultdict(float); cnt = defaultdict(int); ex_examples = []
for w in itertools.product(range(1, LM + 1), repeat=K):
    S = list(itertools.accumulate(w)); pw = 1.0
    for a in w: pw *= p(a)
    for wp in itertools.product(range(1, LM + 1), repeat=K):
        if wp[0] == w[0]: continue
        Sp = list(itertools.accumulate(wp))
        best = -1
        for c in centres:
            vs = comps(S, Sp, c); g = min(v + k * (s + 1) for k, v in enumerate(vs)); best = max(best, g)
        if best < K: continue
        ex = best - K
        Z = [a - b for a, b in zip(S, Sp)]
        fold = max((v3i(z) for z in Z if z != 0 and z % 2 == 0), default=-1)
        pp = pw
        for b in wp: pp *= p(b)
        tab[(min(ex, 9), fold)] += pp; cnt[(min(ex, 9), fold)] += 1
        if ex >= 2 and len(ex_examples) < 12: ex_examples.append((ex, w, wp, Z))
print(f"theta={th} s={s} K={K} letters<={LM}: flat-to-K prefixes by (excess, max v3 of even Z):")
for k in sorted(tab): print(f"  excess={k[0]} fold={k[1]:2d}: count={cnt[k]:6d} weight={tab[k]:.3e}")
for e in ex_examples: print("  example excess", e[0], "w", e[1], "w'", e[2], "Z", e[3])
