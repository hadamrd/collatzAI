"""Audit of ETao/ETaoLimit (Tao's Lemma 1.12 in Lean). Exact Fractions, literal transcriptions.
ser n a = sum_{i<n} 3^i * inv2^(a_0+...+a_i) mod 3^n ;  lawK P K n x = sum_{w in [0,K)^n} prod P(w_i) [ser n w = x].
(a) syr K P n x == lawK P K n x for random rational weights, n<=3, K<=5, all x.
(b) wrong variants must differ: flipped index (X-law: sum 3^i 2^-(a_i+..+a_{n-1})), 2 instead of 2^{-1}.
(c) ser_reduce: ser (n+k) a mod 3^n == ser n a.
(d) Geom(1/2) word sums, letters <= Kmax, approach syr(Lh n, Pfold) from below (tao_law_hasSum)."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
import random
random.seed(7)
def syr_f(K, P):
    @lru_cache(None)
    def syr(n, x):
        if n == 0: return F(int(x == 0))
        M = 3 ** n; s = F(0)
        for a in range(K):
            t = pow(2, a, M) * x % M
            if t % 3 == 1: s += P[a] * syr(n - 1, t // 3)
        return s
    return syr
def ser(n, w, variant=None):
    M = 3 ** n
    if M == 1: return 0
    inv = pow(2, -1, M)
    if variant == "two": inv = 2
    s = 0
    for i in range(n):
        e = sum(w[:i + 1]) if variant != "flip" else sum(w[i:])
        s += pow(3, i, M) * pow(inv, e, M)
    return s % M
def lawK(P, K, n, variant=None):
    law = [F(0)] * (3 ** n)
    for w in product(range(K), repeat=n):
        p = F(1)
        for a in w: p *= P[a]
        law[ser(n, w, variant)] += p
    return law
bad = 0
for trial in range(4):
    K = random.randint(2, 5)
    P = [F(random.randint(0, 9), random.randint(1, 9)) for _ in range(K)]
    syr = syr_f(K, P)
    for n in range(0, 4):
        L = lawK(P, K, n); S = [syr(n, x) for x in range(3 ** n)]
        ok = L == S; bad += not ok
        dflip = lawK(P, K, n, "flip") != S; dtwo = lawK(P, K, n, "two") != S
        print(f"K={K} P={[str(p) for p in P]} n={n}: syr==lawK {ok}; flip differs {dflip}; '2 not 1/2' differs {dtwo}")
# (c)
for _ in range(200):
    n = random.randint(1, 4); k = random.randint(0, 3); w = [random.randint(0, 30) for _ in range(n + k)]
    bad += ser(n + k, w) % 3 ** n != ser(n, w[:n])
print("ser_reduce checks ok" if bad == 0 else "FAIL")
# (d) Geom(1/2)
for n in (1, 2, 3):
    L = 2 * 3 ** (n - 1)
    Pf = [F(1, 2 ** L - 1)] + [F(2 ** (L - a), 2 ** L - 1) for a in range(1, L)]
    tgt = [syr_f(L, Pf)(n, x) for x in range(3 ** n)]
    for K in (4, 8, 12):
        G = [F(0)] + [F(1, 2 ** a) for a in range(1, K)]
        lw = lawK(G, K, n)
        gap = max(t - v for t, v in zip(tgt, lw)); below = all(v <= t for t, v in zip(tgt, lw))
        print(f"Geom n={n} K={K}: max(limit - wordsum) = {float(gap):.3e}, from below {below}")
        bad += not below
print("BAD", bad)
