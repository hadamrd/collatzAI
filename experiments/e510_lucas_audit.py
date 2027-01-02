"""e510: statement audit for experiments/lean/TangentLucas.lean (Lecture II.4: Theorem F = Theorem II.4.1,
Proposition II.4.2).

Claims (LEAN in TangentLucas):
 * thmF: p prime, base-p tangent pair of order k  =>  lcm(2, p^s) | delta_0 = x_0 - y_0, s = clog_p(k+1)
   (least s with k+1 <= p^s).
 * level0_choose: C(x_0, j) = C(y_0, j) mod q for j <= k (any q >= 2).
 * Mq1: M_q(1) = 2q + 2 for q >= 2; witness (1, 2q) | (2q+1, 2q+2).

Checks (exact integers):
 1. Minimal base-3 pairs (Fact II.1.4): first gaps 6, 6, 18 for k = 1, 2, 3 equal lcm(2, 3^s) = 6, 6, 18 (attained).
 2. Exhaustive search (all increasing sequences with entries <= NMAX, grouped by their signatures
    S_j = sum_i q^i (-1)^{x_i} C(x_i, j); T_j = S_j(x) - S_j(y)), bases q = 2, 3, 5 (prime) and 4, 6 (composite):
    every tangent pair found, with its exact order k (<= KMAX), has lcm(2, q^s) | delta_0 and
    C(x_0, j) = C(y_0, j) mod q for j <= k; for order 1, 2q | delta_0 and span >= 2q + 2, min span = 2q + 2.
    Reported: minimal |delta_0| per order against lcm(2, q^s) (is the bound attained in the box?).
 3. Wrong variants that must fail:
    a. p^(s+1) | delta_0 fails on the minimal pairs (and on the searched pairs of each order found, except
       p = 2, k = 1, where 4 | delta_0 always holds by order1_gap; the sharpened form lcm(2p, p^s) | delta_0,
       TangentLucas.thmF_sharp, is checked and is attained in the box);
    b. Lucas digit reading for composite q = 4: C(n, 4) != floor(n/4) mod 4 for some n (n = 6: 15 vs 1);
    c. 4q | delta_0 fails at order 1 (witness has delta_0 = -2q); span >= 2q + 3 fails (witness).
 4. Witness (1, 2q) | (2q+1, 2q+2): T_0 = T_1 = 0, T_2 = -2q^2 for q = 1..50.
Usage:  python e510_lucas_audit.py [NMAX]      (default 20; via run_capped.sh)
"""
import sys
from math import comb, gcd
from collections import defaultdict

KMAX = 5


def T(q, x, y, j):
    return sum(q ** i * ((-1) ** x[i] * comb(x[i], j) - (-1) ** y[i] * comb(y[i], j)) for i in range(len(x)))


def order(q, x, y):
    k = -1
    while k + 1 <= 12 and T(q, x, y, k + 1) == 0:
        k += 1
    return k


def clog(b, n):
    s = 0
    while b ** s < n:
        s += 1
    return s


def lcm(a, b):
    return a * b // gcd(a, b)


def is_tangent(q, k, x, y):
    t = len(x) - 1
    return (len(x) == len(y) and x[0] >= 1 and y[0] >= 1
            and all(x[i] < x[i + 1] for i in range(t)) and all(y[i] < y[i + 1] for i in range(t))
            and x[0] != y[0] and x[t] != y[t] and all(T(q, x, y, j) == 0 for j in range(k + 1)))


fails = 0


def check(cond, msg):
    global fails
    if not cond:
        fails += 1
        print("FAIL:", msg)


