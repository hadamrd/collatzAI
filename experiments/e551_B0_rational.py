"""e551: is the irreducible-merge series B0(x, y) rational, or algebraic of degree 2, at E1 (and b = -2)?
("Frobenius-shaped" test: a rational B0 would mean a finite transfer operator; paper/LOG 2027-01-02, I106.)
Method: exact linear algebra mod p = 2^61 - 1 on the known window of B0 coefficients (e538 tables, mirror-extended).
 rational (d, d'): P of total degree <= d, Q of total degree <= d' with P*B0 = Q, i.e. [P*B0]_{ij} = 0 on every known
   (i, j) with i + j > d'  (the needed B0 coefficients are all known because the window is down-closed).
 algebraic-2 (d): P0 + P1 B0 + P2 B0^2 = 0 with deg P_k <= d, on every known (i, j); report nullity and whether some
   null vector has P2 != 0.
Controls: g = -1 (K has a square-root branch point, PROVED in drafts_E1a_B0/e538): the rational test must find nothing
 and the algebraic-2 test must find a relation with P2 != 0.  Synthetic rational R = x^2 y^2/(1 - xy - x^2 y - x y^2)
 on the same window: the rational test must find it.  Over-determination (#equations - #unknowns) is printed; a
 relation only counts when that margin is >= 30.
Usage: python e551_B0_rational.py
"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from e538_B0_asymptotics import load, c_minus1, b0_from_c
PR = (1 << 61) - 1
def nullity(rows, ncol):
    rows = [[v % PR for v in r] for r in rows]; rank = 0; piv_cols = []
    M = rows
    for c in range(ncol):
        pr = next((r for r in range(rank, len(M)) if M[r][c]), None)
        if pr is None: continue
        M[rank], M[pr] = M[pr], M[rank]
        inv = pow(M[rank][c], PR - 2, PR)
        M[rank] = [v * inv % PR for v in M[rank]]
        for r in range(len(M)):
            if r != rank and M[r][c]:
                f = M[r][c]; M[r] = [(a - f * b) % PR for a, b in zip(M[r], M[rank])]
        piv_cols.append(c); rank += 1
    free = [c for c in range(ncol) if c not in piv_cols]
    return ncol - rank, free, M, piv_cols
def monos(d): return [(i, j) for s in range(d + 1) for i in range(s + 1) for j in [s - i]]
def mul(A, B, known):
    out = {}
    for (i, j) in known:
        v = 0
        for (a, b), x in A.items():
            if a <= i and b <= j: v += x * B.get((i - a, j - b), 0)
        out[(i, j)] = v
    return out
def rational_test(B, known, d, dq):
    ms = monos(d); eqs = [(i, j) for (i, j) in known if i + j > dq]
    rows = [[B.get((i - a, j - b), 0) if (a <= i and b <= j) else 0 for (a, b) in ms] for (i, j) in eqs]
    n, *_ = nullity(rows, len(ms)); return n, len(eqs) - len(ms)
def alg2_test(B, known, d):
    ms = monos(d); B2 = mul(B, B, known)
    cols = [(k, m) for k in range(3) for m in ms]
    src = [lambda i, j: 1 if (i, j) == (0, 0) else 0, lambda i, j: B.get((i, j), 0), lambda i, j: B2.get((i, j), 0)]
    rows = [[src[k](i - a, j - b) if (a <= i and b <= j) else 0 for (k, (a, b)) in cols] for (i, j) in known]
    n, free, M, piv = nullity(rows, len(cols))
    # a null vector with P2 != 0 exists iff some free column or some pivot row touches a k = 2 column
    hasP2 = any(cols[c][0] == 2 for c in free) or any(any(M[r][c] for c in free) for r in range(len(piv)) if cols[piv[r]][0] == 2)
    return n, len(known) - len(cols), hasP2
def window(Bd, knownf, N):
    return sorted((i, j) for i in range(N) for j in range(N) if knownf(i, j)), Bd
cases = []
D, c, kn = load(1, 17, 14); cases.append(("E1", D, kn))
D2, c2, kn2 = load(-2, 16, 13); cases.append(("b=-2", D2, kn2))
cm = c_minus1(17, 14); Bm = b0_from_c({(l - 1, e): v for (l, e), v in cm.items() if l >= 1})
knm = lambda p, q: p <= 16 and q <= 14
cases.append(("-1 (control, algebraic)", {k: v for k, v in Bm.items() if v}, knm))
# synthetic rational on the E1 window: R = x^2y^2/(1 - xy - x^2y - xy^2)
R = {}
for s in range(40):
    for i in range(s + 1):
        j = s - i
        if (i, j) == (2, 2): R[(i, j)] = 1; continue
        R[(i, j)] = R.get((i - 1, j - 1), 0) + R.get((i - 2, j - 1), 0) + R.get((i - 1, j - 2), 0)
cases.append(("synthetic rational (control)", {k: v for k, v in R.items() if v}, kn))
for name, Bd, kf in cases:
    known, _ = window(Bd, kf, 40)
    print(f"== {name}: {len(known)} known coefficients, {sum(1 for k in known if Bd.get(k, 0))} nonzero")
    for d in (2, 3, 4, 5, 6, 8):
        best = None
        for dq in (d, d + 2, d + 4):
            n, margin = rational_test(Bd, known, d, dq)
            if margin >= 30 and (best is None or n > best[0]): best = (n, dq, margin)
        if best: print(f"   rational d = {d}: max nullity {best[0]} (d' = {best[1]}, margin {best[2]})")
    for d in (2, 3, 4, 5):
        n, margin, hp2 = alg2_test(Bd, known, d)
        if margin >= 30: print(f"   algebraic-2 d = {d}: nullity {n}, P2 != 0 possible: {hp2} (margin {margin})")
    sys.stdout.flush()
# ---- higher algebraic degree k (sum_{r<=k} P_r B0^r = 0, deg P_r <= d), report nullity with a nonzero top coefficient
def algk_test(B, known, k, d):
    ms = monos(d); pw = [{(0, 0): 1}, dict(B)]
    for r in range(2, k + 1): pw.append(mul(pw[-1], B, known))
    cols = [(r, m) for r in range(k + 1) for m in ms]
    rows = [[pw[r].get((i - a, j - b), 0) if (a <= i and b <= j) else 0 for (r, (a, b)) in cols] for (i, j) in known]
    n, free, M, piv = nullity(rows, len(cols))
    return n, len(known) - len(cols)
if len(sys.argv) > 1 and sys.argv[1] == "high":
    for name, Bd, kf in cases:
        known, _ = window(Bd, kf, 40)
        out = []
        for k, d in ((3, 3), (3, 5), (4, 3), (4, 5), (6, 3)):
            n, margin = algk_test(Bd, known, k, d)
            if margin >= 30: out.append(f"k={k},d={d}: nullity {n} (margin {margin})")
        print(f"== {name}: " + "; ".join(out), flush=True)
if len(sys.argv) > 1 and sys.argv[1] in ("high", "reach"):
    # how much of the window each power B0^r reaches: a power that is nearly absent makes its columns almost free,
    # so nullities of the degree-k test with large k are window artifacts (review of the 'high' run)
    for name, Bd, kf in cases:
        known, _ = window(Bd, kf, 40); q = dict(Bd); cnt = []
        for r in range(1, 7): cnt.append(sum(1 for k in known if q.get(k, 0))); q = mul(q, Bd, known)
        print(f"== {name}: min total degree {min(i + j for (i, j), v in Bd.items() if v)}; "
              f"nonzero window entries of B0^r, r = 1..6: {cnt}", flush=True)
