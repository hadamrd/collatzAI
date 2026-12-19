"""E2 skeptical probe: (1) Lean-mimic syr recursion, (2) UNFOLDED Tao law (letters 1..K, Geom(1/2)) by offsets,
(3) L-dependence: multiples / non-multiples of ord(2) mod 3^n."""
from fractions import Fraction as Fr
from itertools import product

def pfoldQ(L, a):  # literal transcription of Lean PfoldQ
    if a == 0: return Fr(1, 2**L - 1) if L != 1 or True else None
    if a < L: return Fr(2**(L - a), 2**L - 1)
    return Fr(0)

def syr(L, P, n, x, memo):
    if n == 0: return Fr(1) if x == 0 else Fr(0)
    k = (n, x)
    if k in memo: return memo[k]
    M = 3**n; s = Fr(0)
    for a in range(L):
        t = (2**a * x) % M
        if t % 3 == 1: s += P(a) * syr(L, P, n - 1, t // 3, memo)
    memo[k] = s; return s

def law_syr(L, n):
    memo = {}; return [syr(L, lambda a: pfoldQ(L, a), n, x, memo) for x in range(3**n)]

def law_tao_unfolded(n, K):
    # Y = sum_{i<n} 3^i 2^{-(a_1+..+a_{i+1})} mod 3^n, a_i iid P(a)=2^-a on 1..K (mass 1-2^-K each)
    M = 3**n; inv2 = pow(2, -1, M); p = [Fr(0)] * M
    for w in product(range(1, K + 1), repeat=n):
        wt = Fr(1); A = 0; y = 0
        for i, a in enumerate(w):
            wt *= Fr(1, 2**a); A += a; y = (y + 3**i * pow(inv2, A, M)) % M
        p[y] += wt
    return p

def order2(M):
    k, v = 1, 2 % M
    while v != 1 % M: v = v * 2 % M; k += 1
    return k

for n in [1, 2, 3]:
    o = order2(3**n)
    base = law_syr(2 * 3**(n - 1), n)
    assert o == 2 * 3**(n - 1)
    Q = 3**n * sum(t * t for t in base)
    print(f"n={n} ord={o} Q_n={Q} mass={sum(base)}")
    for L in [o * 2, o * 3] if n < 3 else [o * 2]:
        assert law_syr(L, n) == base, (n, L)
    print(f"   L in multiples of ord: identical law  OK")
    bad = [L for L in range(1, 2 * o + 1) if L % o != 0 and law_syr(L, n) == base]
    print(f"   non-multiples L<=2ord giving the same law: {bad}")
    K = {1: 40, 2: 24, 3: 12}[n]
    u = law_tao_unfolded(n, K)
    err = max(abs(float(a - b)) for a, b in zip(u, base))
    print(f"   unfolded Tao (letters 1..{K}) vs syr(Pfold): max|diff|={err:.3e}  (tail bound n*2^-K={n*2.0**-K:.3e})")
print("lawQ1 =", [str(t) for t in law_syr(2, 1)])
print("lawQ2 =", [str(t) for t in law_syr(6, 2)])
