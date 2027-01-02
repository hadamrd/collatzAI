"""e506: growth of M_q(2), the minimal span of order-2 tangent pairs in base q (course Homework II.5).

Claims checked (write-up: paper/drafts_mq2.md):
  (R) Carry reformulation (PROVED, paper): with m_i = (x_i+y_i)/2, d_i = eps_i (x_i-y_i)/2, the carries
      G_r = sum_{i<=r} q^i d_i = q^{r+1} g_r (g_r integers, d_i = q g_i - g_{i-1}) and
      T_0 = T_1 = T_2 = 0  <=>  parity coupling and  sum_{r<t} q^r g_r (m_{r+1} - m_r) = 0.
      The sign of e_i = (x_i-y_i)/2 is forced: e_i = (-1)^{m_i+d_i} d_i.
  (U) Upper bound (PROVED, paper): the two-carry family g = (a, -1),
      x = (1, 1+q(a+b-1)-a, q(a+b)+ab), y = (1+2qa, 1+q(a+b+1)+a, 2+q(a+b)+ab) (parity/size conditions in the
      note) gives M_q(2) <= 2q^{3/2} + 4q + 4 sqrt q + 7; for q = a^2, a odd, exactly 2q^{3/2}+2q+sqrt q+2.
  (L) Lower bound (PROVED, paper, q >= 8; q <= 7 from the exact values): every order-2 pair has
      N > L(q) = 2(q-1) sqrt(q+1) + 2q - 1/q.
  (D) Exact M_q(2) by Dijkstra on the carry graph (c/e506_mq2_dijkstra.c; exhaustive over all lengths).
Checks: every witness is rebuilt as two integer words and T_0, T_1, T_2 are recomputed exactly from binomials
(round trip through (R)); independent brute force over letters (no reformulation) for q = 2..10; sympy identity
for (U) with the sign pattern on all residues mod 2; per-pair audit of every inequality of (L) on all pairs of
span <= S (brute force, q <= 7), on random valid pairs (q up to 512) and on all minimal witnesses; wrong variants
that must FAIL on the exact data: N >= 2q^{3/2}+2q+sqrt q, N > L(q)+2 sqrt q, N >= 2.1 q^{3/2}, N >= 2q^{3/2}+2.5q;
and the case-(a) exclusion inequality must fail exactly for q <= 7.
Usage (run through ./run_capped.sh --mem=2 --rss=3 --cores=1):
  python e506_mq2_growth.py build                      # compile the C helper to experiments/bin/e506
  python e506_mq2_growth.py family QMAX                # check (U) exactly for q = 2..QMAX (used: 3000)
  python e506_mq2_growth.py symbolic                   # (U) as a sympy polynomial identity in (q, a, b)
  python e506_mq2_growth.py data QLIST [TMAX [FILE]]   # exact M_q(2) (QLIST like 2-300 or 400,1000), verify, append
  python e506_mq2_growth.py brute QMAX                 # independent brute force q = 2..QMAX (used: 10)
  python e506_mq2_growth.py audit                      # per-pair audit of (L) + wrong variants (needs data file)
  python e506_mq2_growth.py structure FILE             # shape of the minimal pairs
  python e506_mq2_growth.py large QLIST                # L(q) < M_q(2) <= constructive family3(q), large q
  python e506_mq2_growth.py fit FILE                   # fits on a data file written by 'data'
Data: experiments/data/e506_mq2.txt (q M t g Delta familybound). Runs: q=2..300 ~3 min, q=2000 ~4 min CPU, 1.2 GB.
"""
import sys, os, subprocess, random, math
from math import comb, sqrt, isqrt

HERE = os.path.dirname(os.path.abspath(__file__))
BIN = os.path.join(HERE, 'bin', 'e506')
SRC = os.path.join(HERE, 'c', 'e506_mq2_dijkstra.c')


def Tj(x, y, q, j):
    return sum(q ** i * ((-1) ** x[i] * comb(x[i], j) - (-1) ** y[i] * comb(y[i], j)) for i in range(len(x)))


