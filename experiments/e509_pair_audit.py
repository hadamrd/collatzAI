"""e509: statement audit for experiments/lean/TangentPair.lean (Definition II.1.1, Lemma II.1.2,
Reformulation II.1.3, Theorem C for integer tangent pairs).

Claim (LEAN in TangentPair): every base-3 tangent pair of order k >= 1 has span
N = max(x_t, y_t) > 1 + 4/(1 - cos(pi/(2k))).

Checks (exact integers / fractions; cos only in the final bound):
 1. The three minimal pairs of Fact II.1.4 (k = 1, 2, 3) satisfy Definition II.1.1 exactly
    (T_j = 0 for j <= k, T_{k+1} = -18, 524, 206712), parity coupling holds, and the span beats the bound.
 2. Annihilation: for each pair, sum_i 3^i eps_i (P(x_i) - P(y_i)) = 0 for random integer polynomials of
    degree <= k (exact), and != 0 for P = X^{k+1} (wrong variant: degree k + 1).
 3. Wrong variants that must fail:
    a. parity coupling at q = 1: x = (1, 2), y = (2, 3) has T_0 = 0 but parities differ;
    b. random non-tangent pairs: T_0 != 0 whenever parity coupling fails (q = 3, exhaustive small box);
    c. the doubled bound 1 + 8/(1 - cos(pi/(2k))) is violated by the k = 1 pair (span 8 < 9).
 4. Exhaustive search, base 3, t <= 2, partial sums <= 24: every pair with T_0 = T_1 = 0 satisfying the
    definition has span >= 8 > 5 (the k = 1 bound), and the minimum is 8 (= M_3(1) in that box).
Usage:  python e509_pair_audit.py
"""
from itertools import combinations
from math import comb, cos, pi
import random


def T(q, x, y, j):
    return sum(q ** i * ((-1) ** x[i] * comb(x[i], j) - (-1) ** y[i] * comb(y[i], j)) for i in range(len(x)))


def is_tangent(q, k, x, y):
    t = len(x) - 1
    return (len(x) == len(y) and x[0] >= 1 and y[0] >= 1
            and all(x[i] < x[i + 1] for i in range(t)) and all(y[i] < y[i + 1] for i in range(t))
            and x[0] != y[0] and x[t] != y[t] and all(T(q, x, y, j) == 0 for j in range(k + 1)))


def L(q, x, y, coeffs):
    ev = lambda z: sum(c * z ** d for d, c in enumerate(coeffs))
    return sum(q ** i * (-1) ** x[i] * (ev(x[i]) - ev(y[i])) for i in range(len(x)))


def bound(k, c=4):
    return 1 + c / (1 - cos(pi / (2 * k)))


def psums(w):
    s, out = 0, []
    for a in w:
        s += a
        out.append(s)
    return out


PAIRS = {1: ((1, 5), (7, 1), -18), 2: ((1, 11, 7), (7, 13, 1), 524),
         3: ((1, 15, 2, 13, 21, 9), (19, 3, 32, 1, 7, 1), 206712)}

ok = True
random.seed(509)
for k, (u, v, Tnext) in PAIRS.items():
    x, y = psums(u), psums(v)
    N = max(x[-1], y[-1])
    tang = is_tangent(3, k, x, y)
    tn = T(3, x, y, k + 1)
    par = all(a % 2 == b % 2 for a, b in zip(x, y))
    b = bound(k)
    ann = all(L(3, x, y, [random.randint(-50, 50) for _ in range(k + 1)]) == 0 for _ in range(200))
    bad = L(3, x, y, [0] * (k + 1) + [1])
    print(f"k={k} x={x} y={y} tangent={tang} T_(k+1)={tn} (paper {Tnext}) parity={par} "
          f"N={N} bound={b:.4f} N>bound={N > b} annihil(deg<=k)={ann} L(X^(k+1))={bad}")
    ok &= tang and tn == Tnext and par and N > b and ann and bad != 0
    ok &= not is_tangent(3, k + 1, x, y)

# 3a. q = 1 parity counterexample
x, y = [1, 2], [2, 3]
print("q=1: T_0 =", T(1, x, y, 0), " parities", [a % 2 for a in x], [b % 2 for b in y])
ok &= T(1, x, y, 0) == 0 and x[0] % 2 != y[0] % 2

# 3b. q in {2, 3}: T_0 = 0 forces parity coupling (exhaustive over increasing triples <= 12)
for q in (2, 3):
    cnt_break = 0
    seqs = [list(c) for c in combinations(range(1, 13), 3)]
    for x in seqs:
        for y in seqs:
            if T(q, x, y, 0) == 0 and any(a % 2 != b % 2 for a, b in zip(x, y)):
                cnt_break += 1
    print(f"q={q}: pairs (t=2, sums<=12) with T_0=0 but parity broken: {cnt_break}")
    ok &= cnt_break == 0

# 3c. doubled bound fails on the k = 1 pair
print("doubled bound k=1:", bound(1, 8), "span 8 ->", 8 > bound(1, 8))
ok &= not (8 > bound(1, 8))

# 4. small exhaustive box for k = 1
best = None
for t in range(0, 3):
    seqs = [list(c) for c in combinations(range(1, 25), t + 1)]
    for x in seqs:
        for y in seqs:
            if is_tangent(3, 1, x, y):
                N = max(x[-1], y[-1])
                best = N if best is None else min(best, N)
print("min span of k=1 tangent pairs, t<=2, sums<=24:", best, " bound", bound(1))
ok &= best == 8 and best > bound(1)

# random non-tangent pairs violate the hypotheses
viol = 0
for _ in range(2000):
    t = random.randint(1, 4)
    x = sorted(random.sample(range(1, 40), t + 1)); y = sorted(random.sample(range(1, 40), t + 1))
    if not is_tangent(3, 1, x, y):
        viol += 1
print("random pairs violating Definition II.1.1 (k=1):", viol, "/ 2000")
print("ALL CHECKS PASS" if ok else "SOME CHECK FAILED")
