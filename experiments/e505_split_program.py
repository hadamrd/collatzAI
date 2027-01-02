"""e505: the splitting program of tangent_pairs_course.md Lecture II.6 (Homework II.4), tested on tangent pairs.

Objects (base q = p = 3). A tangent pair of order k: increasing x_0<..<x_t, y_0<..<y_t, x_0 != y_0,
x_t != y_t, T_j = sum_i 3^i((-1)^{x_i}C(x_i,j) - (-1)^{y_i}C(y_i,j)) = 0 for j = 0..k.
For an integer-valued P of degree <= k: d_i(P) = eps_i (P(x_i) - P(y_i)), eps_i = (-1)^{x_i}; the carry at
a cut r < t is G_r(P) = sum_{i<=r} 3^i d_i(P) = -sum_{i>r} 3^i d_i(P).
Splitting lemma (II.6.1): (inf) max_{i<=r}|d_i(P)| <= 2*3^m and (p) 3^m | d_i(P) for all i > r  ==>  G_r(P) = 0.

Claims checked here.
 (a) Sanity: every P satisfying (inf)+(p) for some m has G_r(P) = 0 (the lemma; PROVED, so 0 violations expected).
     Same for the level-wise form II.6.1' : min(R_pre, R_suf) < 3^{max(v_pre, v_suf)} ==> G_r = 0, where
     R_pre = sum_{i<=r} 3^i|d_i|, R_suf = sum_{i>r} 3^i|d_i|, v_pre = min_{i<=r}(i + v3 d_i), v_suf likewise.
 (b) Wrong variants that must fail (non-vacuity): (inf) with 3*3^m instead of 2*3^m; (p) with 3^{m-1}.
     (At k = 1 the first one is never hit: all d_i(x) are even, and then 4*3^m is still a valid bound.)
 (c) Periodicity lemma: C(x + 3^{m+e}, n) == C(x, n) mod 3^m, e = floor(log3 n) (PROVED by Vandermonde + Kummer);
     wrong variant: period 3^{m+e-1} must fail.
 (d) For each pair and cut: which P of a rich explicit family (small binomial-basis combinations, Lucas digit
     polynomials C(x,3^s), shifted binomials C(x-a,j), products of shifted linear/binomial factors) satisfy both
     hypotheses; classify the splits as prefix-null (d_i = 0 for i <= r), suffix-null (d_i = 0 for i > r) or
     nontrivial (both parts nonzero).
 (e) Lattice search: for each m the P with (p) form a lattice Lambda_m (computed exactly, Hermite-style); LLL
     (exact rationals) w.r.t. the prefix values, then enumeration of small combinations, collects split P.
     Reports the rank of the span of all split P against rank ker(g_r) (g_r = carry functional; ker has corank 1
     iff the prefix is not itself order-k balanced), and the smallest "slack" of the lemma's contrapositive over
     the P found with G_r(P) != 0.
 (f) Decomposable pairs (g_r = 0 at some cut): does the lemma certify the decomposition, i.e. do the split P
     span all of Int_k / constants there?
 (g) Exact decision (no search) of "is there a NONTRIVIAL II.6.1 split at cut r": room (r = 0 or t-1), Prop U
     (suffix matrix has a k x k minor prime to 3 => every split is prefix-null), ker g_r = V^r (suffix rank 1), and
     for k = 3, suffix rank 2 with trivial 3-adic invariants: a split is nontrivial only if
     dist_inf(d_pre(U), R d_pre(W0)) <= 2, W0 = generator of the suffix-null lattice, U completing a basis of
     ker g_r (exact LP over the breakpoints, with a grid cross-check). Search results must not contradict it.
 (h) Decomposition profile: j_r = largest j with the prefix balanced for T_1..T_j; both halves are checked to be
     tangent pairs of order >= j_r, and N >= M(j) + max(x_r, y_r) - |delta_r| (PROVED-paper) is checked.
 (i) The level-wise certificate for P = x at each cut (sum_{i<=r} 3^i|delta_i| < 3^{min_{i>r}(i + v3 delta_i)}).

Pairs: the three minimal pairs of Fact II.1.4 plus ALL translation-primitive (min(x_0, y_0) = 1) tangent pairs
of span <= S_k, found by exhaustive DFS with exact 3-adic pruning (T_j == 0 mod 3^{L+1} after L+1 levels is
necessary because later levels contribute multiples of 3^{L+1}). Pairs are canonicalised x_0 < y_0.

Usage: python3 e505_split_program.py [S1 S2 S3]        (defaults 16 30 72; reference run 26 36 72, ~10 min)
"""
import sys, time
from math import comb
from fractions import Fraction
from itertools import product
from collections import defaultdict, Counter

