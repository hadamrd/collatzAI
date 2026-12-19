"""E3 audit: fold invariance syr(mL, Pfold mL) n == syr(L, Pfold L) n iff 2^L = 1 mod 3^n (independent: offset formula)."""
from fractions import Fraction as Fr
from itertools import product
def pf(L, a):
    if L == 0: return Fr(0)
    r = L if a == 0 else a
    return Fr(2 ** (L - r), 2 ** L - 1)
def law(n, L):
    M = 3 ** n; inv2 = pow(2, -1, M); p = [Fr(0)] * M
    if L == 0: return p if n > 0 else [Fr(1)]
    for w in product(range(L), repeat=n):
        wt = Fr(1); A = 0; y = 0
        for i, a in enumerate(w):
            wt *= pf(L, a); A += a; y = (y + pow(3, i, M) * pow(inv2, A, M)) % M
        p[y] += wt
    return p
for (n, L, m) in [(1, 2, 2), (1, 2, 3), (2, 6, 2), (2, 6, 3), (3, 18, 2), (1, 4, 2), (2, 12, 2)]:
    ok = law(n, m * L) == law(n, L); cond = pow(2, L, 3 ** n) == 1 % 3 ** n
    print(f"n={n} L={L} m={m}: 2^L=1 mod 3^n: {cond}; laws equal: {ok}")
print("wrong variants (must differ):")
for (n, L, m) in [(1, 1, 2), (2, 2, 3), (2, 3, 2), (2, 4, 2)]:
    ok = law(n, m * L) == law(n, L); cond = pow(2, L, 3 ** n) == 1 % 3 ** n
    print(f"n={n} L={L} m={m}: 2^L=1 mod 3^n: {cond}; laws equal: {ok}")
print(f"L'=0 (L | 0): law(1,0) == law(1,2)? {law(1, 0) == law(1, 2)}")
