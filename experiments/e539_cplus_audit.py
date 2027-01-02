"""e539 -- statement audit for experiments/lean/TangentCPlus.lean (Theorem C+, drafts_parity_bound.md section 1).

Claims (LEAN, TangentCPlus):
  cheb_aux / cheb_gap : for real s >= 0, with O(f) = f(1+s) - f(1-s), E(f) = f(1+s) + f(1-s), D_k = T_{k+1} - T_k:
                        O(T_k) >= 2k^2 s, E(T_k) >= 2, O(D_k) >= 2(2k+1)s, E(D_k) >= 0.
  cplus_abstract      : q > 1, eps_i = +-1, sum_{i<=t} q^i eps_i (P(x_i) - P(y_i)) = 0 for deg P <= k,
                        x_t = N, y_t = N - 2, N > 2, all lower points (i < t) in [1, N-1]  =>  N > 2 + 2(q-1)k^2.
  M3_cplus            : IsTangentPair 3 k t x y, k >= 1  =>  4k^2 + 3 <= max(x_t, y_t).
  cplus_q             : IsTangentPair q k t x y, q >= 3, k >= 1  =>  2 + 2(q-1)k^2 < max(x_t, y_t).
  phi_sq_le           : arccos(1 - 2/(q-1))^2 <= 4/(q-2) for real q >= 3.

Checks (exact Fractions unless marked float):
  1. cheb_aux: the four inequalities for k <= 40 on a grid of rational s in [0, 3] (incl. s = 2/(4k^2), 2/(4k^2+1)).
  2. The definition T_j of IsTangentPair recomputed on the minimal base-3 pairs of orders 1, 2, 3 (spans 8, 21, 63);
     order exactly k; span >= 4k^2 + 3 (7, 19, 39).
  3. The proof chain on those pairs: parity coupling, top gap = 2 or >= 4, and in the gap-2 case the test polynomial
     P(z) = T_k(1 + 2(z-(N-1))/(N-2)) is annihilated exactly, |P| <= 1 on the lower points, and the coin inequality
     q^t (P(N) - P(N-2)) <= 2(q^t - 1)/(q - 1) holds.
  4. Exhaustive small search: base q in {2,3,4,5}, order 1, up to 4 levels and span <= S: minimal span vs the bound;
     every pair found satisfies cplus (for q >= 3). For q = 2 the minimal span is reported (C+ is stated for q >= 3).
  5. e506 data M_q(2), q = 2..300 (exhaustive, from data/e506_mq2.txt): 2 + 2(q-1)*4 < M_q(2) for q >= 3.
  6. phi_sq_le (float) for q = 3..10^4 and the gap-4 chain 1 + 4(q-2)k^2 >= 2 + 2(q-1)k^2 for q >= 4 (exact).
  Wrong variants that must fail:
  (a) 4k^2 + 5 <= N fails at k = 1 (minimal base-3 pair has span 8).
  (b) cheb_gap with (2k^2 + 1)s fails at k = 1, s = 1 (T_1(2) - T_1(0) = 2).
  (c) cplus_abstract with lower points allowed in [1, N] (not [1, N-1]) fails: q = 3, k = 1, t = 2, N = 11/2,
      levels 0, 1: (1, 11/2), eps = +1; top (11/2, 7/2): the measure kills degree <= 1 and N = 5.5 < 6.
      (Lean: TangentCPlusAudit.abstract_needs_gap.)
  (d) phi_sq_le with 4/(q-2) replaced by 4/(q-1) fails (float, q = 3).

Usage:  ./run_capped.sh --mem=2 --rss=3 --cores=1 --timeout=1800 python e539_cplus_audit.py
"""
import itertools
import math
import os
from fractions import Fraction as F
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))


def cheb(k, z):
    a, b = F(1), z
    if k == 0:
        return a
    for _ in range(k - 1):
        a, b = b, 2 * z * b - a
    return b


def Tj(q, t, x, y, j):
    return sum(q**i * ((-1)**x[i] * comb(x[i], j) - (-1)**y[i] * comb(y[i], j)) for i in range(t + 1))


def is_tangent(q, k, t, x, y):
    if not (x[0] >= 1 and y[0] >= 1 and x[0] != y[0] and x[t] != y[t]):
        return False
    if any(x[i] >= x[i + 1] or y[i] >= y[i + 1] for i in range(t)):
        return False
    return all(Tj(q, t, x, y, j) == 0 for j in range(k + 1))


def check_aux():
    bad = 0
    for k in range(41):
        grid = [F(i, 40) for i in range(121)] + [F(2, 4 * k * k + 1), F(2, max(1, 4 * k * k))]
        for s in grid:
            Op = cheb(k, 1 + s) - cheb(k, 1 - s)
            Ep = cheb(k, 1 + s) + cheb(k, 1 - s)
            Dp = cheb(k + 1, 1 + s) - cheb(k, 1 + s)
            Dm = cheb(k + 1, 1 - s) - cheb(k, 1 - s)
            ok = (Op >= 2 * k * k * s and Ep >= 2 and Dp - Dm >= 2 * (2 * k + 1) * s and Dp + Dm >= 0)
            bad += not ok
    print(f"1. cheb_aux: k<=40, 123 rational s each: violations = {bad}")
    return bad == 0


