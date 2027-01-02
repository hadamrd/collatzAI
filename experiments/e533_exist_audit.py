"""e533 -- statement audit for experiments/lean/TangentExist.lean (tangent pairs of every order exist).

Claim (LEAN, TangentExist.exists_pair / exists_pair_span): for every integer base q >= 1 and order k there is a
base-q tangent pair of order k (Definition II.1.1 = TangentPair.IsTangentPair), with <= L = k(k+1)+1 levels and
max(x_t, y_t) < 2*M*L, where A = L*q^L*(2L)^k and M = (2A)^(k+1) + 1.

Checks (exact integers / fractions only):
  1. `count`: (L q^L (2ML)^k + 1)^(k+1) < M^L exactly, for the Lean parameters, q in {1,2,3,5,7}, k <= 4;
     and the identity L q^L (2ML)^k = A M^k used in the Lean proof.
  2. `T_seq`: for random candidates c, d, the raw T_j of (seq c, seq d) equals J_j(d) - J_j(c).
  3. The construction at small scale (same candidate family x_i = 2(M i + c_i) + 1, smaller M, L, found by
     exhaustive jet-collision search), followed by the Lean `trim` (first / last differing level): each output
     is checked from the raw definition to be a tangent pair of the claimed order, for several q and k.
  4. Wrong variants that must fail:
     (a) base q = 0: exhaustive search finds no order-1 pair (TangentExistAudit.no_pair_q0);
     (b) the untrimmed collision pair is often NOT a tangent pair (x_0 = y_0 or x_t = y_t): trim is needed;
     (c) the found order-k pairs are checked at order k+1: some fail, so the order check is not vacuous;
     (d) perturbing one entry of a found pair breaks it.

Usage (venv python, capped):  ./run_capped.sh --mem=2 --cores=2 --timeout=1800 python e533_exist_audit.py
"""
import itertools
import random
from math import comb


def T(q, t, x, y, j):
    return sum(q**i * ((-1)**x[i] * comb(x[i], j) - (-1)**y[i] * comb(y[i], j)) for i in range(t + 1))


def is_tangent_pair(q, k, t, x, y):
    if len(x) < t + 1 or len(y) < t + 1:
        return False
    if not (x[0] >= 1 and y[0] >= 1):
        return False
    if any(not (x[i] < x[i + 1]) for i in range(t)) or any(not (y[i] < y[i + 1]) for i in range(t)):
        return False
    if x[0] == y[0] or x[t] == y[t]:
        return False
    return all(T(q, t, x, y, j) == 0 for j in range(k + 1))


def params(q, k):
    L = k * (k + 1) + 1
    A = L * q**L * (2 * L)**k
    M = (2 * A)**(k + 1) + 1
    return L, A, M


def seq(M, c):
    return [2 * (M * i + ci) + 1 for i, ci in enumerate(c)]


def J(q, M, c, j):
    return sum(q**i * comb(xi, j) for i, xi in enumerate(seq(M, c)))


def trim(x, y):
    diff = [i for i in range(len(x)) if x[i] != y[i]]
    a, b = diff[0], diff[-1]
    return b - a, x[a:b + 1], y[a:b + 1]


def check_count():
    print("1. count inequality at the Lean parameters")
    ok = True
    for q in (1, 2, 3, 5, 7):
        for k in range(5):
            L, A, M = params(q, k)
            lhs = (L * q**L * (2 * M * L)**k + 1)**(k + 1)
            rhs = M**L
            ident = L * q**L * (2 * M * L)**k == A * M**k
            ok &= (lhs < rhs) and ident
            if q in (2, 3):
                print(f"   q={q} k={k}: L={L}, log10 M={len(str(M)) - 1}, lhs<rhs={lhs < rhs}, "
                      f"digits(rhs)-digits(lhs)={len(str(rhs)) - len(str(lhs))}, identity={ident}")
    print("   all (q,k) pass:", ok)
    return ok


def check_Tseq(rng):
    print("2. T_seq identity T_j(seq c, seq d) = J_j(d) - J_j(c)")
    ok = True
    for _ in range(300):
        q = rng.choice([1, 2, 3, 5]); M = rng.randint(1, 6); L = rng.randint(1, 7); j = rng.randint(0, 5)
        c = [rng.randrange(M) for _ in range(L)]; d = [rng.randrange(M) for _ in range(L)]
        ok &= T(q, L - 1, seq(M, c), seq(M, d), j) == J(q, M, d, j) - J(q, M, c, j)
    print("   300 random instances:", ok)
    print("   (small-scale search below: q=3, k=3 gives no collision within 3e6 candidates at M=7, L=8; base-3 order 3"
          " is covered by the decided pair t3)")
    return ok


