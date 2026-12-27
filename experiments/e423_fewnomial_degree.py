"""e423: CONJ F' test (wall.md 7.5).  Root-ball Weierstrass degree of D' (radius 3^-(s+1), shell s) for the 2K-nomial D_K,
against the fold profile max over i of v3(Z_i) (Z_i even, nonzero).  Prediction: degree <= poly(K) + sum 3^(v3(Z_i)-c);
pure folds (first-letter difference 2*3^m) must show degree growing like 3^m (control that the cyclotomic part is real).
Usage: python e423_fewnomial_degree.py THETA S NMC
"""
import sys, random
from math import comb
from collections import defaultdict
th, s, NMC = float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]); random.seed(13)
J = 40; P = 60; MOD = 3 ** P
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
def rootdeg(S, Sp):
    best = 0
    for c in centres:
        vd = [v3((k + 1) * sum(3 ** i * (comb(a, k + 1) * pow(c, a - k - 1, MOD) * (a > k) - comb(b, k + 1) * pow(c, b - k - 1, MOD) * (b > k))
                              for i, (a, b) in enumerate(zip(S, Sp)))) for k in range(J)]
        m = min(v + k * (s + 1) for k, v in enumerate(vd)); best = max(best, max(k for k, v in enumerate(vd) if v + k * (s + 1) == m))
    return best
def letter():
    a = 1
    while random.random() < th: a += 1
    return a
acc = lambda w: [sum(w[:i + 1]) for i in range(len(w))]
print("pure folds (w = (1, rest), w' = (1 + 2*3^m, same rest)), K = 6:")
for m in range(0, 4):
    degs = []
    for _ in range(30):
        rest = [letter() for _ in range(5)]; w = [1] + rest; wp = [1 + 2 * 3 ** m] + rest
        degs.append(rootdeg(acc(w), acc(wp)))
    print(f"  m={m} (diff {2*3**m}): root D'-degree min/mean/max = {min(degs)}/{sum(degs)/len(degs):.1f}/{max(degs)}")
for K in (3, 6, 10):
    tab = defaultdict(lambda: [0, 0, 0.0])
    for _ in range(NMC):
        w = [letter() for _ in range(K)]; wp = [letter() for _ in range(K)]
        if w[0] == wp[0]: continue
        S, Sp = acc(w), acc(wp); d = rootdeg(S, Sp)
        f = max((v3i(a - b) for a, b in zip(S, Sp) if a != b and (a - b) % 2 == 0), default=-1)
        t = tab[f]; t[0] += 1; t[1] = max(t[1], d); t[2] += d
    print(f"K={K}: fold class -> (count, max deg, mean deg):", {f: (c, mx, round(sm / c, 2)) for f, (c, mx, sm) in sorted(tab.items())})
