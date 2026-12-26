"""e402: Frobenius clusters. Weierstrass degree N of the collision function on the lens, against Delta = a1' - a1.
D(h) = sum_i 3^i (h^{S_i} - h^{S'_i}), h = 1/g, lens h = -1 + 3t. T_k = Taylor coefficients at -1 (half_ae_lq 7),
F(t) = D(-1+3t) = sum_k (-1)^k T_k 3^k t^k; m = min_k v3(T_k) + k, N = largest k attaining it (Weierstrass degree on Z_3).
Claim tested (CONJ before this run): for words with distinct first letters, N = 0 if Delta odd, N = 1 if Delta = 2,4 mod 6,
N = 3 if Delta = 0 mod 6 -- from 1 - h^(3m) = (1 - h^m)^3 mod 3 (Frobenius in characteristic 3).
Exact integer arithmetic. Wrong variant (must fail): 'N = 3 iff Delta = 0 mod 3' without the parity condition is
vacuous (odd Delta gives N = 0 by the parity law), so we test instead the prediction 'N = 2 occurs for 6 | Delta'.
Usage: python e402_frobenius_cluster.py [npairs=4000] [seed=1]
"""
import sys, random
from math import comb
from collections import Counter

def v3(x):
    if x == 0: return 10**9
    c = 0
    while x % 3 == 0: x //= 3; c += 1
    return c

def taylor(S, Sp, K):
    T = []
    for k in range(K + 1):
        T.append(sum(3**i * ((-1)**S[i] * comb(S[i], k) - (-1)**Sp[i] * comb(Sp[i], k)) for i in range(len(S))))
    return T

def mN(S, Sp):
    L = len(S); K = 3 * L + 6                 # m <= J <= L, so k > m never attains the min; K covers it
    T = taylor(S, Sp, K)
    vals = [v3(T[k]) + k for k in range(K + 1)]
    m = min(vals); N = max(k for k in range(K + 1) if vals[k] == m)
    return m, N

if __name__ == '__main__':
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 4000; random.seed(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
    tab = Counter(); ex = {}
    for _ in range(n):
        L = random.randint(2, 7)
        w = [random.randint(1, 13) for _ in range(L)]; wp = [random.randint(1, 13) for _ in range(L)]
        if w[0] == wp[0]: continue
        if random.random() < 0.7:                  # bias towards parity-tied pairs (the interesting ones)
            wp = [wp[0]] + [x + ((y - x) % 2) for x, y in zip(w[1:], wp[1:])]
        S = [sum(w[:i + 1]) for i in range(L)]; Sp = [sum(wp[:i + 1]) for i in range(L)]
        m, N = mN(S, Sp); d = (wp[0] - w[0]) % 6
        tab[(d, N)] += 1; ex.setdefault((d, N), (w, wp, m))
    for d in range(6):
        row = {N: c for (dd, N), c in sorted(tab.items()) if dd == d}
        print(f"Delta = {d} mod 6: N counts {row}")
    pred = {0: {3}, 1: {0}, 2: {1}, 3: {0}, 4: {1}, 5: {0}}
    bad = sum(c for (d, N), c in tab.items() if N not in pred[d])
    print("violations of the prediction:", bad)
    for k, v in ex.items():
        if k[1] not in pred[k[0]]: print("  counterexample", k, v)
