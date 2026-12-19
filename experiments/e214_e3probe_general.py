"""E3 probe (fresh auditor): direct translation of Lean `syr` recursion (not the offset formula).
Checks (1) downstream instances L n -> L (n+1) = 3 L n at level n, including x >= 3^n;
(2) a generalized fold: syr (mL) P' n = syr L (b -> sum_j P'(jL+b)) n for ARBITRARY P';
(3) sharpness: hypothesis 2^L = 1 mod 3^n vs only mod 3^(n-1)."""
from fractions import Fraction as Fr
from functools import lru_cache
import random

def pfold(L):
    return lambda a: (Fr(1, 2**L - 1) if a == 0 else (Fr(2**(L - a), 2**L - 1) if a < L else Fr(0)))

def make_syr(L, P):
    @lru_cache(None)
    def syr(n, x):
        if n == 0:
            return Fr(1) if x == 0 else Fr(0)
        M = 3**n
        s = Fr(0)
        for a in range(L):
            r = (2**a * x) % M
            if r % 3 == 1:
                s += P(a) * syr(n - 1, r // 3)
        return s
    return syr

def Lof(n):  # L n = 2*3^(n-1) with Nat truncated subtraction
    return 2 * 3**max(n - 1, 0)

# (1) downstream instances
for n in range(0, 4):
    L, L2 = Lof(n), Lof(n + 1)
    A, B = make_syr(L, pfold(L)), make_syr(L2, pfold(L2))
    xs = list(range(3**n)) + [3**n + 5, 2 * 3**(n + 1) + 7, 1000]
    ok = all(A(n, x) == B(n, x) for x in xs)
    print(f"(1) n={n}: L n={L}, L(n+1)={L2}, ratio={L2 // L}, 2^Ln=1 mod 3^n: {pow(2, L, 3**n) == 1 % 3**n}; equal at level n (incl x>=3^n): {ok}")

# (2) generalized fold with arbitrary weights
random.seed(1)
for (n, L, m) in [(1, 2, 3), (2, 6, 2), (2, 6, 3), (3, 18, 2)]:
    w = [Fr(random.randint(0, 9), random.randint(1, 9)) for _ in range(m * L)]
    Pp = lambda a, w=w: w[a] if a < len(w) else Fr(0)
    Pf = lambda b, w=w, L=L, m=m: sum((w[j * L + b] for j in range(m)), Fr(0)) if b < L else Fr(0)
    A, B = make_syr(m * L, Pp), make_syr(L, Pf)
    ok = all(A(n, x) == B(n, x) for x in range(3**n + 4))
    print(f"(2) general P': n={n} L={L} m={m}: equal: {ok}")

# (3) sharpness: L with 2^L = 1 mod 3^(n-1) but not mod 3^n
for (n, L, m) in [(2, 2, 3), (3, 6, 3), (3, 6, 2)]:
    A, B = make_syr(m * L, pfold(m * L)), make_syr(L, pfold(L))
    ok = all(A(n, x) == B(n, x) for x in range(3**n))
    print(f"(3) n={n} L={L} m={m}: 2^L=1 mod 3^n: {pow(2, L, 3**n) == 1}; equal: {ok}")

# E6' form `2^L % 3^n = 1` vs ModEq at n = 0
print("(4) n=0, L=2: 2^L % 3^0 == 1 ?", pow(2, 2) % 1 == 1, "| ModEq 2^L = 1 [MOD 1]:", (4 - 1) % 1 == 0)
