"""e484: closed excursions of order k at h = -1, faster DFS, for theta^(2) (paper/tangent_pairs_course.md, I91).

Same object as e483: pairs of words, first letters different, kept while the partial moment sums
T_j = sum_i 3^i((-1)^S_i C(S_i,j) - (-1)^S'_i C(S'_i,j)), j <= k, vanish mod 3^{L+1}; a closed excursion
is the first step with S = S' and all T_j = 0. Weight 3^L prod P(a_i)P(a'_i) (L = number of letter pairs).
Changes vs e483: letter loops break at the weight cut (p is decreasing), (-1)^S C(S,j) cached, and
one run at the smallest cut reports partial sums for every larger cut (each excursion's weight is
stored). Control: k = 1 must reproduce e483 (e.g. 6.026364e-04 at cut 1e-8, theta = 0.500242).
Usage: python3 e484_tangent_order2.py K THETA EPS_MIN [AMAX]
"""
import sys
from math import comb
sys.setrecursionlimit(100000)
k = int(sys.argv[1]); th = float(sys.argv[2]); eps = float(sys.argv[3])
AMAX = int(sys.argv[4]) if len(sys.argv) > 4 else 60
p = [0.0] + [(1 - th) * th ** (a - 1) for a in range(1, AMAX + 1)]
cache = {}
def sc(S):
    v = cache.get(S)
    if v is None:
        sg = -1 if S & 1 else 1
        v = cache[S] = [sg * comb(S, j) for j in range(k + 1)]
    return v
found = []   # (weight, L, word, word')
nodes = [0]
def dfs(L, S, Sp, T, w, wa, wb):
    nodes[0] += 1
    m = 3 ** (L + 1); pw = 3 ** L
    for a in range(1, AMAX + 1):
        wA = w * 3 * p[a]
        if wA * p[1] < eps: break
        S2 = S + a; cA = sc(S2)
        for b in range(1, AMAX + 1):
            if L == 0 and a == b: continue
            w2 = wA * p[b]
            if w2 < eps: break
            Sp2 = Sp + b; cB = sc(Sp2)
            ok = True; T2 = []
            for j in range(k + 1):
                t = T[j] + pw * (cA[j] - cB[j])
                if t % m: ok = False; break
                T2.append(t)
            if not ok: continue
            if S2 == Sp2 and not any(T2):
                found.append((w2, L + 1, wa + (a,), wb + (b,)))
                continue
            dfs(L + 1, S2, Sp2, T2, w2, wa + (a,), wb + (b,))
dfs(0, 0, 0, [0] * (k + 1), 1.0, (), ())
A = 3 * (1 - th) / (1 + th)
print(f"k={k} theta={th} eps_min={eps:g} AMAX={AMAX}: {len(found)} excursions, {nodes[0]} nodes, 1-A={1-A:.6e}")
cut = 1.0
while cut >= eps * 0.999:
    g = sum(w for w, *_ in found if w >= cut); c = sum(1 for w, *_ in found if w >= cut)
    print(f"  cut {cut:.0e}: G_{k} = {g:.6e} ({c})")
    cut /= 10
found.sort(reverse=True)
for w, L, u, v in found[:8]:
    print(f"  w={w:.3e} L={L} {u} vs {v}")