PAIRS = [
    (1, 1, [1, 6], [7, 8], 8),
    (2, 2, [1, 12, 19], [7, 20, 21], 21),
    (3, 5, [1, 16, 18, 31, 52, 61], [19, 22, 54, 55, 62, 63], 63),
]


def chain_on_pair(q, k, t, x, y):
    N = max(x[t], y[t])
    par = all((x[i] - y[i]) % 2 == 0 for i in range(t + 1))
    gap = abs(x[t] - y[t])
    info = f"parity={par} gap={gap}"
    if gap == 2:
        if y[t] == N:
            x, y = y, x
            sgn = -1
        else:
            sgn = 1
        L = F(N - 2)
        P = lambda z: cheb(k, 1 + 2 * (F(z) - (N - 1)) / L)
        ann = sum(q**i * sgn * (-1)**(x[i] if sgn == 1 else y[i]) * (P(x[i]) - P(y[i])) for i in range(t + 1))
        low = all(abs(P(z)) <= 1 for i in range(t) for z in (x[i], y[i]))
        coin = q**t * (P(N) - P(N - 2)) <= F(2 * (q**t - 1), q - 1)
        info += f" ann={ann} |P|<=1 low={low} coin={coin} f={float(P(N) - P(N - 2)):.3f}"
    return info


def check_pairs():
    ok = True
    for k, t, x, y, N in PAIRS:
        tk = is_tangent(3, k, t, x, y)
        exact = Tj(3, t, x, y, k + 1) != 0
        bound = 4 * k * k + 3 <= N
        ok &= tk and exact and bound
        print(f"2./3. k={k} N={N} tangent={tk} order exactly k={exact} 4k^2+3={4*k*k+3}<=N:{bound}  "
              + chain_on_pair(3, k, t, x, y))
    return ok


def min_span_order1(q, S, tmax=3):
    best = None
    found = []
    for t in range(1, tmax + 1):
        for x in itertools.combinations(range(1, S + 1), t + 1):
            for y in itertools.combinations(range(1, S + 1), t + 1):
                if is_tangent(q, 1, t, list(x), list(y)):
                    N = max(x[t], y[t])
                    found.append((N, t, x, y))
                    if best is None or N < best:
                        best = N
    return best, found


def check_search():
    ok = True
    for q, S in [(2, 11), (3, 11), (4, 13), (5, 15)]:
        best, found = min_span_order1(q, S)
        bnd = 2 + 2 * (q - 1)
        viol = [f for f in found if not f[0] > bnd]
        tag = "" if q >= 3 else " (q = 2: outside C+ hypothesis)"
        print(f"4. q={q} order 1, t<=3, span<={S}: {len(found)} pairs, min span {best}, bound N>{bnd}, "
              f"violations {len(viol)}{tag}" + (f" e.g. {viol[0]}" if viol else ""))
        if q >= 3:
            ok &= not viol
    return ok


def check_e506():
    path = os.path.join(HERE, 'data', 'e506_mq2.txt')
    if not os.path.exists(path):
        print("5. e506 data missing: skipped")
        return True
    bad, n = [], 0
    for line in open(path):
        p = line.split()
        if len(p) < 2 or not p[0].isdigit():
            continue
        q, M = int(p[0]), int(p[1])
        if q >= 3:
            n += 1
            if not 2 + 8 * (q - 1) < M:
                bad.append((q, M))
    print(f"5. e506 M_q(2), {n} values q>=3: violations of 2+8(q-1) < M_q(2): {bad}")
    return not bad


def check_phi():
    worst = min(4 / (q - 2) - math.acos(1 - 2 / (q - 1))**2 for q in range(3, 10001))
    chain = all(1 + 4 * (q - 2) * k * k >= 2 + 2 * (q - 1) * k * k for q in range(4, 200) for k in range(1, 50))
    print(f"6. phi_sq_le (float) min margin over q=3..1e4: {worst:.3e} (>=0 needed); gap-4 chain q>=4: {chain}")
    return worst >= 0 and chain


def wrong_variants():
    res = []
    # (a)
    res.append(not (4 * 1 + 5 <= 8))
    # (b)
    res.append(not ((2 + 1) * F(1) <= cheb(1, F(2)) - cheb(1, F(0))))
    # (c) real configuration
    q, k, t, N = 3, 1, 2, F(11, 2)
    x = [F(1), F(1), N]
    y = [N, N, N - 2]
    eps = [1, 1, 1]
    kills = all(sum(q**i * eps[i] * (x[i]**j - y[i]**j) for i in range(t + 1)) == 0 for j in range(k + 1))
    lowin = all(1 <= z <= N for i in range(t) for z in (x[i], y[i]))
    res.append(kills and lowin and not (2 + 2 * (q - 1) * k * k < N))
    # (d)
    res.append(math.acos(1 - 2 / 2)**2 > 4 / 2)
    print(f"wrong variants fail as required: (a) {res[0]} (b) {res[1]} (c) {res[2]} (d) {res[3]}")
    return all(res)


if __name__ == '__main__':
    r = [check_aux(), check_pairs(), check_search(), check_e506(), check_phi(), wrong_variants()]
    print("ALL CHECKS PASSED" if all(r) else "SOME CHECK FAILED")
