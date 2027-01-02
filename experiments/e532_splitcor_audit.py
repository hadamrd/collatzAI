"""e532: statement audit for TangentSplitCor (Corollary II.6.2, Lecture II.6 of tangent_pairs_course.md).

Claim (LEAN, TangentSplitCor.minimal_no_split / minimal_not_split): for a minimal-span base-p tangent pair
of order k and every cut r < t, some prefix moment T_j(r) = sum_{i<=r} p^i ((-1)^{x_i}C(x_i,j) - (-1)^{y_i}C(y_i,j)),
j <= k, is nonzero; equivalently, for that binomial P = C(., j), no m satisfies both splitting hypotheses
  (inf) |d_i| <= (p-1) p^m for i <= r,   (p) p^m | d_i for r < i <= t,   d_i = eps_i (C(x_i,j) - C(y_i,j)).

Checks (exact integers, no floats):
 (a1) the three minimal base-3 pairs of Fact II.1.4 (k = 1, 2, 3): every cut r < t has a nonzero T_j(r), j <= k;
      and, for that j, no m <= 80 satisfies (inf) and (p) (illustration; Lean proves all m).
 (a2) sign conventions: (-1)^x C(x,j) - (-1)^y C(y,j) == (-1)^x (C(x,j) - C(y,j)) on every level (parity coupling).
 (a3) brute force, base 3, order 1, all pairs of equal-length strictly increasing sequences in [1, N]
      (N = 12) with level-wise equal parity: the tangent pairs found; whenever a prefix balances at a cut r < t,
      the trimmed prefix is a tangent pair of strictly smaller span (statement (1)+(2)); no span-8 (minimal) pair
      has a balanced prefix; min span found = 8 = M_3(1).
 (a4) targeted search, order 1, <= 4 levels, span <= 26 (x_0 != y_0 enforced; top level solved from T_1 = 0):
      every balanced proper prefix trims to a tangent pair of strictly smaller span, never at span 8.
 (a5) from each balanced cut of (a4), insert an equal level c|c above the cut (upper block shifted by an even
      constant): a 5-level tangent pair balanced at the equal level; the untrimmed prefix is not a tangent pair,
      the trimmed one (r' = r - 1) is, with smaller span (statement prefix_tangent_trim).
 (b) WRONG VARIANT (must fail): the concatenated non-minimal pair x = (1,6,7,20), y = (7,8,25,26) is a tangent
     pair of order 1, and at r = 1 its prefix IS balanced (T_0 = T_1 = 0), and m = 1 satisfies (inf)+(p) for
     j = 0, 1: minimality cannot be dropped.

Usage: python e532_splitcor_audit.py      (seconds; venv python)
"""
from math import comb
from itertools import combinations


def T(q, r, x, y, j):
    return sum(q**i * ((-1)**x[i] * comb(x[i], j) - (-1)**y[i] * comb(y[i], j)) for i in range(r + 1))


def is_tangent(q, k, x, y):
    t = len(x) - 1
    return (x[0] >= 1 and y[0] >= 1 and all(x[i] < x[i + 1] for i in range(t))
            and all(y[i] < y[i + 1] for i in range(t)) and x[0] != y[0] and x[t] != y[t]
            and all(T(q, t, x, y, j) == 0 for j in range(k + 1)))


def d_eps(x, y, j, i):
    return (-1)**x[i] * (comb(x[i], j) - comb(y[i], j))


def splits(p, r, x, y, j, m):
    t = len(x) - 1
    inf = all(abs(d_eps(x, y, j, i)) <= (p - 1) * p**m for i in range(r + 1))
    pad = all(d_eps(x, y, j, i) % p**m == 0 for i in range(r + 1, t + 1))
    return inf and pad


def last_diff(x, y, r):
    return max(i for i in range(r + 1) if x[i] != y[i])


MINIMAL = [
    (1, [1, 6], [7, 8]),
    (2, [1, 12, 19], [7, 20, 21]),
    (3, [1, 16, 18, 31, 52, 61], [19, 22, 54, 55, 62, 63]),
]

fails = 0
print("(a1) minimal pairs: first nonzero prefix moment per cut")
for k, x, y in MINIMAL:
    t = len(x) - 1
    assert is_tangent(3, k, x, y), (k, x, y)
    for r in range(t):
        Ts = [T(3, r, x, y, j) for j in range(k + 1)]
        nz = [j for j in range(k + 1) if Ts[j] != 0]
        ok = bool(nz)
        spl = any(splits(3, r, x, y, nz[0], m) for m in range(81)) if ok else True
        if not ok or spl:
            fails += 1
        print(f"  k={k} r={r}: T_0..T_k(prefix) = {Ts}  first nonzero j = {nz[0] if nz else None}"
              f"  split for that j with some m<=80: {spl}")

print("(a2) sign conventions")
for k, x, y in MINIMAL:
    for i in range(len(x)):
        for j in range(k + 2):
            if (-1)**x[i] * comb(x[i], j) - (-1)**y[i] * comb(y[i], j) != d_eps(x, y, j, i):
                fails += 1
print("  ok" if fails == 0 else f"  FAILS so far {fails}")

print("(a3) brute force base 3, order 1, values in [1, 12]")
N = 12
pairs = []
for L in range(1, N + 1):
    for xs in combinations(range(1, N + 1), L):
        for ys in combinations(range(1, N + 1), L):
            if any((a - b) % 2 for a, b in zip(xs, ys)):
                continue
            if is_tangent(3, 1, list(xs), list(ys)):
                pairs.append((list(xs), list(ys)))
