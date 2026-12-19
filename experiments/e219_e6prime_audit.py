"""E6' audit (ELink.syr_link): truncated Tao recursion syr K G n -> syr L (Pfold L) n when 2^L = 1 mod 3^n.
Exact Fractions. Wrong variants: (i) L violating 2^L = 1 mod 3^n (limit is a different law);
(ii) letter 0 included in G (G 0 = 1): limit is not the headline law."""
from fractions import Fraction as F
from functools import lru_cache
def mk(L, P):
    @lru_cache(None)
    def syr(n, x):
        if n == 0: return F(1) if x == 0 else F(0)
        M = 3 ** n; s = F(0)
        for a in range(L):
            t = pow(2, a, M) * x % M
            if t % 3 == 1: s += P(a) * syr(n - 1, t // 3)
        return s
    return syr
G = lambda a: F(0) if a == 0 else F(1, 2 ** a)
G1 = lambda a: F(1, 2 ** a)            # wrong variant: letter 0 included
def pfold(L): return lambda a: F(1, 2 ** L - 1) if a == 0 else (F(2 ** (L - a), 2 ** L - 1) if a < L else F(0))
bad = 0
for n, L in ((1, 2), (2, 6), (3, 18), (2, 12)):
    tgt = mk(L, pfold(L))
    for K in (6, 18, 36, 54):
        s = mk(K, G)
        err = max(abs(tgt(n, x) - s(n, x)) for x in range(3 ** n))
        tail = F(1, 2 ** (K - 1))       # mass of letters >= K
        ok = all(s(n, x) <= tgt(n, x) for x in range(3 ** n)) and err <= n * tail
        bad += not ok
        print(f"n={n} L={L} K={K}: max|syr_K - syr_L| = {float(err):.3e}  (<= n*tail {float(n*tail):.1e}, below limit: {ok})")
# (i) L = 2 at n = 2: 2^2 = 4 != 1 mod 9. The truncated recursion converges to the L=6 law, not the L=2 law.
s = mk(60, G); w2 = mk(2, pfold(2)); w6 = mk(6, pfold(6))
d2 = max(abs(s(2, x) - w2(2, x)) for x in range(9)); d6 = max(abs(s(2, x) - w6(2, x)) for x in range(9))
print(f"variant (i) n=2: dist to L=2 law {float(d2):.3e} (should be large), to L=6 law {float(d6):.3e}")
bad += not (d2 > 1e-2 and d6 < 1e-15)
# (ii) letter 0 included: mass exceeds 1, so it cannot converge to the probability law
s1 = mk(40, G1); m = sum(s1(2, x) for x in range(9))
print(f"variant (ii) letter 0 included: level-2 mass {float(m):.4f} != 1")
bad += abs(m - 1) < 1e-3
print("BAD", bad)