def check_pair(x, y, q, k=2):
    """exact check of the definition; returns span"""
    assert len(x) == len(y) and len(x) >= 1
    assert all(v >= 1 for v in x + y)
    assert all(x[i] < x[i + 1] and y[i] < y[i + 1] for i in range(len(x) - 1))
    assert x[0] != y[0] and x[-1] != y[-1]
    for j in range(k + 1):
        assert Tj(x, y, q, j) == 0, (j, x, y)
    return max(x[-1], y[-1])


def pair_from_carries(q, g, m):
    """g = [g_0..g_{t-1}], m = [m_0..m_t]; returns (x, y)"""
    t = len(g)
    gg = [0] + list(g) + [0]                       # gg[i+1] = g_i, g_{-1} = g_t = 0
    x, y = [], []
    for i in range(t + 1):
        d = q * gg[i + 1] - gg[i]
        e = d if (m[i] + d) % 2 == 0 else -d
        x.append(m[i] + e); y.append(m[i] - e)
    return x, y


def carries_of_pair(x, y, q):
    """inverse map: (g, m, d, e, Delta)"""
    t = len(x) - 1
    m = [(a + b) // 2 for a, b in zip(x, y)]
    e = [(a - b) // 2 for a, b in zip(x, y)]
    d = [(-1) ** x[i] * e[i] for i in range(t + 1)]
    G = 0; g = []
    for r in range(t):
        G += q ** r * d[r]
        assert G % q ** (r + 1) == 0
        g.append(G // q ** (r + 1))
    G += q ** t * d[t]; assert G == 0
    D = [m[r + 1] - m[r] for r in range(t)]
    return g, m, d, e, D


# ---------------------------------------------------------------- (U) the two-carry family
def family(q):
    """best member of the family g = (a, -1), Delta = ((q/h) b, (a/h) b), h = gcd(a, q); returns (N, x, y, a).
    (Delta_1 >= 1 + |e_2 - e_1| >= q + a - 1 + 1 and Delta_0 >= 1 + |qa - q - a| give the start value of b.)"""
    best = None
    for a in range(1, 3 * isqrt(q) + 4):
        h = math.gcd(a, q)
        blo = max(1, -(-h * (q + a) // a), -(-h * (1 + abs(q * a - q - a)) // q))
        for b in range(blo, blo + 8):
            D0, D1 = (q // h) * b, (a // h) * b
            m = [1 + q * a, 1 + q * a + D0, 1 + q * a + D0 + D1]
            x, y = pair_from_carries(q, [a, -1], m)
            if not (all(v >= 1 for v in x + y) and x[0] < x[1] < x[2] and y[0] < y[1] < y[2]):
                continue
            N = max(x[-1], y[-1])
            if best is None or N < best[0]:
                best = (N, x, y, a)
            break
    return best


def _valid(q, g, m):
    x, y = pair_from_carries(q, g, m)
    if all(v >= 1 for v in x + y) and all(x[i] < x[i + 1] and y[i] < y[i + 1] for i in range(len(x) - 1)) \
            and x[0] != y[0] and x[-1] != y[-1]:
        return x, y
    return None


def family3(q, window=3, tries=6):
    """constructive upper bound from g = (c, a, -1) (c = 0: the two-carry family): Delta_0 ~ q(a-c) with
    q | c Delta_0, Delta_2 >= q + a - 1 in the progression making a | q Delta_2 - c Delta_0/q, Delta_1 = that / a.
    Every returned pair is rebuilt and checked exactly by the caller.  Returns (N, x, y, (c, a))."""
    best = None
    r = isqrt(q)
    for a in range(max(1, r - window), r + window + 2):
        for c in range(0, a):
            if c == 0:
                D0s = [None]
            else:
                st = q // math.gcd(c, q)
                base = max(1, q * (a - c) - c)            # ramp bound 1 + q(a-c) - c - ... (approx.)
                D0 = -(-base // st) * st
                D0s = [D0 + i * st for i in range(3)]
            for D0 in D0s:
                rho = 0 if c == 0 else c * D0 // q
                m1 = 1 + q * a if c == 0 else 1 + q * c + D0
                # need a | q*D2 - rho ; D2 = D2* mod a/h
                h = math.gcd(q, a); md = a // h
                if rho % h: continue
                D2r = ((rho // h) * pow(q // h, -1, md)) % md if md > 1 else 0
                lo = q + a - 1
                D2 = lo + ((D2r - lo) % md)
                for _ in range(tries):
                    D1 = (q * D2 - rho) // a
                    if D1 >= 1:
                        if c == 0:
                            # t = 2: a Delta_0 = q Delta_1, so Delta_0 = D1, Delta_1 = D2
                            g = [a, -1]; m = [1 + q * a, 1 + q * a + D1, 1 + q * a + D1 + D2]
                        else:
                            g = [c, a, -1]; m = [1 + q * c, m1, m1 + D1, m1 + D1 + D2]
                        pr = _valid(q, g, m)
                        if pr:
                            N = max(pr[0][-1], pr[1][-1])
                            if best is None or N < best[0]:
                                best = (N, pr[0], pr[1], (c, a))
                            break
                    D2 += md
    return best


def family_simple(q):
    """the parity-explicit member used in the proof: a odd nearest sqrt q, b >= max(a-1, ceil((q+a)/a)),
    b even if q odd, b odd if q even; N = 2 + q(a+b) + ab"""
    a = isqrt(q)
    if a % 2 == 0:
        a += 1                                   # odd, |a - sqrt q| < 1
    b = max(a - 1, -(-(q + a) // a), 1)
    want = 0 if q % 2 else 1
    if b % 2 != want:
        b += 1
    N = 2 + q * (a + b) + a * b
    m = [1 + q * a, 1 + q * a + q * b, 1 + q * a + q * b + a * b]
    x, y = pair_from_carries(q, [a, -1], m)
    return N, x, y, a, b


def lower_L(q):
    return 2 * (q - 1) * sqrt(q + 1) + 2 * q - 1 / q


def lower_P2(q):
    return q * (sqrt(8 * q - 7) - 1) / 2


def caseA_excluded(q):
    """the case 'g_{t-1}, g_{t-2} of equal sign or g_{t-2} = 0' is impossible below span L(q) iff
    q^2 (q - gam) >= gam L with gam = (L-1)/(2(q-1)) (and gam < q)"""
    L = lower_L(q); gam = (L - 1) / (2 * (q - 1))
    return gam < q and q * q * (q - gam) >= gam * L


def cmd_family(QMAX):
    worst = -1e9
    for q in range(2, QMAX + 1):
        N, x, y, a, b = family_simple(q)
        assert check_pair(x, y, q) == N, q
        Nb, xb, yb, ab = family(q)
        assert check_pair(xb, yb, q) == Nb
        assert Nb <= N
        assert N < 2 * q ** 1.5 + 4 * q + 4 * sqrt(q) + 7, q          # explicit bound of drafts_mq2.md s2
        ex = (N - 2 * q ** 1.5) / q
        worst = max(worst, ex)
        if q == a * a and a % 2 == 1:
            assert N == 2 * a ** 3 + 2 * a * a + a + 2, (q, N)
        if q <= 12 or q in (25, 49, 100, 1000) or q == QMAX:
            print(f"q={q:5d} simple N={N:8d} (a={a}, b={b})  best-of-family N={Nb:8d}  (N-2q^1.5)/q={ex:.3f}  T3={Tj(x,y,q,3)}")
    print(f"family: exact T0=T1=T2=0 for q=2..{QMAX}; max (N_simple - 2 q^1.5)/q = {worst:.3f}")


def cmd_symbolic():
    """(U) as a polynomial identity: x = (1, 1+q(a+b-1)-a, qa+qb+ab), y = (1+2qa, 1+q(a+b+1)+a, 2+q(a+b)+ab).
    Under the parity conditions (q odd: a odd, b even; q even: a, b odd) the signs (-1)^{x_i} = (-1)^{y_i} are
    (-1, +1, -1); with these signs T_0, T_1, T_2 vanish identically in (q, a, b)."""
    import sympy as sp
    q, a, b = sp.symbols('q a b')
    x = [1, 1 + q * (a + b - 1) - a, q * a + q * b + a * b]
    y = [1 + 2 * q * a, 1 + q * (a + b + 1) + a, 2 + q * (a + b) + a * b]
    sg = [-1, 1, -1]
    bn = lambda z, j: sp.expand(sp.ff(z, j) / sp.factorial(j))
    for j in range(4):
        T = sp.factor(sp.expand(sum(q ** i * sg[i] * (bn(x[i], j) - bn(y[i], j)) for i in range(3))))
        print(f"T_{j} =", T)
    # parity of x_i, y_i in the two classes (symbolic substitution)
    Q, A, B = sp.symbols('Q A B', integer=True)
    for name, sub in [("q odd", {q: 2 * Q + 1, a: 2 * A + 1, b: 2 * B}), ("q even", {q: 2 * Q, a: 2 * A + 1, b: 2 * B + 1})]:
        # parity of a polynomial with integer coefficients in integers: check on all residues mod 2
        ok = True
        for z, s_ in zip(x + y, sg + sg):
            zz = sp.expand(z.subs(sub)) if hasattr(z, 'subs') else sp.Integer(z)
            for r in [(i, j, k) for i in range(2) for j in range(2) for k in range(2)]:
                v = int(zz.subs({Q: r[0], A: r[1], B: r[2]})) if zz.free_symbols else int(zz)
                if (-1) ** (v % 2) != s_: ok = False
        print(f"{name}: signs (-1)^x_i = (-1)^y_i = (-1,+1,-1) for all residues: {ok}")
    print("letters: x_1-x_0 = a(q-1)+q(b-1) >= 1; y_1-y_0 = q(b-a+1)+a >= 1 iff b >= a-1; x_2-x_1 = ab+q+a-1; "
          "y_2-y_1 = ab-q-a+1 >= 1 iff ab >= q+a")


# ---------------------------------------------------------------- (D) exact data via the C helper
def build():
    os.makedirs(os.path.dirname(BIN), exist_ok=True)
    subprocess.check_call(['gcc', '-O2', '-Wall', '-o', BIN, SRC])
    print('built', BIN)


def run_dijkstra(q, U, tmax=0):
    args = [BIN, str(q), str(U)] + ([str(tmax)] if tmax else [])
    out = subprocess.run(args, capture_output=True, text=True, check=True).stdout.strip()
    if 'none' in out:
        return None, out
    f = dict(kv.split('=', 1) for kv in out.split())
    g = [int(v) for v in f['g'].split(',')]
    m = [int(v) for v in f['m'].split(',')]
    return (int(f['M']), g, m), out


def parse_qlist(s):
    qs = []
    for part in s.split(','):
        if '-' in part:
            lo, hi = part.split('-'); qs += list(range(int(lo), int(hi) + 1))
        else:
            qs.append(int(part))
    return qs


def cmd_data(qs, tmax=0, outfile=None):
    rows = []
    for q in qs:
        U = family(q)[0] if q <= 3000 else family_simple(q)[0]
        res, raw = run_dijkstra(q, U, tmax)
        assert res is not None, raw
        N, g, m = res
        x, y = pair_from_carries(q, g, m)
        assert check_pair(x, y, q) == N
        g2, m2, d, e, D = carries_of_pair(x, y, q); assert g2 == g and m2 == m
        L = lower_L(q)
        assert N > L or q <= 4, (q, N, L)
        t = len(g)
        contrib = [q ** r * g[r] * D[r] for r in range(t)]
        row = dict(q=q, N=N, t=t, g=g, D=D, U=U, L=L, T3=Tj(x, y, q, 3))
        rows.append(row)
        print(f"q={q:5d} M={N:8d} t={t} g={g} Delta={D} L(q)={L:.1f} M/q^1.5={N/q**1.5:.4f} "
              f"(M-2q^1.5-2q)/sqrt q={(N-2*q**1.5-2*q)/sqrt(q):+.3f} fam={U} contrib/q^(t-1)="
              f"{[round(c/q**(t-1),2) for c in contrib]}", flush=True)
    if outfile:
        with open(outfile, 'a') as fh:
            for r in rows:
                fh.write(f"{r['q']} {r['N']} {r['t']} {','.join(map(str,r['g']))} {','.join(map(str,r['D']))} {r['U']}\n")
    return rows


# ---------------------------------------------------------------- independent brute force over letters
def brute_min(q, NMAX, collect=False):
    """DFS over letter pairs, exact T_j, prefix divisibility q^L | T_j(prefix) (the suffix is divisible by q^L),
    normalization min(x_0, y_0) = 1. Returns min span (and all pairs with span <= NMAX if collect)."""
    best = [NMAX + 1]; found = []
    sg = lambda s: -1 if s & 1 else 1

    def rec(x, y, T):
        L = len(x)
        for X in range(x[-1] + 1 if x else 1, NMAX + 1):
            for Y in range(y[-1] + 1 if y else 1, NMAX + 1):
                if L == 0 and (X == Y or min(X, Y) != 1):
                    continue
                if (X - Y) % 2:
                    continue
                w = q ** L
                T2 = [T[j] + w * (sg(X) * comb(X, j) - sg(Y) * comb(Y, j)) for j in range(3)]
                if any(v % (w * q) for v in T2):
                    continue
                nx, ny = x + [X], y + [Y]
                if all(v == 0 for v in T2):
                    if X != Y:
                        sp = max(X, Y)
                        if collect:
                            found.append((nx, ny))
                        best[0] = min(best[0], sp)
                    continue          # a balanced prefix with X == Y contains a shorter pair; stop here
                rec(nx, ny, T2)
    rec([], [], [0, 0, 0])
    return best[0], found


def cmd_brute(QMAX):
    for q in range(2, QMAX + 1):
        U = family(q)[0]
        b, _ = brute_min(q, U)
        res, _ = run_dijkstra(q, U)
        print(f"q={q}: brute-force min span {b}, Dijkstra {res[0]}  {'OK' if b == res[0] else 'MISMATCH'}", flush=True)
        assert b == res[0]


# ---------------------------------------------------------------- audit of the lower-bound proof, pair by pair
def audit_pair(x, y, q):
    """assert every inequality in drafts_mq2.md s3 for one pair; returns the case"""
    N = check_pair(x, y, q)
    g, m, d, e, D = carries_of_pair(x, y, q)
    t = len(g)
    assert t >= 2
    for r in range(t):                                      # monotonicity <=> Delta_r >= 1 + |e_{r+1} - e_r|
        assert D[r] >= 1 + abs(e[r + 1] - e[r])
    assert sum(q ** r * g[r] * D[r] for r in range(t)) == 0  # (R)
    Gm = max(abs(v) for v in g)
    assert 2 * (q - 1) * Gm < N - 1                         # |g| < (N-1)/(2(q-1))
    A, B = abs(g[t - 1]), abs(g[t - 2])
    P, Dl = m[t - 2], D[t - 2]
    R = sum(q ** r * g[r] * D[r] for r in range(t - 2))      # divided by q^{t-2} below
    assert R % q ** (t - 2) == 0 if t >= 2 else True
    assert q * abs(R) <= Gm * (P - m[0]) * q ** (t - 2)      # |R/q^{t-2}| <= (Gm/q)(P - m_0)
    assert P >= 1 + abs(e[t - 2]) and abs(e[t - 2]) >= q * B - (abs(g[t - 3]) if t >= 3 else 0)
    assert N == P + Dl + D[t - 1] + A
    same = (B == 0) or (g[t - 1] * g[t - 2] > 0)
    if same:
        assert D[t - 1] >= 1 + (q - 1) * A - B
        assert q * q * (q - B) <= Gm * N                    # case (a)
        return 'a'
    assert D[t - 1] >= 1 + (q - 1) * A + B
    assert B * Dl * q >= q * q * A * D[t - 1] - Gm * (P - m[0])
    rhs = (q + 1) * B + q * q / B + 2 * q - 2 * Gm + 2
    assert N >= rhs - 1e-9, (x, y, q, N, rhs)
    return 'b'


def random_pair(q, rng):
    """random valid order-2 pair built from the reformulation (t = 2..5): random carries g, then Delta_r chosen
    with w_{r+1} = (w_r + g_r Delta_r)/q integral, the last Delta fixed by w_t = 0; checked by the caller."""
    for _ in range(2000):
        t = rng.randint(2, 5); Gm = rng.randint(1, max(1, 2 * isqrt(q)))
        g = [rng.randint(-Gm, Gm) for _ in range(t)]
        if g[0] <= 0: g[0] = rng.randint(1, Gm)
        if g[-1] == 0: g[-1] = rng.choice([-1, 1]) * rng.randint(1, Gm)
        m = [1 + q * g[0]]; w = 0; ok = True
        for r in range(t - 1):
            h = math.gcd(abs(g[r]), q) if g[r] else q
            if w % h: ok = False; break
            st = q // h
            res = 0 if g[r] == 0 else ((-w // h) * pow((g[r] // h) % st, -1, st)) % st if st > 1 else 0
            cands = [res + st * i for i in range(0, 400) if res + st * i >= 1]
            if r < t - 2:
                Dr = rng.choice(cands[:60])
            else:
                # last free step: need w_{t-1} = (w + g Dr)/q with g_{t-1} | w_{t-1}, -w_{t-1}/g_{t-1} >= 1
                good = [D for D in cands if ((w + g[r] * D) // q) % g[t - 1] == 0 and -((w + g[r] * D) // q) // g[t - 1] >= 1]
                if not good: ok = False; break
                Dr = rng.choice(good[:40])
            w = (w + g[r] * Dr) // q; m.append(m[-1] + Dr)
        if not ok: continue
        Dl = -w // g[t - 1]
        if Dl < 1 or w + g[t - 1] * Dl != 0: continue
        m.append(m[-1] + Dl)
        pr = _valid(q, g, m)
        if pr: return pr
    return None


def cmd_audit():
    # 1. all pairs of span <= S for small q (brute force), every inequality
    for q, S in [(2, 26), (3, 34), (4, 40), (5, 50), (6, 56), (7, 70)]:
        _, pairs = brute_min(q, S, collect=True)
        cases = [audit_pair(x, y, q) for x, y in pairs]
        print(f"audit q={q}: {len(pairs)} pairs of span <= {S}, all inequalities hold; cases a/b = "
              f"{cases.count('a')}/{cases.count('b')}; min span {min(max(a[-1],b[-1]) for a,b in pairs)}", flush=True)
    # 2. random valid pairs for larger q
    rng = random.Random(506)
    for q in [7, 10, 13, 31, 64, 100, 257, 512]:
        cnt = {'a': 0, 'b': 0}; n = 0
        tries = 0
        while n < 300 and tries < 3000:
            tries += 1
            pr = random_pair(q, rng)
            if pr is None: continue
            x, y = pr; cnt[audit_pair(x, y, q)] += 1; n += 1
            assert max(x[-1], y[-1]) > lower_L(q) or q <= 4
        print(f"audit q={q}: {n} random valid pairs (t=2..5), all inequalities hold, cases a/b = {cnt['a']}/{cnt['b']}", flush=True)
    # 2b. the minimal witnesses themselves (the tight cases), from the data file
    fn = os.path.join(HERE, 'data', 'e506_mq2.txt')
    if os.path.exists(fn):
        seen = set(); cnt = {'a': 0, 'b': 0}; worst = None
        for line in open(fn):
            p = line.split(); q = int(p[0])
            if q in seen: continue
            seen.add(q)
            g = [int(v) for v in p[3].split(',')]; D = [int(v) for v in p[4].split(',')]
            m = [1 + q * g[0]]
            for dd in D: m.append(m[-1] + dd)
            x, y = pair_from_carries(q, g, m)
            cnt[audit_pair(x, y, q)] += 1
            gap = (int(p[1]) - lower_L(q)) / sqrt(q)
            worst = gap if worst is None else min(worst, gap)
        print(f"audit: {len(seen)} minimal witnesses from {fn}: all inequalities hold, cases a/b = {cnt['a']}/{cnt['b']}; "
              f"min (M - L(q))/sqrt q = {worst:.3f}", flush=True)
    # 3. where is case (a) excluded by the inequality q^2(q-gam) >= gam L ?
    bad = [q for q in range(2, 5000) if not caseA_excluded(q)]
    print("case (a) NOT excluded by the inequality for q in", bad, "(these q are covered by exact values)")
    # 4. wrong variants must fail
    data = {}
    for line in open(fn):                       # exact values (each re-verified by 'data' when written)
        p = line.split(); data[int(p[0])] = int(p[1])
    for q in range(2, 21):                      # and re-run a few here
        assert data[q] == run_dijkstra(q, family(q)[0])[0][0]
    for name, f in [("N >= 2q^1.5 + 2q + sqrt q", lambda q: 2 * q ** 1.5 + 2 * q + sqrt(q)),
                    ("N >= 2q^1.5 + 2q + 2 sqrt q", lambda q: 2 * q ** 1.5 + 2 * q + 2 * sqrt(q)),
                    ("N >= 2.1 q^1.5", lambda q: 2.1 * q ** 1.5),
                    ("N > L(q) + 2 sqrt q (L sharp to within 2 sqrt q)", lambda q: lower_L(q) + 2 * sqrt(q)),
                    ("N >= 2q^1.5 + 2.5q", lambda q: 2 * q ** 1.5 + 2.5 * q)]:
        fails = [q for q in sorted(data) if data[q] < f(q)]
        print(f"wrong variant '{name}': fails at {len(fails)} of {len(data)} q (q<={max(data)}), e.g. {fails[:8]}")
    tight = max(data[q] - lower_L(q) for q in data); lo = min(data[q] - lower_L(q) for q in data)
    print(f"M_q(2) - L(q) over the {len(data)} exact q: min {lo:.2f}, max {tight:.2f}")


def cmd_large(qs):
    """sandwich L(q) < M_q(2) <= family3(q) at large q (constructed pairs checked exactly)"""
    for q in qs:
        N, x, y, ca = family3(q)
        assert check_pair(x, y, q) == N
        N1 = family_simple(q)[0]
        L = lower_L(q); s = sqrt(q)
        print(f"q={q:>11d} L(q)={L:.1f} family3={N} (c,a)={ca} simple={N1}  (L-2q^1.5-2q)/sqrt q={(L-2*q**1.5-2*q)/s:+.3f}"
              f"  (fam3-2q^1.5-2q)/sqrt q={(N-2*q**1.5-2*q)/s:+.3f}  fam3/L-1={N/L-1:.2e}  caseA_excluded={caseA_excluded(q)}", flush=True)


def cmd_structure(fname):
    """shape of the minimal pairs: top carry A = |g_{t-1}|, big carry B = |g_{t-2}| vs sqrt q, the two top levels"""
    rows = {}
    for line in open(fname):
        p = line.split(); rows[int(p[0])] = ([int(v) for v in p[3].split(',')], [int(v) for v in p[4].split(',')], int(p[1]))
    A1 = sum(1 for q in rows if abs(rows[q][0][-1]) == 1)
    opp = sum(1 for q in rows if rows[q][0][-1] * rows[q][0][-2] < 0)
    print(f"{len(rows)} q: |g_(t-1)| = 1 in {A1}; sign(g_(t-1)) = -sign(g_(t-2)) in {opp}")
    print("   q    t  B/sqrt(q)  (B*D_(t-2))/q^2  D_(t-1)-(q+B)  m_(t-2)/(qB)  lower-level share of the balance")
    for q in sorted(rows):
        g, D, N = rows[q]; t = len(g); B = abs(g[-2])
        m_t2 = 1 + q * g[0] + sum(D[:t - 2])
        low = sum(q ** r * g[r] * D[r] for r in range(t - 2)) / q ** (t - 2)
        if q in (10, 20, 50, 100, 150, 200, 250, 300, 400, 500, 600, 700, 800, 1000, 1200, 1500, 2000) or q == max(rows):
            print(f"{q:5d} {t:3d} {B/sqrt(q):9.3f} {B*D[-2]/q**2:13.4f} {D[-1]-(q+B):12d} {m_t2/(q*B):12.4f}   rho/q^2 = {low/q**2:+.2e}")
    import statistics as st
    xs = [abs(rows[q][0][-2]) / sqrt(q) for q in rows if q >= 50]
    print(f"B/sqrt q for q >= 50: min {min(xs):.3f} max {max(xs):.3f} median {st.median(xs):.3f}")


# ---------------------------------------------------------------- fits
def cmd_fit(fname):
    import numpy as np
    rows = []
    for line in open(fname):
        p = line.split(); rows.append((int(p[0]), int(p[1]), int(p[2])))
    rows = sorted(set(rows))
    q = np.array([r[0] for r in rows], float); N = np.array([r[1] for r in rows], float)
    for lo in [20, 100, 300, 1000]:
        sel = q >= lo
        if sel.sum() < 5: continue
        X = np.vstack([np.log(q[sel]), np.ones(sel.sum())]).T
        c, res, *_ = np.linalg.lstsq(X, np.log(N[sel]), rcond=None)
        r = np.log(N[sel]) - X @ c; s2 = (r @ r) / (sel.sum() - 2)
        cov = s2 * np.linalg.inv(X.T @ X)
        print(f"pure power fit q>={lo} ({int(sel.sum())} pts, q<={int(q[sel].max())}): exponent {c[0]:.4f} +- {sqrt(cov[0,0]):.4f} (1 sigma, residual-based)")
    for lo in [20, 100, 300]:
        sel = q >= lo
        if sel.sum() < 6: continue
        X = np.vstack([q[sel] ** 1.5, q[sel], q[sel] ** 0.5, np.ones(sel.sum())]).T
        c, *_ = np.linalg.lstsq(X, N[sel], rcond=None)
        r = N[sel] - X @ c
        print(f"fit N = A q^1.5 + B q + C sqrt q + D, q>={lo}: A={c[0]:.4f} B={c[1]:.3f} C={c[2]:.3f} D={c[3]:.2f}  max|res|={abs(r).max():.2f}")
        X = np.vstack([q[sel], q[sel] ** 0.5, np.ones(sel.sum())]).T
        c, *_ = np.linalg.lstsq(X, N[sel] - 2 * q[sel] ** 1.5, rcond=None)
        r = N[sel] - 2 * q[sel] ** 1.5 - X @ c
        print(f"   with A fixed = 2:  B={c[0]:.3f} C={c[1]:.3f} D={c[2]:.2f}  max|res|={abs(r).max():.2f}")
    ex = (N - 2 * q ** 1.5 - 2 * q) / np.sqrt(q)
    print(f"(M - 2q^1.5 - 2q)/sqrt q over all {len(q)} q: min {ex.min():.3f} max {ex.max():.3f} mean {ex.mean():.3f}")
    for lo, hi in [(2, 50), (50, 200), (200, 1000), (1000, 10 ** 6)]:
        sel = (q >= lo) & (q < hi)
        if sel.sum():
            print(f"   q in [{lo},{hi}): {int(sel.sum())} pts, range [{ex[sel].min():.3f}, {ex[sel].max():.3f}]")
    for t in sorted(set(r[2] for r in rows)):
        print(f"   t={t}: {sum(1 for r in rows if r[2]==t)} of {len(rows)} q")


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'build': build()
    elif cmd == 'family': cmd_family(int(sys.argv[2]))
    elif cmd == 'symbolic': cmd_symbolic()
    elif cmd == 'data':
        cmd_data(parse_qlist(sys.argv[2]), int(sys.argv[3]) if len(sys.argv) > 3 else 0,
                 sys.argv[4] if len(sys.argv) > 4 else None)
    elif cmd == 'brute': cmd_brute(int(sys.argv[2]))
    elif cmd == 'audit': cmd_audit()
    elif cmd == 'fit': cmd_fit(sys.argv[2])
    elif cmd == 'large': cmd_large(parse_qlist(sys.argv[2]))
    elif cmd == 'structure': cmd_structure(sys.argv[2])
