# Reviewer script (fresh referee of drafts_B0_rationality, 2027-01-02), copied into the repo for reproducibility.
# independent rationality / algebraicity / D-finiteness tests on B0, exact over Q (fraction-free Bareiss) and mod primes
import json, sys, random, os
HERE = os.path.dirname(os.path.abspath(__file__))
from math import gcd
def loadB(b, mirror):
    L, E = (17, 14) if b == 1 else (16, 13)
    d = json.load(open(os.path.join(HERE, "data", f"e538_tab_b{b}_{L}_{E}.json")))
    B = {tuple(map(int, k.split(','))): v for k, v in d['B0'].items()}
    box = {(p, q) for p in range(L) for q in range(E + 1)}
    known = set(box)
    if mirror:
        known |= {(q, p) for (p, q) in box}
        for (p, q), v in list(B.items()):
            if (q, p) in B: assert B[(q, p)] == v
            B.setdefault((q, p), v)
    return B, known
def rank_mod(rows, ncol, P):
    M = [[v % P for v in r] for r in rows if any(v % P for v in r)]; rk = 0
    for c in range(ncol):
        pr = next((r for r in range(rk, len(M)) if M[r][c]), None)
        if pr is None: continue
        M[rk], M[pr] = M[pr], M[rk]; inv = pow(M[rk][c], P - 2, P)
        M[rk] = [v * inv % P for v in M[rk]]
        for r in range(rk + 1, len(M)):
            if M[r][c]:
                f = M[r][c]; M[r] = [(a - f * bb) % P for a, bb in zip(M[r], M[rk])]
        rk += 1
    return rk
