"""e402b: hunt for Weierstrass degree N >= 4 (CONJ N <= 3, wall.md 4) in the power-moment coordinate.
u = -log(1-3t)/3 is an automorphism of the closed disc (u = t * (1 + 3*(...)) ), so N = largest j minimising
c_j = v3(P_j) + j - v3(j!),  P_j = sum_i 3^i [(-1)^{S_i} S_i^j - (-1)^{S'_i} S'_i^j]   (F = sum_j P_j (-3u)^j / j!).
Control: agrees with the Taylor-coefficient version of e402 on the first CTRL pairs. Search: random parity-tied pairs
with 6 | Delta, plus greedy moves keeping the pair that maximises min(c_1, c_2, c_3) - (best c_j, j >= 4).
Usage: python e402b_cluster_search.py [npairs=60000] [seed=2]
"""
import sys, random
from math import comb
sys.path.insert(0, __import__('os').path.dirname(__file__))
from e402_frobenius_cluster import mN, v3

def vfact(j):
    c = 0; q = 3
    while q <= j: c += j // q; q *= 3
    return c

def Nu(S, Sp):
    K = 3 * len(S) + 6
    c = [v3(sum(3**i * ((-1)**S[i] * S[i]**j - (-1)**Sp[i] * Sp[i]**j) for i in range(len(S)))) + j - vfact(j) for j in range(K + 1)]
    m = min(c); return m, max(j for j in range(K + 1) if c[j] == m), c

if __name__ == '__main__':
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 60000; random.seed(int(sys.argv[2]) if len(sys.argv) > 2 else 2)
    CTRL = 1500; bad = 0; hist = {}; best = None
    for it in range(n):
        L = random.randint(3, 10); a = random.randint(1, 20); D = 6 * random.choice([1, 2, 3, 4, 9, 27])
        w = [a] + [random.randint(1, 12) for _ in range(L - 1)]
        wp = [a + D] + [x + 2 * random.choice([-1, 0, 0, 1]) if x > 2 else x + 2 * random.randint(0, 1) for x in w[1:]]
        S = [sum(w[:i + 1]) for i in range(L)]; Sp = [sum(wp[:i + 1]) for i in range(L)]
        m, N, c = Nu(S, Sp)
        if it < CTRL:
            m2, N2 = mN(S, Sp); bad += (m, N) != (m2, N2)
        hist[N] = hist.get(N, 0) + 1
        gap = min(c[4:]) - min(c[:4])
        if best is None or gap < best[0]: best = (gap, w, wp, c[:8])
    print(f"control vs Taylor version: {bad} mismatches in {min(n, CTRL)}")
    print("N histogram:", dict(sorted(hist.items())))
    print("closest to N>=4: (min_{j>=4} c_j) - (min_{j<=3} c_j) =", best[0], "pair", best[1], best[2], "c_0..7", best[3])
