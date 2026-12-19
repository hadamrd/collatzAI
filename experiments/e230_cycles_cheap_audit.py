"""Audit of experiments/lean/BetCycles.lean with exact Fractions.
Checks, for all words of length 1..6 with letters 1..5:
  fixW from aff = the true fixed point of phi_w (phi_a(y) = (3y+1)/2^a, first letter applied last);
  fixW < 0  <=>  2^S < 3^k;  at theta = 1/2: P(w) = 2^-S and  P(w) > 3^-k  <=>  fixW < 0;
  rho = 2 words: P(w) < 3^-k on a theta grid.
Wrong variants that must fail:
  W1 "cheap <=> negative" at theta = 0.39 (rho* = 1.6418 > log2 3: positive words with rho in (1.585, 1.642) are cheap);
  W2 rho = 2 with bound (1/4)^k strict: equality at theta = 1/2."""
from fractions import Fraction as Fr
from itertools import product
def phi(w, y):
    for a in reversed(w): y = (3 * y + 1) / Fr(2) ** a
    return y
def aff(w):
    al, be = Fr(1), Fr(0)
    for a in reversed(w): al, be = 3 * al / Fr(2) ** a, (3 * be + 1) / Fr(2) ** a
    return al, be
def P(th, w):
    r = Fr(1)
    for a in w: r *= (1 - th) * th ** (a - 1)
    return r
bad = 0; n = 0; w1 = 0; w2 = 0
for k in range(1, 7):
    for w in product(range(1, 6), repeat=k):
        al, be = aff(w); x = be / (1 - al); n += 1
        if phi(w, x) != x: bad += 1
        S = sum(w)
        if (x < 0) != (2 ** S < 3 ** k): bad += 1
        if P(Fr(1, 2), w) != Fr(1, 2 ** S): bad += 1
        if (P(Fr(1, 2), w) > Fr(1, 3 ** k)) != (x < 0): bad += 1
        if (P(Fr(39, 100), w) > Fr(1, 3 ** k)) != (x < 0): w1 += 1
        if S == 2 * k:
            for t in range(0, 101):
                if P(Fr(t, 100), w) >= Fr(1, 3 ** k): bad += 1
            if not (P(Fr(1, 2), w) < Fr(1, 4 ** k)): w2 += 1
print(f"words={n} BAD={bad}  W1 violated {w1}x  W2 violated {w2}x (both must be > 0)")
print("examples: fix[1] =", aff([1])[1] / (1 - aff([1])[0]), " fix[2] =", aff([2])[1] / (1 - aff([2])[0]),
      " fix[1,2] =", aff([1, 2])[1] / (1 - aff([1, 2])[0]), " fix[2,1] =", aff([2, 1])[1] / (1 - aff([2, 1])[0]))
