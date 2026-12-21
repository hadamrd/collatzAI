"""e292: statement audit of LEAN BetOverlap (D2_exceptional, Qgm_overlap, serg_pair, KD2_gt_one).

(1) serg_pair: for g = D2 mod 3^N, the words (1,3,c+1,w) and (3,2,c,w) have equal serg mod 3^N, for random tails w.
    Wrong variant W1 (must fail): (1,3,c,w) vs (3,2,c,w) (unequal totals).  W2: g = 2 (no relation).
(2) Qgm_overlap with exact fractions: Qgm(n+3) >= 27((sum_{a<L} P^2)^3 + 2 sum_c P1P3P(c+1)P3P2Pc) Qgm(n), finite letters
    L, theta = 1/2 and 501/1000, n = 0..3, g = D2 mod 3^(n+3).  Wrong variant W3: the same bound with the pair term
    doubled again (4x) must fail somewhere, W4: the bound at g = 2 with the pair term must fail (no collision).
(3) KD2(theta) > 1 on (1/2, 0.501] and the margin; KD2(0.5015) also > 1? (statement is conservative).
Usage: python e292_overlap_audit.py
"""
from fractions import Fraction as Fr
import random, itertools
N = 12; M = 3**N
D2 = 2433713 % 3**19

def serg(g, n, w):
    m = 3**n; h = pow(g, -1, m); S = 0; tot = 0
    for i in range(n): S += w[i]; tot = (tot + pow(3, i, m)*pow(h, S, m)) % m
    return tot
random.seed(1); bad = [0, 0, 0]; cnt = 0
for n in range(3, 10):
    for _ in range(200):
        c = random.randint(1, 6); w = [random.randint(1, 5) for _ in range(n - 3)]
        g = D2 % 3**n
        bad[0] += serg(g, n, [1, 3, c+1] + w) != serg(g, n, [3, 2, c] + w)
        bad[1] += serg(g, n, [1, 3, c] + w) != serg(g, n, [3, 2, c] + w)
        bad[2] += serg(2, n, [1, 3, c+1] + w) != serg(2, n, [3, 2, c] + w)
        cnt += 1
print(f"(1) serg_pair: {bad[0]} failures / {cnt};  W1 (unequal totals) differs {bad[1]}/{cnt};  W2 (g=2) differs {bad[2]}/{cnt}")

def syrg(g, L, P, n):
    f = {0: Fr(1)}
    for m in range(1, n+1):
        mod = 3**m; new = {}
        for x in range(mod):
            s = Fr(0)
            for a in range(L):
                t = pow(g, a, mod) * x % mod
                if t % 3 == 1: s += P[a] * f.get(t // 3, Fr(0))
            if s: new[x] = s
        f = new
    return f
def Q(g, L, P, n): return 3**n * sum(v*v for v in syrg(g, L, P, n).values())
L = 7
for th in (Fr(1, 2), Fr(501, 1000)):
    P = [Fr(0)] + [(1-th)*th**(a-1) for a in range(1, L)]
    C = [c for c in (1, 2, 3) if c + 1 < L]
    pair = sum(P[1]*P[3]*P[c+1]*P[3]*P[2]*P[c] for c in C)
    K = 27*(sum(p*p for p in P)**3 + 2*pair); K4 = 27*(sum(p*p for p in P)**3 + 4*pair*10)
    for n in range(0, 3):
        gD = D2 % 3**(n+3)
        lhs = K*Q(gD, L, P, n); rhs = Q(gD, L, P, n+3)
        w4 = K*Q(2, L, P, n) <= Q(2, L, P, n+3)
        w3 = K4*Q(gD, L, P, n) <= rhs
        print(f"(2) theta={float(th)} n={n}: K Q_n = {float(lhs):.6f} <= Q_(n+3) = {float(rhs):.6f}: {lhs <= rhs};"
              f"  W4 (g=2) holds: {w4};  W3 (pair x20) holds: {w3}")
def KD2(t):
    P = [0] + [(1-t)*t**(a-1) for a in range(1, 8)]
    return 27*(sum(p*p for p in P)**3 + 2*sum(P[1]*P[3]*P[c+1]*P[3]*P[2]*P[c] for c in (1, 2, 3)))
print("(3) KD2:", {t: round(KD2(t), 5) for t in (0.5, 0.5005, 0.501, 0.5015, 0.502)})