# 1. minimal pairs
MIN = {1: ([1, 6], [7, 8]), 2: ([1, 12, 19], [7, 20, 21]), 3: ([1, 16, 18, 31, 52, 61], [19, 22, 54, 55, 62, 63])}
print("1. minimal base-3 pairs")
for k, (x, y) in MIN.items():
    check(is_tangent(3, k, x, y) and order(3, x, y) == k, f"minimal pair k={k}")
    d0 = x[0] - y[0]
    s = clog(3, k + 1)
    L = lcm(2, 3 ** s)
    print(f"  k={k}: delta_0={d0}, s={s}, lcm(2,3^s)={L}, divides={d0 % L == 0}, attained={abs(d0) == L}, "
          f"3^(s+1) | delta_0: {d0 % 3 ** (s + 1) == 0} (must be False)")
    check(d0 % L == 0 and abs(d0) == L, f"thmF on minimal pair k={k}")
    check(d0 % 3 ** (s + 1) != 0, f"wrong variant p^(s+1) should fail k={k}")
    for j in range(k + 1):
        check((comb(x[0], j) - comb(y[0], j)) % 3 == 0, f"level0 k={k} j={j}")
    # digits
    for i in range(s):
        check((x[0] // 3 ** i) % 3 == (y[0] // 3 ** i) % 3, f"digit {i} k={k}")


# 2. exhaustive search
def search(q, nmax):
    groups = defaultdict(list)
    # DFS over increasing sequences with entries in [1, nmax]
    stack = [((), (0,) * (KMAX + 1))]
    while stack:
        seq, S = stack.pop()
        if seq:
            groups[(len(seq), S[0], S[1])].append((seq, S))
        last = seq[-1] if seq else 0
        i = len(seq)
        w = q ** i
        for v in range(last + 1, nmax + 1):
            sg = -1 if v & 1 else 1
            S2 = tuple(S[j] + w * sg * comb(v, j) for j in range(KMAX + 1))
            stack.append((seq + (v,), S2))
    pairs = []
    for key, lst in groups.items():
        if len(lst) < 2:
            continue
        for a in range(len(lst)):
            xa, Sa = lst[a]
            for b in range(a + 1, len(lst)):
                xb, Sb = lst[b]
                if xa[0] == xb[0] or xa[-1] == xb[-1]:
                    continue
                k = 1
                while k + 1 <= KMAX and Sa[k + 1] == Sb[k + 1]:
                    k += 1
                if k == KMAX:
                    k = order(q, xa, xb)
                pairs.append((k, xa, xb))
    return pairs


NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 20
print(f"2. exhaustive search, entries <= {NMAX}")
for q in (2, 3, 5, 4, 6):
    prime = q in (2, 3, 5)
    pairs = search(q, NMAX)
    byk = defaultdict(list)
    for k, x, y in pairs:
        check(is_tangent(q, k, x, y) and order(q, x, y) == k, f"search consistency q={q}")
        byk[k].append((x, y))
    print(f"  q={q} ({'prime' if prime else 'composite'}): {len(pairs)} pairs of order >= 1")
    for k in sorted(byk):
        s = clog(q, k + 1)
        L = lcm(2, q ** s)
        d0s = [x[0] - y[0] for x, y in byk[k]]
        ok = all(d % L == 0 for d in d0s)
        lev = all((comb(x[0], j) - comb(y[0], j)) % q == 0 for x, y in byk[k] for j in range(k + 1))
        wrong = all(d % (L * q) == 0 for d in d0s)
        minspan = min(max(x[-1], y[-1]) for x, y in byk[k])
        mind = min(abs(d) for d in d0s)
        print(f"    k={k}: {len(d0s):6d} pairs, s={s}, lcm={L}, lcm|delta_0 all: {ok}, level0 all: {lev}, "
              f"min|delta_0|={mind} (attained: {mind == L}), q*lcm | delta_0 all: {wrong}, min span={minspan}")
        check(lev, f"level0 q={q} k={k}")
        if prime:
            check(ok, f"thmF q={q} k={k}")
            if q == 2 and k == 1:
                # not a failure of the audit: for p = 2, k = 1, Theorem F gives only 2, while order1_gap
                # (2q | delta_0 at every order >= 1) gives 4 = 2^(s+1); cf. TangentLucas.thmF_sharp
                check(wrong, "p = 2, k = 1: 4 | delta_0 expected (order1_gap)")
            else:
                check(not wrong, f"wrong variant q^(s+1) should fail somewhere q={q} k={k}")
            if k >= 1:
                Ls = lcm(2 * q, q ** s)
                check(all(d % Ls == 0 for d in d0s), f"thmF_sharp q={q} k={k}")
                print(f"           lcm(2q, q^s)={Ls}: divides all, attained: {mind == Ls}")
        if k >= 1:
            check(all(d % (2 * q) == 0 for d in d0s), f"order1 gap 2q q={q} k={k}")
            check(minspan >= 2 * q + 2, f"span >= 2q+2 q={q} k={k}")
        if k == 1 and 2 * q + 2 <= NMAX:
            check(min(max(x[-1], y[-1]) for x, y in byk[1] + [p for kk in byk if kk > 1 for p in byk[kk]])
                  == 2 * q + 2, f"M_q(1) = 2q+2 q={q}")

# 3b. Lucas digit reading fails for composite q = 4
bad = [n for n in range(64) if comb(n, 4) % 4 != (n // 4) % 4]
print(f"3b. q=4: C(n,4) != floor(n/4) mod 4 for n in {bad[:8]}... (first: C(6,4)={comb(6,4)})")
check(6 in bad, "composite Lucas variant should fail at n = 6")
bad9 = [n for n in range(100) if comb(n, 9) % 9 != (n // 9) % 9]
print(f"    q=9 (prime power, i=1): C(n,9) != floor(n/9) mod 9 for n in {bad9[:5]}...")
ok3 = all(comb(n, 3 ** i) % 3 == (n // 3 ** i) % 3 for n in range(300) for i in range(5))
check(ok3, "prime Lucas digit reading p=3")

# 4. witness
for q in range(1, 51):
    x, y = [1, 2 * q], [2 * q + 1, 2 * q + 2]
    check(is_tangent(q, 1, x, y) and T(q, x, y, 2) == -2 * q * q, f"witness q={q}")
    check((x[0] - y[0]) % (4 * q) != 0, f"wrong variant 4q | delta_0 should fail q={q}")
    check(max(x[-1], y[-1]) < 2 * q + 3, f"wrong variant span >= 2q+3 should fail q={q}")
print("4. witness (1,2q)|(2q+1,2q+2): T_0=T_1=0, T_2=-2q^2 for q=1..50; 4q-gap and 2q+3-span variants fail")

print("ALL CHECKS PASSED" if fails == 0 else f"{fails} FAILURES")
