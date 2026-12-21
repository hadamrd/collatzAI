"""e274: statement audit for LEAN BetTwistPerm (twist composition and permutation).

Claim (Lean, g coprime to 3, any n, c, d):
  (1) 3*T_c(y)+1 = g^{2c}(3y+1) mod 3^{n+1}
  (2) T_{c+d}(y) = T_d(T_c(y))          (all y, not only y < 3^n)
  (3) T_c(y) = T_1^[c](y) for y < 3^n
  (4) T_c maps [0,3^n) into itself and is injective there, so
  (5) sum_{y<3^n} F(T_c y) = sum_{y<3^n} F(y)  (tested with random exact rational F).
with T_c(y) = (g^{2c}(3y+1) mod 3^{n+1}) // 3.
Wrong variants that must fail:
  W1: g divisible by 3 (hypothesis dropped)  -> not a permutation;
  W2: exponent c instead of 2c with g = 2 mod 3 -> composition / identity (1) fail;
  W3: drop the +1 (T(y) = (g^{2c}*3y mod 3^{n+1})//3) -> fails whenever g^2 != 1 mod 3^{n+1}
      (when g^2 = 1 mod 3^{n+1} every twist is the identity and W3 coincides with the truth).
Usage: python e274_twist_perm_audit.py
"""
from fractions import Fraction
import random

random.seed(274)


def T(g, n, c, y, e=2, plus=1):
    return (g ** (e * c) * (3 * y + plus)) % 3 ** (n + 1) // 3


def check(g, n, cmax=4, e=2, plus=1):
    N = 3 ** n
    fails = 0
    for c in range(cmax + 1):
        img = [T(g, n, c, y, e, plus) for y in range(N)]
        if sorted(img) != list(range(N)):
            fails += 1
        F = [Fraction(random.randint(-9, 9), random.randint(1, 9)) for _ in range(N)]
        if sum(F[t] for t in img) != sum(F):
            fails += 1
        for y in range(2 * N):  # (1),(2) for all y incl. y >= 3^n
            if 3 * T(g, n, c, y, e, plus) + 1 != (g ** (2 * c) * (3 * y + 1)) % 3 ** (n + 1):
                fails += 1
            for d in range(cmax + 1):
                if T(g, n, c + d, y, e, plus) != T(g, n, d, T(g, n, c, y, e, plus), e, plus):
                    fails += 1
        for y in range(N):  # (3)
            z = y
            for _ in range(c):
                z = T(g, n, 1, z, e, plus)
            if z != T(g, n, c, y, e, plus):
                fails += 1
    return fails


tot = 0
gs_good = [g for g in range(1, 60) if g % 3]
for n in range(0, 5):
    for g in gs_good:
        tot += check(g, n)
print("true statement, g coprime to 3, n<=4, c,d<=4: failures =", tot)

w1 = sum(check(g, n) > 0 for n in range(1, 5) for g in (3, 6, 12, 30))
print("W1 (3 | g): cases failing =", w1, "of 16")
w2 = sum(check(g, n, e=1) > 0 for n in range(1, 5) for g in range(2, 60, 3))
print("W2 (g^c, g=2 mod 3): cases failing =", w2, "of", 4 * len(range(2, 60, 3)))
# W3 coincides with the truth exactly when g^2 = 1 mod 3^{n+1} (every twist is the identity): exclude those.
w3c = [(g, n) for n in range(1, 5) for g in gs_good[:10] if (g * g) % 3 ** (n + 1) != 1]
w3 = sum(check(g, n, plus=0) > 0 for g, n in w3c)
print("W3 (no +1, g^2 != 1 mod 3^(n+1)): cases failing =", w3, "of", len(w3c))
assert tot == 0 and w1 == 16 and w2 == 4 * len(range(2, 60, 3)) and w3 == len(w3c)
print("AUDIT OK")