spans = [max(x[-1], y[-1]) for x, y in pairs]
minspan = min(spans)
nbal = 0
for (x, y), s in zip(pairs, spans):
    t = len(x) - 1
    for r in range(t):
        if all(T(3, r, x, y, j) == 0 for j in range(2)):
            nbal += 1
            rp = last_diff(x, y, r)
            ok = is_tangent(3, 1, x[:rp + 1], y[:rp + 1]) and max(x[rp], y[rp]) < s
            if not ok or s == minspan:
                fails += 1
                print("  FAIL", x, y, r)
print(f"  tangent pairs found: {len(pairs)}, min span {minspan} (M_3(1) = 8), "
      f"#min-span pairs {spans.count(minspan)}, balanced proper prefixes {nbal} (all trimmed to smaller-span pairs)")
if minspan != 8:
    fails += 1

print("(a4) targeted search base 3, order 1, <= 4 levels, span <= 26 (top level solved from T_1 = 0)")
N4 = 26
found4, bal4, trimmed_eq = 0, 0, 0
ins = []
for L in range(2, 5):
    tt = L - 1
    for xs in combinations(range(1, N4 + 1), tt):
        for ys in combinations(range(1, N4 + 1), tt):
            if xs[0] == ys[0] or any((a - b) % 2 for a, b in zip(xs, ys)):
                continue
            S = sum(3**i * (-1)**xs[i] * (xs[i] - ys[i]) for i in range(tt))
            if S % 3**tt:
                continue
            for xt in range(xs[-1] + 1, N4 + 1):
                delta = -S // 3**tt * (-1)**xt          # x_t - y_t
                yt = xt - delta
                if delta == 0 or not (ys[-1] < yt <= N4):
                    continue
                x, y = list(xs) + [xt], list(ys) + [yt]
                if not is_tangent(3, 1, x, y):
                    fails += 1; print("  FAIL construction", x, y); continue
                found4 += 1
                sp = max(xt, yt)
                for r in range(tt):
                    if all(T(3, r, x, y, j) == 0 for j in range(2)):
                        bal4 += 1
                        rp = last_diff(x, y, r)
                        trimmed_eq += (rp < r)
                        if not (is_tangent(3, 1, x[:rp + 1], y[:rp + 1]) and max(x[rp], y[rp]) < sp and sp > 8):
                            fails += 1; print("  FAIL trim", x, y, r)
                        # (a5) insert an equal level c|c just above the cut, shift the upper block by an even s
                        c = max(x[r], y[r]) + 1
                        lo = min(x[r + 1], y[r + 1])
                        sh = max(0, c + 1 - lo); sh += sh % 2
                        x5 = x[:r + 1] + [c] + [v + sh for v in x[r + 1:]]
                        y5 = y[:r + 1] + [c] + [v + sh for v in y[r + 1:]]
                        ins.append((x5, y5, r + 1))
print(f"  tangent pairs found: {found4}; balanced proper prefixes: {bal4} (of which {trimmed_eq} needed trimming "
      f"past equal levels); every one trims to a tangent pair of smaller span, none has span 8")

print("(a5) inserted equal levels (5-level pairs, trimming past x_i = y_i needed)")
n5 = 0
for x5, y5, r5 in ins:
    sp5 = max(x5[-1], y5[-1])
    ok = (is_tangent(3, 1, x5, y5) and all(T(3, r5, x5, y5, j) == 0 for j in range(2)) and x5[r5] == y5[r5])
    rp = last_diff(x5, y5, r5)
    ok = ok and rp == r5 - 1 and is_tangent(3, 1, x5[:rp + 1], y5[:rp + 1]) and max(x5[rp], y5[rp]) < sp5
    ok = ok and not is_tangent(3, 1, x5[:r5 + 1], y5[:r5 + 1])   # untrimmed prefix fails x_r != y_r
    n5 += ok
    if not ok:
        fails += 1; print("  FAIL insert", x5, y5, r5)
print(f"  {len(ins)} constructed pairs, {n5} pass: balanced at the equal level r, untrimmed prefix is NOT a "
      f"tangent pair (x_r = y_r), trimmed prefix r' = r - 1 is one, of smaller span; e.g. {ins[0] if ins else None}")

print("(b) WRONG VARIANT: non-minimal concatenated pair")
xb, yb = [1, 6, 7, 20], [7, 8, 25, 26]
print("  tangent order 1:", is_tangent(3, 1, xb, yb), " T_0..T_2 =", [T(3, 3, xb, yb, j) for j in range(3)])
pre = [T(3, 1, xb, yb, j) for j in range(2)]
print("  prefix r=1 moments T_0, T_1 =", pre, " prefix is tangent pair:", is_tangent(3, 1, xb[:2], yb[:2]))
print("  splits at r=1 with m=1 for j=0,1:", [splits(3, 1, xb, yb, j, 1) for j in range(2)])
if not (is_tangent(3, 1, xb, yb) and pre == [0, 0] and all(splits(3, 1, xb, yb, j, 1) for j in range(2))):
    fails += 1
    print("  wrong variant did NOT fail as expected")
else:
    print("  the 'no balanced prefix' conclusion fails here, as it must (pair not minimal)")

print("TOTAL FAILS:", fails)