def rank_Q(rows, ncol):  # exact rank over Q, integer elimination with gcd normalisation
    M = [list(r) for r in rows if any(r)]; rk = 0
    for c in range(ncol):
        pr = next((r for r in range(rk, len(M)) if M[r][c]), None)
        if pr is None: continue
        M[rk], M[pr] = M[pr], M[rk]; piv = M[rk]
        for r in range(rk + 1, len(M)):
            if M[r][c]:
                a, bb = piv[c], M[r][c]
                new = [a * x - bb * y for x, y in zip(M[r], piv)]
                g = 0
                for x in new: g = gcd(g, x)
                M[r] = [x // g for x in new] if g > 1 else new
        rk += 1
    return rk
def monos(d): return [(i, s - i) for s in range(d + 1) for i in range(s + 1)]
def rat_rows(B, known, d, dq, bideg=None):
    ms = monos(d) if bideg is None else [(i, j) for i in range(bideg[0] + 1) for j in range(bideg[1] + 1)]
    eqs = [(i, j) for (i, j) in sorted(known) if i + j > dq]
    rows = [[B.get((i - a, j - b), 0) if a <= i and b <= j else 0 for (a, b) in ms] for (i, j) in eqs]
    return rows, len(ms)
def mul(A, C, known):
    return {(i, j): sum(x * C.get((i - a, j - b), 0) for (a, b), x in A.items() if a <= i and b <= j) for (i, j) in known}
def alg_rows(B, known, k, d):
    pw = [{(0, 0): 1}, {kk: v for kk, v in B.items() if kk in known}]
    for r in range(2, k + 1): pw.append(mul(pw[-1], B, known))
    ms = monos(d); cols = [(r, m) for r in range(k + 1) for m in ms]
    rows = [[pw[r].get((i - a, j - b), 0) if a <= i and b <= j else 0 for (r, (a, b)) in cols] for (i, j) in sorted(known)]
    return rows, len(cols)
def dfin_rows(B, known, r, d):  # sum_{k<=r} p_k(x,y) (x d/dx)^k B0 = 0
    ms = monos(d); cols = [(k, m) for k in range(r + 1) for m in ms]
    rows = [[(i - a) ** k * B.get((i - a, j - b), 0) if a <= i and b <= j else 0 for (k, (a, b)) in cols] for (i, j) in sorted(known)]
    return rows, len(cols)
def report(tag, rows, n, exact=False):
    nz = sum(1 for r in rows if any(r))
    s = f"{tag}: unknowns {n}, nonzero eqs {nz}"
    for P in ((1 << 61) - 1, 1000000007, 2147483647):
        s += f", null mod {P % 1000}..: {n - rank_mod(rows, n, P)}"
    if exact: s += f", null over Q: {n - rank_Q(rows, n)}"
    print(s, flush=True)
mode = sys.argv[1] if len(sys.argv) > 1 else "none"
if mode == "rat":
    for b in (1, -2):
        for mirror in (True, False):
            B, known = loadB(b, mirror)
            print(f"== b={b} mirror={mirror}: |known| {len(known)}, nonzero {sum(1 for k in known if B.get(k,0))}")
            for d, dq in ((8, 12), (8, 16), (10, 14), (12, 14), (12, 18), (14, 16)):
                rows, n = rat_rows(B, known, d, dq)
                report(f"  rational d={d} d'={dq}", rows, n, exact=(d, dq) == (8, 12))
            rows, n = rat_rows(B, known, None, 16, bideg=(6, 6)); report("  rational bideg P<=(6,6) d'=16", rows, n)
            rows, n = rat_rows(B, known, None, 12, bideg=(8, 3)); report("  rational bideg P<=(8,3) d'=12", rows, n)
if mode == "alg":
    for b in (1,):
        B, known = loadB(b, True)
        for k, d in ((2, 5), (2, 7), (3, 5), (4, 5)):
            rows, n = alg_rows(B, known, k, d); report(f"  b={b} alg k={k} d={d}", rows, n, exact=(k, d) == (2, 5))
        B, known = loadB(b, False)
        rows, n = alg_rows(B, known, 2, 5); report(f"  b={b} NO mirror alg k=2 d=5", rows, n)
if mode == "dfin":
    for b in (1, -2):
        B, known = loadB(b, True)
        for r, d in ((1, 6), (1, 8), (2, 4), (2, 6), (3, 4), (3, 5), (4, 4)):
            rows, n = dfin_rows(B, known, r, d); report(f"  b={b} D-finite(x) order {r} coeff deg {d}", rows, n)
if mode == "synth":
    # synthetic rational with a degree-8 denominator, numerator degree 12, vanishing rows 0,1 (like B0): must be found
    random.seed(1)
    Bx, known = loadB(1, True)
    Pd = {(0, 0): 1}
    for (a, b2) in monos(8):
        if (a, b2) != (0, 0) and random.random() < 0.5: Pd[(a, b2)] = -random.randint(1, 3)
    Qn = {(a, b2): random.randint(1, 5) for (a, b2) in monos(12) if a >= 2 and b2 >= 2 and random.random() < 0.5}
    R = {}
    for s in range(50):
        for i in range(s + 1):
            j = s - i
            v = Qn.get((i, j), 0) - sum(c * R.get((i - a, j - b2), 0) for (a, b2), c in Pd.items() if (a, b2) != (0, 0) and a <= i and b2 <= j)
            R[(i, j)] = v
    print("synthetic deg(P)=8, deg(Q)=12; rows0,1 zero:", all(R[k] == 0 for k in R if k[0] <= 1 or k[1] <= 1))
    for d, dq in ((7, 12), (8, 11), (8, 12), (9, 13)):
        rows, n = rat_rows(R, known, d, dq); report(f"  synth d={d} d'={dq}", rows, n)
    # E1-like control: same window, but truncate window to the E1 box-only
if mode == "minus1":
    sys.path.insert(0, HERE)
    from e538_B0_asymptotics import c_minus1, b0_from_c
    for (LM, EM) in ((17, 14), (23, 20)):
        cm = c_minus1(LM, EM); Bm = b0_from_c({(l - 1, e): v for (l, e), v in cm.items() if l >= 1})
        known = {(p, q) for p in range(LM) for q in range(EM + 1)}
        for k, d in ((2, 2), (2, 3)):
            rows, n = alg_rows(Bm, known, k, d); report(f"  -1 window ({LM},{EM}) alg k={k} d={d}", rows, n)
        rows, n = rat_rows(Bm, known, 8, 12); report(f"  -1 window ({LM},{EM}) rational 8/12", rows, n)
