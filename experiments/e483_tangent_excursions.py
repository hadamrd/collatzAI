"""e483: closed excursions of order k at h = -1 (tangent pairs, paper/tangent_pairs_course.md, ideas I91).

Claim checked: G_1(theta_c) = 1 - A(theta_c) at theta_c = 0.500242, i.e. the renewal threshold
A + G_1 = 1 sits where the -1 renewal crosses (e393/e398 put it in (0.50024, 0.50025)).
Check: DFS over pairs of letters (a_i, a'_i), first letters different; keep the pair only while the
partial moment sums T_j = sum_i 3^i((-1)^S_i C(S_i,j) - (-1)^S'_i C(S'_i,j)), j <= k, vanish mod 3^{L+1};
record a closed excursion at the first step where S = S' and all T_j = 0 exactly.
Weight 3^L prod P(a_i)P(a'_i). Branches with weight < eps are cut, so each output is a LOWER bound
for G_k; convergence in eps is read off by running a decreasing sequence of eps. Letters <= 30.
Usage: python3 e483_tangent_excursions.py K[,K2] THETA[,THETA2] EPS
"""
from math import comb
sys.setrecursionlimit(10000)
def G(k, th, AMAX=30, eps=1e-13):
    p = [0] + [(1 - th) * th ** (a - 1) for a in range(1, AMAX + 1)]
    tot = [0.0]; cnt = [0]; ex = []
    def dfs(L, S, Sp, T, w):
        for a in range(1, AMAX + 1):
            for b in range(1, AMAX + 1):
                if L == 0 and a == b: continue
                w2 = w * 3 * p[a] * p[b]
                if w2 < eps: continue
                S2, Sp2 = S + a, Sp + b
                sg, sgp = (-1) ** S2, (-1) ** Sp2
                T2 = [T[j] + 3 ** L * (sg * comb(S2, j) - sgp * comb(Sp2, j)) for j in range(k + 1)]
                m = 3 ** (L + 1)
                if any(t % m for t in T2): continue
                if S2 == Sp2 and all(t == 0 for t in T2):
                    tot[0] += w2; cnt[0] += 1
                    if len(ex) < 5 or w2 > ex[-1][0]:
                        ex.append((w2, L + 1)); ex.sort(reverse=True); del ex[5:]
                    continue
                dfs(L + 1, S2, Sp2, T2, w2)
    dfs(0, 0, 0, [0] * (k + 1), 1.0)
    return tot[0], cnt[0], ex
EPS = float(sys.argv[3]) if len(sys.argv) > 3 else 1e-13
for th in [float(t) for t in sys.argv[2].split(',')]:
    for k in map(int, sys.argv[1].split(',')):
        A2 = 3 * (1 - th) / (1 + th)
        g, c, ex = G(k, th, eps=EPS)
        print("  top excursions (weight, length):", [(f"{w:.2e}", L) for w, L in ex])
        print(f"eps={EPS} theta={th} order k={k}: G_k = {g:.6e} ({c} closed excursions)  1-A2 = {1-A2:.6e}  A2+G = {A2+g:.6f}", flush=True)