def small_construction(q, k, M, L, cap=3_000_000):
    """Exhaustive jet-collision search in the candidate family; return list of trimmed pairs and raw count."""
    seen = {}
    found, raw_bad = [], 0
    for n, c in enumerate(itertools.product(range(M), repeat=L)):
        if n >= cap:
            break
        key = tuple(J(q, M, c, j) for j in range(1, k + 1))  # J_0 is constant (all entries odd)
        if key in seen:
            x, y = seq(M, seen[key]), seq(M, c)
            if not is_tangent_pair(q, k, L - 1, x, y):
                raw_bad += 1
            found.append(trim(x, y))
            if len(found) >= 20:
                break
        else:
            seen[key] = c
    return found, raw_bad


def check_construction():
    print("3. small-scale construction + trim, verified from the raw definition")
    ok, allpairs = True, []
    cases = [(2, 1, 3, 6), (3, 1, 4, 6), (5, 1, 6, 5), (2, 2, 5, 8), (3, 2, 6, 6), (5, 2, 12, 6), (1, 2, 3, 7),
             (1, 3, 3, 8), (2, 3, 6, 8)]
    # checker sanity: the decided base-3 pairs of TangentSplitCorExist (orders 2 and 3) pass, and not at order +1
    x3, y3 = [1, 16, 18, 31, 52, 61], [19, 22, 54, 55, 62, 63]
    x2, y2 = [1, 12, 19], [7, 20, 21]
    sane = (is_tangent_pair(3, 3, 5, x3, y3) and not is_tangent_pair(3, 4, 5, x3, y3)
            and is_tangent_pair(3, 2, 2, x2, y2) and not is_tangent_pair(3, 3, 2, x2, y2))
    print("   checker sanity on the Lean-decided base-3 pairs t2, t3:", sane)
    ok &= sane
    rawbad_total = 0
    for q, k, M, L in cases:
        found, raw_bad = small_construction(q, k, M, L)
        rawbad_total += raw_bad
        good = len(found) > 0 and all(is_tangent_pair(q, k, t, x, y) for t, x, y in found)
        ok &= good
        ex = min(found, key=lambda p: max(p[1][-1], p[2][-1])) if found else None
        print(f"   q={q} k={k} M={M} L={L}: {len(found)} collisions, all tangent order {k}: {good}; "
              f"raw (untrimmed) non-pairs: {raw_bad}; smallest-span example {ex}")
        allpairs += [(q, k) + p for p in found]
    return ok, allpairs, rawbad_total


def check_wrong(allpairs, rawbad_total, rng):
    print("4. wrong variants (must fail)")
    # (a) q = 0: no order-1 pair with t <= 3 and entries <= 14
    hits = 0
    for t in range(4):
        for x in itertools.combinations(range(1, 15), t + 1):
            for y in itertools.combinations(range(1, 15), t + 1):
                if is_tangent_pair(0, 1, t, list(x), list(y)):
                    hits += 1
    print(f"   (a) q=0 order-1 pairs found (t<=3, entries<=14): {hits}  [must be 0]")
    print(f"   (b) untrimmed collision pairs that are not tangent pairs: {rawbad_total}  [expected > 0]")
    higher = sum(1 for (q, k, t, x, y) in allpairs if is_tangent_pair(q, k + 1, t, x, y))
    print(f"   (c) found pairs also of order k+1: {higher} of {len(allpairs)}  [must be < total]")
    broken = 0
    for (q, k, t, x, y) in allpairs:
        x2 = list(x); i = rng.randrange(t + 1); x2[i] += 2
        if all(x2[m] < x2[m + 1] for m in range(t)) and is_tangent_pair(q, k, t, x2, y):
            broken += 1
    print(f"   (d) perturbed pairs (x_i += 2) still tangent: {broken}  [expected 0]")
    return hits == 0 and rawbad_total > 0 and higher < len(allpairs) and broken == 0


if __name__ == "__main__":
    rng = random.Random(533)
    r1 = check_count()
    r2 = check_Tseq(rng)
    r3, pairs, rb = check_construction()
    r4 = check_wrong(pairs, rb, rng)
    print("ALL PASS" if (r1 and r2 and r3 and r4) else "SOME CHECK FAILED")