K3 = 3


def v3(n):
    if n == 0: return 10**9
    n = abs(n); v = 0
    while n % 3 == 0: n //= 3; v += 1
    return v


def m_inf(maxabs):
    m = 0
    while maxabs > 2 * 3**m: m += 1
    return m


# ---------------------------------------------------------------- pair generation
def gen(k, S, maxlen=None, budget=3 * 10**8):
    c = [[(-1)**n * comb(n, j) for j in range(k + 1)] for n in range(S + 1)]
    key = [tuple(v % 3 for v in c[n]) for n in range(S + 1)]
    out = []; nodes = [0]

    def dfs(L, x, y, T, X, Y):
        nodes[0] += 1
        if nodes[0] > budget: raise RuntimeError("budget")
        if maxlen and L >= maxlen: return
        pw = 3**L
        tau = tuple((-(T[j] // pw)) % 3 for j in range(k + 1))
        buck = defaultdict(list)
        for yy in range(y + 1, S + 1): buck[key[yy]].append(yy)
        for xx in range(x + 1, S + 1):
            if L == 0 and xx > 1: break          # translation-primitive: x_0 = 1 < y_0 (canonical x_0 < y_0)
            kx = key[xx]
            need = tuple((kx[j] - tau[j]) % 3 for j in range(k + 1))
            for yy in buck.get(need, ()):
                if L == 0 and yy <= xx: continue
                T2 = [T[j] + pw * (c[xx][j] - c[yy][j]) for j in range(k + 1)]
                X2 = X + (xx,); Y2 = Y + (yy,)
                if xx != yy and not any(T2): out.append((X2, Y2))
                dfs(L + 1, xx, yy, T2, X2, Y2)
    dfs(0, 0, 0, [0] * (k + 1), (), ())
    return out, nodes[0]


def psums(w):
    s = 0; out = []
    for a in w: s += a; out.append(s)
    return tuple(out)


def Tvec(X, Y, J):
    return [sum(3**i * ((-1)**X[i] * comb(X[i], j) - (-1)**Y[i] * comb(Y[i], j)) for i in range(len(X)))
            for j in range(J + 1)]


def exact_order(X, Y, cap=12):
    T = Tvec(X, Y, cap); o = -1
    for j in range(cap + 1):
        if T[j] != 0: break
        o = j
    return o


# ---------------------------------------------------------------- polynomials in the binomial basis
def binom_poly(x, j):
    """C(x, j) for any integer x (generalised binomial, integer-valued)."""
    if j < 0: return 0
    r = 1
    for i in range(j): r *= (x - i)
    f = 1
    for i in range(2, j + 1): f *= i
    return r // f


def coeffs_from_values(vals, k):
    """integer-valued P of degree <= k given by values at 0..k -> Newton/binomial coefficients c_0..c_k."""
    c = []
    diff = list(vals)
    for j in range(k + 1):
        c.append(diff[0])
        diff = [diff[i + 1] - diff[i] for i in range(len(diff) - 1)]
    return c


def family(k, N, pts):
    """explicit family: list of (name, coefficient vector c_1..c_k) (constant dropped: d_i ignores it)."""
    fam = {}

    def add(name, f):
        vals = [f(x) for x in range(k + 1)]
        c = coeffs_from_values(vals, k)
        # verify the representation on a few more points (catches degree > k)
        for x in (k + 1, k + 7, -3, N):
            if sum(c[j] * binom_poly(x, j) for j in range(k + 1)) != f(x): return
        key = tuple(c[1:])
        if any(key) and key not in fam and tuple(-u for u in key) not in fam: fam[key] = name
    for s in range(3):
        if 3**s <= k: add(f"C(x,{3**s})", lambda x, s=s: binom_poly(x, 3**s))
    for cc in product(range(-3, 4), repeat=k):
        if any(cc): add(f"comb{cc}", lambda x, cc=cc: sum(cc[j - 1] * binom_poly(x, j) for j in range(1, k + 1)))
    for j in range(1, k + 1):
        for a in range(-2, N + 3):
            add(f"C(x-{a},{j})", lambda x, a=a, j=j: binom_poly(x - a, j))
    near = sorted(set(pts) | {p + d for p in pts for d in (-1, 1)})
    if k >= 2:
        for a in near:
            for b in near:
                if a <= b: add(f"(x-{a})(x-{b})", lambda x, a=a, b=b: (x - a) * (x - b))
    if k >= 3:
        for a in near:
            for b in near:
                add(f"(x-{a})C(x-{b},2)", lambda x, a=a, b=b: (x - a) * binom_poly(x - b, 2))
        nn = sorted(set(pts))
        for a in nn:
            for b in nn:
                for c0 in nn:
                    if a <= b <= c0: add(f"(x-{a})(x-{b})(x-{c0})", lambda x, a=a, b=b, c0=c0: (x - a) * (x - b) * (x - c0))
    return [(nm, list(key)) for key, nm in fam.items()]


# ---------------------------------------------------------------- exact linear algebra
def rank_Q(rows):
    M = [[Fraction(v) for v in r] for r in rows if any(r)]
    if not M: return 0
    n = len(M[0]); rk = 0
    for col in range(n):
        piv = next((i for i in range(rk, len(M)) if M[i][col] != 0), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]
        for i in range(len(M)):
            if i != rk and M[i][col] != 0:
                f = M[i][col] / M[rk][col]
                M[i] = [a - f * b for a, b in zip(M[i], M[rk])]
        rk += 1
        if rk == len(M): break
    return rk


def smith3(Dm, k):
    """rank over Q and 3-adic valuations a_1 <= .. <= a_rho of the elementary divisors of the integer matrix Dm
    (rows x k), from e_l = min v3 of the l x l minors: a_l = e_l - e_{l-1}."""
    from itertools import combinations
    rows = len(Dm)
    if rows == 0: return 0, []

    def det(M):
        if len(M) == 1: return M[0][0]
        return sum((-1)**c * M[0][c] * det([row[:c] + row[c + 1:] for row in M[1:]]) for c in range(len(M)))
    e = [0]; rho = 0
    for l in range(1, min(rows, k) + 1):
        best = None
        for R in combinations(range(rows), l):
            for C in combinations(range(k), l):
                dv = det([[Dm[i][j] for j in C] for i in R])
                if dv:
                    vv = v3(dv)
                    if best is None or vv < best: best = vv
        if best is None: break
        e.append(best); rho = l
    return rho, [e[l] - e[l - 1] for l in range(1, rho + 1)]


def lattice_lambda(Dsuf, k, m):
    """basis (rows, coefficient vectors c_1..c_k) of {c : 3^m | sum_j c_j D[i][j] for every suffix row i}."""
    B = [[1 if a == b else 0 for b in range(k)] for a in range(k)]
    M = 3**m
    if M == 1: return B
    for a in Dsuf:
        u = [sum(a[j] * b[j] for j in range(k)) for b in B]
        # unimodular row operations on B so that u = (g, 0, ..., 0)
        while sum(1 for x in u if x != 0) > 1:
            nz = [l for l in range(k) if u[l] != 0]
            p = min(nz, key=lambda l: abs(u[l]))
            for l in nz:
                if l != p:
                    q = u[l] // u[p]
                    B[l] = [x - q * y for x, y in zip(B[l], B[p])]; u[l] -= q * u[p]
        nz = [l for l in range(k) if u[l] != 0]
        if nz:
            p = nz[0]; g = abs(u[p])
            from math import gcd
            mult = M // gcd(g, M)
            B[p] = [mult * x for x in B[p]]
    return B


def lll(B, delta=Fraction(3, 4)):
    B = [list(map(int, b)) for b in B]
    n = len(B)

    def dot(a, b): return sum(x * y for x, y in zip(a, b))

    def gso(B):
        Bs = []; mu = [[Fraction(0)] * n for _ in range(n)]
        for i in range(n):
            v = [Fraction(x) for x in B[i]]
            for j in range(i):
                mu[i][j] = dot(B[i], Bs[j]) / dot(Bs[j], Bs[j])
                v = [a - mu[i][j] * b for a, b in zip(v, Bs[j])]
            Bs.append(v)
        return Bs, mu
    Bs, mu = gso(B); kk = 1
    while kk < n:
        for j in range(kk - 1, -1, -1):
            q = round(mu[kk][j])
            if q:
                B[kk] = [a - q * b for a, b in zip(B[kk], B[j])]
                Bs, mu = gso(B)
        if dot(Bs[kk], Bs[kk]) >= (delta - mu[kk][kk - 1]**2) * dot(Bs[kk - 1], Bs[kk - 1]):
            kk += 1
        else:
            B[kk], B[kk - 1] = B[kk - 1], B[kk]
            Bs, mu = gso(B); kk = max(kk - 1, 1)
    return B


# ---------------------------------------------------------------- analysis of one pair
def analyse(X, Y, k, famlist=None, lattice=True, Z=3, verbose=False):
    t = len(X) - 1
    eps = [(-1)**X[i] for i in range(t + 1)]
    D = [[eps[i] * (binom_poly(X[i], j) - binom_poly(Y[i], j)) for j in range(1, k + 1)] for i in range(t + 1)]
    N = max(X[-1], Y[-1])
    if famlist is None: famlist = family(k, N, list(X) + list(Y))
    res = []
    for r in range(t):
        g = [sum(3**i * D[i][j] for i in range(r + 1)) for j in range(k)]
        rec = dict(r=r, g=g, decomposable=not any(g), viol=0, viol_sharp=0, wrong_inf=0, wrong_p=0,
                   splits=Counter(), nontriv=[], lucas=[], split_vecs=[], nontriv_vecs=[], slack=None,
                   sharp=Counter(), sharp_vecs=[], sharp_nt=[], per_m=defaultdict(Counter))
        Dpre, Dsuf = D[:r + 1], D[r + 1:]
        rp, rs, ra = rank_Q(Dpre), rank_Q(Dsuf), rank_Q(D)
        rec['dim_triv'] = (k - rp) + (k - rs) - (k - ra)       # dim(V_r + V^r), the trivially balanced P
        rec['smith'] = smith3(Dsuf, k)                          # (rank, 3-adic elementary divisor valuations)

        def test(nm, c, mmax=None):
            d = [sum(c[j] * D[i][j] for j in range(k)) for i in range(t + 1)]
            pre, suf = d[:r + 1], d[r + 1:]
            G = sum(3**i * d[i] for i in range(r + 1))
            assert G == -sum(3**i * d[i] for i in range(r + 1, t + 1))
            mi = m_inf(max(abs(x) for x in pre))
            mp = min((v3(x) for x in suf if x), default=10**9)
            split = mi <= mp
            if not nm.startswith("lat"):
                for mm in range(0, 13):
                    io, po = mm >= mi, mm <= mp
                    pm = rec["per_m"][mm]; pm["P"] += 1; pm["inf"] += io; pm["p"] += po; pm["both"] += (io and po)
                    if io and po and any(pre) and any(suf): pm["both,nontrivial"] += 1
            # level-wise certificate: min(real bound from either side) < 3^(max valuation bound from either side)
            Rpre = sum(3**i * abs(d[i]) for i in range(r + 1)); Rsuf = sum(3**i * abs(d[i]) for i in range(r + 1, t + 1))
            vpre = min((i + v3(d[i]) for i in range(r + 1) if d[i]), default=10**6)
            vsuf = min((i + v3(d[i]) for i in range(r + 1, t + 1) if d[i]), default=10**6)
            sharp = min(Rpre, Rsuf) < 3**min(max(vpre, vsuf), 500)
            if split and G: rec['viol'] += 1
            if sharp and G: rec['viol_sharp'] += 1
            if sharp:
                kd = 'prefix-null' if not any(pre) else ('suffix-null' if not any(suf) else 'nontrivial')
                rec['sharp'][kd] += 1; rec['sharp_vecs'].append(c)
                if kd == 'nontrivial' and len(rec['sharp_nt']) < 4: rec['sharp_nt'].append((nm, pre, suf))
            # wrong variant 1: (inf) with 3*3^m
            mi3 = 0
            while max(abs(x) for x in pre) > 3 * 3**mi3: mi3 += 1
            if mi3 <= mp and G: rec['wrong_inf'] += 1
            # wrong variant 2: (p) with 3^{m-1}
            if mi <= mp + 1 and G: rec['wrong_p'] += 1
            # parity-strengthened lemma: all d_i even ==> (inf) with 4*3^m suffices; wrong variant 6*3^m
            if all(x % 2 == 0 for x in d):
                for B_, key_ in ((4, 'par4_viol'), (6, 'par6_hit')):
                    mq = 0
                    while max(abs(x) for x in pre) > B_ * 3**mq: mq += 1
                    if mq <= mp and G: rec[key_] = rec.get(key_, 0) + 1
            kind = None
            if split:
                kind = 'prefix-null' if not any(pre) else ('suffix-null' if not any(suf) else 'nontrivial')
                rec['splits'][kind] += 1
                rec['split_vecs'].append(c)
                if kind == 'nontrivial':
                    rec['nontriv_vecs'].append(c)
                    if len(rec['nontriv']) < 6: rec['nontriv'].append((nm, mi, mp, pre, suf))
            elif G:
                # lemma contrapositive slack: log3(max|pre|/(2*3^mp)) > 0; record the smallest
                s = (mi - mp, nm, max(abs(x) for x in pre), mp)
                if rec['slack'] is None or s[0] < rec['slack'][0]: rec['slack'] = s
            if nm.startswith('C(x,') and nm.count(',') == 1:
                rec['lucas'].append((nm, G, mi, mp, split))
            return split
        for nm, c in famlist:
            test(nm, c)
        if lattice:
            Dsuf = D[r + 1:]
            big = max(max(abs(x) for x in D[i]) for i in range(r + 1))
            W = 10**4
            for m in range(0, m_inf(big * 4) + 3):
                Lb = lattice_lambda(Dsuf, k, m)
                emb = [[W * sum(b[j] * D[i][j] for j in range(k)) for i in range(r + 1)] + list(b) for b in Lb]
                R = lll(emb)
                # recover coefficient vectors (last k coordinates)
                basis = [row[-k:] for row in R]
                for z in product(range(-Z, Z + 1), repeat=k):
                    if not any(z): continue
                    c = [sum(z[l] * basis[l][j] for l in range(k)) for j in range(k)]
                    if any(c): test(f"lat(m={m},z={z})", c)
        rec['rank_split'] = rank_Q(rec['split_vecs']) if rec['split_vecs'] else 0
        rec['rank_nontriv'] = rank_Q(rec['nontriv_vecs']) if rec['nontriv_vecs'] else 0
        rec['rank_ker'] = k if rec['decomposable'] else k - 1
        rec['rank_sharp'] = rank_Q(rec['sharp_vecs']) if rec['sharp_vecs'] else 0
        rho, avals = rec['smith']
        rec['unit_minor'] = (rho == k and avals[-1] == 0)
        if rec['unit_minor'] and rec['splits']['nontrivial']: rec['propU_violation'] = True
        del rec['split_vecs'], rec['nontriv_vecs'], rec['sharp_vecs']
        res.append(rec)
    return res


def periodicity_check():
    bad = 0; wrong_fail = 0; tested = 0
    for n in range(1, 10):
        e = 0
        while 3**(e + 1) <= n: e += 1
        for m in range(1, 5):
            per = 3**(m + e); ok_wrong = True
            for x in range(-60, 200):
                tested += 1
                if (binom_poly(x + per, n) - binom_poly(x, n)) % 3**m: bad += 1
                if (binom_poly(x + per // 3, n) - binom_poly(x, n)) % 3**m: ok_wrong = False
            if not ok_wrong: wrong_fail += 1
    return bad, wrong_fail, tested



MKNOWN = {0: 2, 1: 8, 2: 21, 3: 63}


def decomp_profile(X, Y, k):
    """per cut r: j_r = largest j <= k with the prefix (levels <= r) balanced for T_1..T_j (T_0 is automatic);
    for j_r >= 1 build the trimmed prefix pair and the trimmed, rescaled, translated suffix pair, check both are
    tangent pairs of order >= j_r exactly, and check N >= M(j) + N_r - |delta_r| (PROVED-paper inequality)."""
    t = len(X) - 1; N = max(X[-1], Y[-1]); out = []
    for r in range(t):
        T = Tvec(X[:r + 1], Y[:r + 1], k); j = 0
        while j < k and T[j + 1] == 0: j += 1
        rec = dict(r=r, j=j)
        if j >= 1:
            rp = max(i for i in range(r + 1) if X[i] != Y[i])
            PX, PY = X[:rp + 1], Y[:rp + 1]
            r2 = min(i for i in range(r + 1, t + 1) if X[i] != Y[i])
            c = min(X[r2], Y[r2]) - 1
            SX, SY = tuple(x - c for x in X[r2:]), tuple(y - c for y in Y[r2:])
            okP = exact_order(PX, PY) >= j and PX[0] != PY[0] and PX[-1] != PY[-1]
            okS = exact_order(SX, SY) >= j and SX[0] != SY[0] and SX[-1] != SY[-1]
            Nr = max(X[r], Y[r])
            rec.update(okP=okP, okS=okS, spanP=max(PX[-1], PY[-1]), spanS=max(SX[-1], SY[-1]),
                       ineq=(N >= MKNOWN[j] + Nr - abs(X[r] - Y[r])) if j in MKNOWN else None)
        out.append(rec)
    return out


def xcert(X, Y, r):
    """level-wise certificate for P = x at cut r (sum_{i<=r}3^i|delta_i| < 3^{min_{i>r}(i + v3 delta_i)})."""
    d = [x - y for x, y in zip(X, Y)]
    return sum(3**i * abs(d[i]) for i in range(r + 1)) < 3**min(min((i + v3(d[i]) for i in range(r + 1, len(d)) if d[i]), default=500), 500)

def int_kernel_row(g, k):
    """integer basis of {c in Z^k : g.c = 0} (g a nonzero integer row)."""
    B = [[1 if a == b else 0 for b in range(k)] for a in range(k)]
    u = list(g)
    while sum(1 for x in u if x != 0) > 1:
        nz = [l for l in range(k) if u[l] != 0]
        p = min(nz, key=lambda l: abs(u[l]))
        for l in nz:
            if l != p:
                q = u[l] // u[p]
                B[l] = [x - q * y for x, y in zip(B[l], B[p])]; u[l] -= q * u[p]
    return [B[l] for l in range(k) if u[l] == 0]


def dist_line_inf(a, w):
    """min over real tau of max_i |a_i + tau w_i| (exact, Fractions)."""
    cands = set()
    n = len(a)
    for i in range(n):
        if w[i]: cands.add(Fraction(-a[i], w[i]))
        for j in range(n):
            for s in (1, -1):
                den = w[i] - s * w[j]
                if den: cands.add(Fraction(-(a[i] - s * a[j]), den))
    if not cands: cands = {Fraction(0)}
    return min((max(abs(a[i] + tau * w[i]) for i in range(n)), tau) for tau in cands)


def exact_split_decision(X, Y, k, r):
    """Decide exactly whether a NONTRIVIAL II.6.1 split exists at cut r (Proposition U and its rank-(k-2) extension).
    Returns (verdict, detail). verdict in {'none (room)', 'none (Prop U)', 'none (ker = V^r)', 'none (dist>2)',
    'EXISTS (dist<2)', 'boundary', 'undecided'}."""
    t = len(X) - 1
    if r == 0: return 'none (room)', 'one-level prefix'
    if r == t - 1: return 'none (room)', 'one-level suffix'
    eps = [(-1)**X[i] for i in range(t + 1)]
    D = [[eps[i] * (binom_poly(X[i], j) - binom_poly(Y[i], j)) for j in range(1, k + 1)] for i in range(t + 1)]
    Dpre, Dsuf = D[:r + 1], D[r + 1:]
    rho, av = smith3(Dsuf, k)
    if any(av): return 'undecided', f'suffix 3-adic invariants {av}'
    if rho == k: return 'none (Prop U)', 'unit k x k minor in the suffix'
    g = [sum(3**i * D[i][j] for i in range(r + 1)) for j in range(k)]
    if not any(g): return 'undecided', 'decomposable cut'
    if rho == 1 and k - 1 == k - rho: return 'none (ker = V^r)', 'suffix rank 1: ker g_r = V^r'
    if k == 3 and rho == 2:
        from math import gcd
        rows = [Dsuf[i] for i in range(len(Dsuf))]
        R2 = None
        for i in range(len(rows)):
            for j in range(i + 1, len(rows)):
                a, b = rows[i], rows[j]
                w = [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]
                if any(w): R2 = w; break
            if R2: break
        G0 = gcd(gcd(abs(R2[0]), abs(R2[1])), abs(R2[2])); W0 = [x // G0 for x in R2]
        assert all(sum(row[j] * W0[j] for j in range(3)) == 0 for row in Dsuf)
        kb = int_kernel_row(g, k)
        assert len(kb) == 2
        # coordinates of W0 in the kernel basis
        M = [[kb[0][j], kb[1][j]] for j in range(3)]
        sol = None
        for j1 in range(3):
            for j2 in range(j1 + 1, 3):
                det = M[j1][0] * M[j2][1] - M[j1][1] * M[j2][0]
                if det:
                    a1 = Fraction(W0[j1] * M[j2][1] - M[j1][1] * W0[j2], det)
                    a2 = Fraction(M[j1][0] * W0[j2] - W0[j1] * M[j2][0], det)
                    sol = (a1, a2); break
            if sol: break
        a1, a2 = sol; assert a1.denominator == 1 and a2.denominator == 1
        a1, a2 = int(a1), int(a2)
        # U with a1*g2 - a2*g1 = 1 (W0 primitive in Z^3, hence in the kernel lattice)
        def egcd(a, b):
            if b == 0: return (a, 1, 0)
            gg, x, y = egcd(b, a % b); return (gg, y, x - (a // b) * y)
        gg, s1, s2 = egcd(a1, a2)      # s1*a1 + s2*a2 = gg = +-1
        assert abs(gg) == 1
        U = [(-s2) * kb[0][j] + s1 * kb[1][j] for j in range(3)]
        dU = [sum(U[j] * Dpre[i][j] for j in range(3)) for i in range(r + 1)]
        dW = [sum(W0[j] * Dpre[i][j] for j in range(3)) for i in range(r + 1)]
        dist, tau_star = dist_line_inf(dU, dW)
        if dist < 2: return 'EXISTS (dist<2)', f'dist={dist}'
        if dist == 2: return 'boundary', 'dist=2'
        # independent check: grid over tau around the LP optimum must not go below the exact value
        lo = tau_star
        grid = min(max(abs(dU[i] + (float(lo) + tc / 1e4) * dW[i]) for i in range(r + 1)) for tc in range(-100000, 100001))
        assert grid >= float(dist) - 1e-6 and grid <= float(dist) + 1e-3, (grid, dist)
        return 'none (dist>2)', f'dist_inf(d_pre(U), R d_pre(W0)) = {float(dist):.4g} (grid check {grid:.4g}); W0={W0} U={U}'
    return 'undecided', f'rho={rho}'


def show_cut(rec):
    rho, av = rec['smith']
    print(f"  cut r={rec['r']}: g_r={rec['g']}  suffix Smith: rank {rho}, 3-adic invariants {av}  unit minor={rec['unit_minor']}"
          f"  dim(V_r+V^r)={rec['dim_triv']}  ker rank={rec['rank_ker']}")
    print(f"     II.6.1 splits {dict(rec['splits'])} span rank {rec['rank_split']} (nontrivial rank {rec['rank_nontriv']});"
          f"  level-wise cert {dict(rec['sharp'])} span rank {rec['rank_sharp']};  violations {rec['viol']},{rec['viol_sharp']};"
          f"  wrong-variant hits {rec['wrong_inf']},{rec['wrong_p']}")
    pmv = rec['per_m']; P0 = pmv[0]['P']
    print(f"     explicit family ({P0} P): per m [#(inf), #(p), #both, #both nontrivial]: " + '  '.join(f"m={mm}:{pmv[mm]['inf']},{pmv[mm]['p']},{pmv[mm]['both']},{pmv[mm]['both,nontrivial']}" for mm in range(0, 13)))
    for nm, G, mi, mp, sp in rec['lucas']:
        print(f"     Lucas {nm}: G_r={G}  m_inf={mi}  m_p={mp if mp < 10**8 else 'inf'}  split={sp}")
    for nt_ in rec['nontriv'][:3]:
        print(f"     nontrivial II.6.1 split: {nt_[0]}  m_inf={nt_[1]} m_p={nt_[2]}  d_pre={nt_[3]} d_suf={nt_[4]}")
    for nt_ in rec['sharp_nt'][:3]:
        print(f"     nontrivial level-wise cert: {nt_[0]}  d_pre={nt_[1]} d_suf={nt_[2]}")
    if rec['slack']:
        print(f"     closest non-split with G_r!=0: m_inf-m_p={rec['slack'][0]} via {rec['slack'][1]} (max|d_pre|={rec['slack'][2]}, m_p={rec['slack'][3]})")


def main():
    S = [None, 16, 30, 72]
    if len(sys.argv) >= 4: S = [None] + [int(a) for a in sys.argv[1:4]]
    t0 = time.time()
    bad, wf, nt = periodicity_check()
    print(f"(c) periodicity C(x+3^(m+e),n) = C(x,n) mod 3^m, n<=9, m<=4: {bad} failures in {nt} tests; "
          f"wrong period 3^(m+e-1) fails in {wf}/36 (n,m) cases")
    minimal = {1: ((1, 5), (7, 1)), 2: ((1, 11, 7), (7, 13, 1)), 3: ((1, 15, 2, 13, 21, 9), (19, 3, 32, 1, 7, 1)),
               # constructed decomposable order-1 pair (prefix = minimal pair, suffix gaps divisible by 6)
               'dec1': ((1, 5, 21, 1), (7, 1, 1, 13))}
    for kk in (1, 2, 3, 'dec1'):
        k = 1 if kk == 'dec1' else kk
        X, Y = psums(minimal[kk][0]), psums(minimal[kk][1])
        T = Tvec(X, Y, k + 1)
        print(f"\n=== {'minimal' if kk != 'dec1' else 'constructed'} pair k={k}: x={X} y={Y} T_0..T_{k+1}={T} delta={[a-b for a,b in zip(X,Y)]}")
        print(f"  staircase a_i = i + v3(delta_i): {[i + v3(X[i]-Y[i]) for i in range(len(X))]};"
              f"  decomposition profile: {decomp_profile(X, Y, k)};  x level-wise certified at cuts {[r for r in range(len(X)-1) if xcert(X, Y, r)]}")
        for rec in analyse(X, Y, k):
            show_cut(rec); print(f"     exact II.6.1 nontrivial-split decision: {exact_split_decision(X, Y, k, rec['r'])}")
    for k in (1, 2, 3):
        tk = time.time()
        pairs, nodes = gen(k, S[k])
        pairs.sort(key=lambda p: (max(p[0][-1], p[1][-1]), p))
        spans = Counter(max(p[0][-1], p[1][-1]) for p in pairs)
        print(f"\n=== k={k}: {len(pairs)} primitive tangent pairs of span <= {S[k]} ({nodes} DFS nodes, {time.time()-tk:.1f}s); "
              f"least spans {sorted(spans.items())[:6]}")
        print(f"  |delta_t| distribution: {sorted(Counter(abs(p[0][-1]-p[1][-1]) for p in pairs).items())[:8]};"
              f"  exact orders: {sorted(Counter(exact_order(*p) for p in pairs).items())}")
        agg = Counter(); ex = defaultdict(list)
        lat = len(pairs) <= 800
        for (X, Y) in pairs:
            for rec in analyse(X, Y, k, lattice=lat, Z=2):
                agg["cuts"] += 1
                vd = exact_split_decision(X, Y, k, rec["r"])[0]; agg["exact: " + vd] += 1
                if rec["splits"]["nontrivial"] and vd.startswith("none"): agg["EXACT-vs-SEARCH CONFLICT"] += 1
                for key in ('viol', 'viol_sharp', 'wrong_inf', 'wrong_p'): agg[key] += rec[key]
                for key in ('par4_viol', 'par6_hit'): agg[key] += rec.get(key, 0)
                agg['unit minor'] += rec['unit_minor']
                if rec.get('propU_violation'): agg['PROP U VIOLATION'] += 1
                if rec['splits']['nontrivial']:
                    agg['cuts with nontrivial II.6.1 split'] += 1; ex['nt'].append((X, Y, rec))
                if rec['sharp']['nontrivial']:
                    agg['cuts with nontrivial level-wise cert'] += 1; ex['snt'].append((X, Y, rec))
                if rec['rank_split'] > rec['dim_triv']: agg['II.6.1 span > trivial'] += 1; ex['beyond'].append((X, Y, rec))
                if rec['rank_sharp'] > rec['dim_triv']: agg['level-wise span > trivial'] += 1
                if not rec['decomposable']:
                    agg[f"nondecomp cuts: dim_triv={rec['dim_triv']} II61={rec['rank_split']} lw={rec['rank_sharp']} ker={rec['rank_ker']}"] += 1
                if rec['rank_split'] < rec['dim_triv']: agg['II.6.1 span < trivial (search incomplete)'] += 1
                if rec['decomposable']:
                    agg['decomposable cuts'] += 1
                    if rec['rank_split'] == k: agg['decomposable certified by II.6.1'] += 1; ex['cert'].append((X, Y, rec))
                    if rec['rank_sharp'] == k: agg['decomposable certified level-wise'] += 1
        dagg = Counter(); dex = []
        for (X, Y) in pairs:
            prof = decomp_profile(X, Y, k)
            js = [p['j'] for p in prof]
            dagg[f"max j_r={max(js)}"] += 1
            for p in prof:
                if p['j'] >= 1:
                    dagg['decomp cuts'] += 1
                    dagg['both halves tangent'] += (p['okP'] and p['okS'])
                    dagg['ineq holds'] += bool(p['ineq'])
                    dagg['x level-wise certified'] += xcert(X, Y, p['r'])
                    if len(dex) < 3: dex.append((X, Y, p))
        print(f"  decomposition profile (j_r = prefix balance order): {dict(dagg)}")
        for X, Y, p in dex: print(f"    e.g. x={X} y={Y}: {p}")
        print(f"  lattice search: {lat};  totals: {dict(agg)}")
        for key, lab in (('nt', 'nontrivial II.6.1 split'), ('cert', 'certified decomposition'), ('snt', 'nontrivial level-wise')):
            for X, Y, rec in ex[key][:2]:
                print(f"  example {lab}: x={X} y={Y}  delta={[a-b for a,b in zip(X,Y)]}"); show_cut(rec)
    print(f"\ntotal time {time.time()-t0:.1f}s")


if __name__ == "__main__":
    main()
