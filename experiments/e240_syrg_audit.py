"""e240: statement audit for BetDefs (orders 13 item 1, step A0+A1).
(1) syrg g L P n x (Lean recursion, transcribed) equals the law of Y_g = sum_{i<n} 3^i g^{-(a_1+..+a_{i+1})} mod 3^n
    computed directly from words (letters a in [0,L), weights P), for g in {2, 5, 8, 11} (minus half) and 4, 7 (plus half).
(2) Q_{n+1} = 3 sum P^2 Q_n + X_n with X_n >= 0 (exact Fractions).
Wrong variants (must fail): (W1) multiplier g = 3 (not coprime): mass not preserved; (W2) child g^a x / 3 without
the validity filter (or with filter = 2): law differs from direct."""
from fractions import Fraction as F
from itertools import product

def syrg(g, L, P, n, x, filt=1):
    if n == 0: return F(1) if x == 0 else F(0)
    M = 3 ** n; s = F(0)
    for a in range(L):
        t = pow(g, a) * x % M
        if t % 3 == filt: s += P[a] * syrg(g, L, P, n - 1, t // 3, filt)
    return s

def direct(g, L, P, n):
    M = 3 ** n; law = [F(0)] * M; ginv = pow(g, -1, M)
    for w in product(range(L), repeat=n):
        y = 0; S = 0; wt = F(1)
        for i, a in enumerate(w):
            S += a; y += 3 ** i * pow(ginv, S, M); wt *= P[a]
        law[y % M] += wt
    return law

L = 4; P = [F(1, 10), F(2, 5), F(3, 10), F(1, 5)]
bad = 0
for g in (2, 5, 8, 11, 4, 7):
    for n in range(0, 4):
        d = direct(g, L, P, n)
        rec = [syrg(g, L, P, n, x) for x in range(3 ** n)]
        bad += d != rec
    Q = lambda n: 3 ** n * sum(syrg(g, L, P, n, x) ** 2 for x in range(3 ** n))
    for n in range(0, 3):
        X = Q(n + 1) - 3 * sum(p * p for p in P) * Q(n)
        bad += X < 0
print("law = direct and X >= 0 over g in {2,5,8,11,4,7}, n <= 3: BAD =", bad)
m3 = sum(syrg(3, L, P, 2, x) for x in range(9))
print("W1 g=3: mass at n=2 =", m3, "(must differ from 1):", m3 != 1)
d = direct(5, L, P, 3); w2 = [syrg(5, L, P, 3, x, filt=2) for x in range(27)]
print("W2 wrong filter: law differs from direct:", d != w2)
