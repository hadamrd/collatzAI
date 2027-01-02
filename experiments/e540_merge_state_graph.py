"""e540: the state graph of merged path pairs at E1 (and b = -2, g = -1): it is INFINITE.

Setting (paper/drafts_merge_graph.md; drafts_mirror_renewal.md for B0; e1_theory §2, §9.2).  g = root = 2 mod 3 of
x^2 + b x + 3 (b = 1: E1; b = -2), Z[g] = O_K; xi = 3/g, eta = 1/g, m(p) = xi^{#R} eta^{#U} (vertex monomial).
A pair of equal-length paths (p, p') over {R, U} is read step by step.  After j steps the state is
    d = #R(p) - #R(p'),   G = D / m(p_j),   D = sum over the first j+1 vertices of (m(p_i) - m(p'_i)).
Since m(p')/m(p) = (xi/eta)^{-d} = 3^{-d}, one step (e, e') in {RR, UU, RU, UR} (e = 1 iff p steps R) is
    d' = d + e - e',   G' = lam_e G + 1 - 3^{-d'},   lam_1 = g/3 (R),  lam_0 = g (U).
Merged path pairs (W(u) = W(v), equal L, T) = walks (0,0) -> (0,0); prefix merges = intermediate visits of (0,0);
B0 = first-return walks of length >= 2 (i.e. not the loops RR, UU).  G lies in Z[1/3][g] = O_K[1/3].
Claims (PROVED (paper) in the note; this script VERIFIES them and the computer-assisted parts):
  N1 (necessary conditions).  On every walk from (0,0) to (0,0) the state satisfies H := 3^{d+} G in 2 Z[g]
     (p-adic bound from co-reachability, pbar-adic bound from reachability, parity), and
     d > 0: H/2 != -1 mod p and mod pbar;  d < 0: H/2 != +1 mod p and mod pbar  (residue lemma).
  M (mirror).  (d, G) is co-reachable iff Phi(d, G) = (d, 1 - 3^{-d} - sigma(G)) is reachable (sigma = Galois).
  T0 (theorem, computer-assisted).  Every (0, G) with G in 2Z[g] is reachable and co-reachable: I_0 = 2 Z[g].
     Proof: descent on N(G) with a finite segment list (covering of the classes mod 2*3^4) plus two explicit infinite
     segment families UR.UU^k.RU and RU.UU^k.UR around the two pbar-adic limit points; base |G| <= T by BFS.
     So the set of states both reachable and co-reachable is infinite, unbounded at the complex place, and B0 is NOT
     given by a finite transfer matrix.
  CONJ A.  I = {(d, G): conditions N1} for all d (VERIFIED on boxes for |d| <= 2; every d <= 6 non-empty).
Checks.
  struct: box BFS (|d| <= D, |G|_inf <= R): no reached state violates N1; fraction of admissible points found per
    residue class; growth of |I(D,R)| ~ R^2; mirror identity on random witnesses (exact).
  descent: the proof of T0 (finite covering, family algebra on samples, base BFS).
  tables: exact first-return DP (no box; lattice/residue pruning only) reproduces the e538 tables B0 and c_{L,E}
    coefficient by coefficient; WRONG VARIANT: the same DP inside a finite box must fail.
  transfer: B0^{box} = first returns inside a finite box (a finite transfer matrix): a coefficientwise lower bound,
    so its threshold theta(D,R) is a lower bound for theta_B; increasing in the box.
  cycles: min / max cycle mean (fraction of R steps of p) on box graphs.
  control -1: g = -1 (K known in closed form, critical).  b = -2: same pipeline as E1.
Results (2027-01-02, system python, run_capped --mem=3.5 --rss=4 --cores=1):
  struct 1 4 256: N1 violations 0/0; admissible points with |G|^2 <= 32 found in I: d = -1, 0, 1, 2: 5/5, 13/13, 59/59,
    546/546 (d = -2: 2/5, box-limited); |I(box)| ~ area (763, 2906, 11294, 46447 for R^2 = 4..256); mirror 3000/3000,
    wrong variant (no sigma) 2/500.  b = -2 the same (0: 17/17, 1: 71/71, 2: 642/642).
  descent: I_d = A_d PROVED (computer-assisted) for d = 0 (E1: length 10, T = 3; b = -2: T = 1.5) and d = +-1
    (length 12, T = 4 resp. 4.5, 4); exact checks of all H with T < |H| <= 4T: 0 failures.  d = +-2 at length 12: fails.
  tables: E1 (16,14): 255/255 grades of B0 and c_{L,E} equal to e538 (105 s); b = -2 (15,13): 224/224 (131 s).
    WRONG VARIANT (|d| <= 2, |G|^2 <= 12): 87 (E1) / 76 (b = -2) grades differ.
  transfer (E1): theta(box) = 0.559754 (D = 2, R -> inf), 0.563057 (D = 3, sym R^2 = 16384), 0.563631 (D = 4,
    sym R^2 = 4096, 1.52e6 states) > e537 window 0.56294 and > e538 estimate 0.56343; still rising (INFERENCE
    theta_B ~ 0.5638-0.5642).  CERT=1 (directed-rounding floats, 16 cells, min margin 9.7e-6):
    X + Y + B0^box > 1 on [1/2, 0.56361]  =>  Q_n(E1) -> inf on (1/2, 0.56361] (was 0.56294).
    b = -2: 0.516234 (D = 4, sym R^2 = 1024); CERT on [1/2, 0.51621] (13 cells, margin 2.7e-5; was 0.51458), above
    e538's direct estimates 0.5145-0.5153.  Check: transfer value = box-restricted DP to length 120 (0.10711185).
  cycles (E1, sym boxes D = 3, 4): interior R-fraction exactly within [1/4, 3/4] (exact BF test), attained ~0.25/0.75:
    support slopes b/a in [1/3, 3].
  control m1 (g = -1): DP = brute force (71 grades); I_0 = {0}, |I_d| = 2^|d| (Cantor set, box-independent);
    slice roots 0.3421 (D = 4) ... 0.33431 (D = 14) -> 1/3 like 1/D^2 (critical).
Usage: python e540_merge_state_graph.py struct B D R2 | descent B d1,d2 LS | tables B AMAX BMAX |
       transfer B D R2 th1,th2 (env SYMBOX=1: swap-symmetric box; CERT=1: interval certificate) |
       cycles B D R2 | control TMAX | slice B|m1 D:R2,D:R2
"""
import sys, os, json, time, itertools, random
from fractions import Fraction as Fr
from collections import deque, Counter

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
STEPS = ((1, 1), (0, 0), (1, 0), (0, 1))          # (e, e'): RR, UU, RU, UR
pos = lambda d: d if d > 0 else 0
neg = lambda d: -d if d < 0 else 0


# ------------------------------------------------------------------ arithmetic: H = p + q g in Z[g], g^2 = -b g - 3
class Pt:
    """b in {1, -2}: quadratic; b = None: g = -1 (H = (p, 0))."""
    def __init__(self, b):
        self.b = b
        self.lin = b is None

    def mulg(self, p, q):
        if self.lin: return (-p, 0)
        return (-3 * q, p - self.b * q)

    def divg_times3(self, x, y):      # 3 (x + y g)/g
        if self.lin: return (-3 * x, 0)
        return (3 * y - self.b * x, -x)

    def norm(self, p, q):             # |H|_inf^2
        if self.lin: return p * p
        return p * p - self.b * p * q + 3 * q * q

    def sigma(self, p, q):            # Galois: g -> -b - g
        return (p - self.b * q, -q)

    def step(self, s, e, ep, D=None, R2=None):
        """exact forward step on (d, p, q) (H = 3^{d+} G); None if |d'| > D, H' not in Z[g] (then the state is not
        co-reachable: p-adic bound N1), or |G'|^2 > R2."""
        d, p, q = s
        d2 = d + e - ep
        if D is not None and abs(d2) > D: return None
        x, y = self.mulg(p, q)
        sh = pos(d2) - pos(d) - e
        if sh < 0:
            m = 3 ** (-sh)
            if x % m or y % m: return None
            x //= m; y //= m
        elif sh > 0:
            x *= 3 ** sh; y *= 3 ** sh
        x += 3 ** pos(d2) - 3 ** neg(d2)
        if R2 is not None and self.norm(x, y) > R2 * 9 ** (abs(d2) if SYM else pos(d2)): return None
        return (d2, x, y)

    def back(self, t, e, ep, D=None, R2=None):
        """predecessor s with step(s, e, ep) = t; None if s is not in the lattice (then s is not reachable) or out of box."""
        d2, x, y = t
        d = d2 - e + ep
        if D is not None and abs(d) > D: return None
        x -= 3 ** pos(d2) - 3 ** neg(d2)
        sh = pos(d2) - pos(d) - e
        nx, ny = self.divg_times3(x, y)             # 3 (H' - c)/g ; H = 3^{-sh} (H' - c)/g = 3^{-sh-1} * that
        ex = 1 + sh
        if ex > 0:
            m = 3 ** ex
            if nx % m or ny % m: return None
            nx //= m; ny //= m
        elif ex < 0:
            nx *= 3 ** (-ex); ny *= 3 ** (-ex)
        if R2 is not None and self.norm(nx, ny) > R2 * 9 ** (abs(d) if SYM else pos(d)): return None
        return (d, nx, ny)

    def residues(self, p, q):         # (H/2 mod pbar, H/2 mod p); pbar: g = 0, p: g = 2 (b = 1 mod 3)
        h0, h1 = p // 2, q // 2
        return (h0 % 3, (h0 + 2 * h1) % 3)

    def admissible(self, s):
        """N1: H in 2Z[g] and the residue conditions (quadratic points)."""
        d, p, q = s
        if p % 2 or q % 2: return False
        if self.lin or d == 0: return True
        rb, rp = self.residues(p, q)
        bad = 2 if d > 0 else 1
        return rb != bad and rp != bad

    def reach_ok(self, s):            # the pbar half of N1 (holds for every reachable lattice state)
        d, p, q = s
        if p % 2 or q % 2: return False
        if d == 0: return True
        return self.residues(p, q)[0] != (2 if d > 0 else 1)

    def coreach_ok(self, s):
        d, p, q = s
        if p % 2 or q % 2: return False
        if d == 0: return True
        return self.residues(p, q)[1] != (2 if d > 0 else 1)

    def phi(self, s):                 # mirror map on states: H -> 3^{d+} - 3^{d-} - sigma(H)
        d, p, q = s
        sp, sq = self.sigma(p, q)
        return (d, 3 ** pos(d) - 3 ** neg(d) - sp, -sq)


Z = (0, 0, 0)
SYM = bool(os.environ.get("SYMBOX"))      # box |G| <= R at d >= 0 and |3^d G| <= R at d < 0 (swap-symmetric)


def bfs(P, D, R2):
    fw = {Z: None}; qu = deque([Z])
    while qu:
        s = qu.popleft()
        for e, ep in STEPS:
            t = P.step(s, e, ep, D, R2)
            if t is not None and t not in fw: fw[t] = (s, e, ep); qu.append(t)
    bw = {Z: None}; qu = deque([Z])
    while qu:
        t = qu.popleft()
        for e, ep in STEPS:
            s = P.back(t, e, ep, D, R2)
            if s is not None and s not in bw: bw[s] = (t, e, ep); qu.append(s)
    return fw, bw


def witness(fw, s):
    path = []
    while fw[s] is not None:
        s0, e, ep = fw[s]; path.append((e, ep)); s = s0
    return path[::-1]


def run(P, s, path):
    for e, ep in path:
        s = P.step(s, e, ep)
        if s is None: return None
    return s


# ------------------------------------------------------------------ struct
def struct(b, D, R2):
    P = Pt(b)
    t0 = time.time()
    fw, bw = bfs(P, D, R2)
    I = set(fw) & set(bw)
    print(f"[struct b={b}] box |d|<={D}, |G|^2<={R2}: reached {len(fw)}, co-reached {len(bw)}, I {len(I)} "
          f"({time.time() - t0:.0f}s); I by d: {sorted(Counter(s[0] for s in I).items())}")
    if P.lin:
        print("   max |G| in I by d:", {d: max(abs(s[1]) / 3 ** pos(d) for s in I if s[0] == d) for d in sorted({s[0] for s in I})})
        return
    # N1 on everything reached
    v1 = sum(1 for s in fw if not P.reach_ok(s)); v2 = sum(1 for s in bw if not P.coreach_ok(s))
    print(f"   N1: reached states violating the pbar condition {v1}; co-reached violating the p condition {v2}")
    # sufficiency (CONJ A): admissible points with small |G| found?
    for d in range(-min(D, 2), min(D, 2) + 1):
        r2 = R2 / 8
        lim = int((r2 * 9 ** pos(d)) ** 0.5 * 2) + 2; lim += lim % 2
        pts = [(d, p, q) for p in range(-lim, lim + 1, 2) for q in range(-lim, lim + 1, 2)
               if P.norm(p, q) <= r2 * 9 ** pos(d)]
        adm = [s for s in pts if P.admissible(s)]
        print(f"   d={d:2d}, |G|^2<={r2:g}: lattice 2*3^-d+ Z[g] {len(pts)}, admissible (N1) {len(adm)}, in I {sum(s in I for s in adm)}, "
              f"non-admissible in I {sum(s in I for s in pts if not P.admissible(s))}")
    # mirror identity: for random reached s with witness A, the mirror tau(A) started at Phi(s) ends at (0,0)
    rng = random.Random(1); ok = bad = 0
    sample = rng.sample(sorted(fw), min(3000, len(fw)))
    for s in sample:
        A = witness(fw, s)
        tauA = [(1 - e, 1 - ep) for e, ep in reversed(A)]
        end = run(P, P.phi(s), tauA)
        if end == Z: ok += 1
        else: bad += 1
    # wrong variant: without sigma (Phi' = 1 - 3^-d - G) it must fail
    wv = 0
    for s in sample[:500]:
        A = witness(fw, s); tauA = [(1 - e, 1 - ep) for e, ep in reversed(A)]
        d, p, q = s
        if run(P, (d, 3 ** pos(d) - 3 ** neg(d) - p, -q), tauA) == Z: wv += 1
    print(f"   mirror M: tau(witness) from Phi(s) ends at (0,0): {ok} ok, {bad} fail; wrong variant (no sigma) {wv}/500 succeed")


# ------------------------------------------------------------------ descent proof of T0 (I_0 = 2 Z[g])
def q_mul(b, x, y):
    p, q = x; r, s = y
    return (p * r - 3 * q * s, p * s + q * r - b * q * s)


def q_inv(b, x):
    p, q = x; n = p * p - b * p * q + 3 * q * q
    return (Fr(p - b * q) / n, Fr(-q) / n)


def seg_action(b, w, d0=0):
    """affine action G -> mu G + nu of the path-pair segment w from d0 (exact, Fractions); returns (d_end, r, u, mu, nu)."""
    mu = (Fr(1), Fr(0)); nu = (Fr(0), Fr(0)); d = d0; r = u = 0
    for e, ep in w:
        d += e - ep
        lam = (Fr(0), Fr(1, 3)) if e else (Fr(0), Fr(1))
        mu = q_mul(b, lam, mu); nu = q_mul(b, lam, nu); nu = (nu[0] + 1 - Fr(3) ** (-d), nu[1])
        r += e; u += 1 - e
    return d, r, u, mu, nu


def fnorm(b, x):
    return float(x[0] * x[0] - b * x[0] * x[1] + 3 * x[1] * x[1])


def roots3(b, K):
    """the two roots of x^2 + b x + 3 in Z_3 mod 3^K: e = 2 mod 3 (place p, our embedding), eb = 0 mod 3 (place pbar)."""
    e, eb = 2, 0
    for k in range(2, K + 1):
        e = next(e + t * 3 ** (k - 1) for t in range(3) if ((e + t * 3 ** (k - 1)) ** 2 + b * (e + t * 3 ** (k - 1)) + 3) % 3 ** k == 0)
        eb = next(eb + t * 3 ** (k - 1) for t in range(3) if ((eb + t * 3 ** (k - 1)) ** 2 + b * (eb + t * 3 ** (k - 1)) + 3) % 3 ** k == 0)
    return e, eb


def segments(b, d0, LS):
    """generator over all path-pair segments from d0 back to d0 of length <= LS with u > r (|mu|_inf > 1):
    yields (w, r, u, nu), the affine action being G -> mu G + nu, mu = (g/3)^r g^u."""
    stack = [((), d0, 0, 0, (Fr(0), Fr(0)))]
    while stack:
        w, d, r, u, nu = stack.pop()
        L = len(w)
        if L and d == d0 and u > r: yield (w, r, u, nu)
        if L == LS: continue
        for e, ep in STEPS:
            d2 = d + e - ep
            if abs(d2 - d0) > LS - L - 1: continue
            lam = (Fr(0), Fr(1, 3)) if e else (Fr(0), Fr(1))
            nu2 = q_mul(b, lam, nu); nu2 = (nu2[0] + 1 - Fr(3) ** (-d2), nu2[1])
            stack.append((w + ((e, ep),), d2, r + e, u + 1 - e, nu2))


def descent(b, d0, LS=10, Tlist=(1.5, 2.0, 2.5, 3.0, 4.0, 6.0, 10.0, 20.0, 40.0)):
    """Computer-assisted proof that every admissible state (N1) at gap d0 is reachable, hence (mirror M, Phi(A_d) = A_d)
    reachable and co-reachable: I_{d0} = A_{d0}.  Descent on N(H): for each target H (H/2 = h in Z[g], admissible),
    a segment w: d0 -> d0 with u > r whose preimage H' = (H - 3^{d+} nu)/mu is again admissible, and |H'| < |H| once
    |H| > thr(w) = 3^{d+}|nu|/(3^{(u-r)/2} - 1).  Whether w applies depends only on (h mod p, h mod pbar^{u+1}):
    h' = (h beta^r - X)/g^u with X = 3^{d+} nu beta^r / 2, which must lie in Z[g].  Covering of the admissible
    (p-class, pbar-adic) set by the balls of all segments with thr <= T, then a base BFS for |H| <= T."""
    t0 = time.time()
    P = Pt(b)
    K = LS + 6
    e, eb = roots3(b, K)
    MOD = 3 ** K
    Bb = (-b - eb) % MOD                     # beta at pbar (unit, = -1 mod 3)
    S = 3 ** pos(d0)
    bad = 0 if d0 == 0 else (2 if d0 > 0 else 1)
    beta = (Fr(-b), Fr(-1))
    balls = {}                               # (depth, z class) -> {allowed p-classes: (thr, w)} (best only)
    nseg = 0
    for (w, r, u, nu) in segments(b, d0, LS):
        nseg += 1
        X = (S * nu[0] / 2, S * nu[1] / 2)
        for _ in range(r): X = q_mul(b, X, beta)
        if X[0].denominator != 1 or X[1].denominator != 1: continue
        X = (int(X[0]), int(X[1]))
        xb = (X[0] + X[1] * eb) % MOD; xp = (X[0] + X[1] * e) % 3
        thr = S * fnorm(b, nu) ** 0.5 / (3 ** ((u - r) / 2) - 1)
        Br = pow(Bb, r, MOD); Bri = pow(Br, -1, MOD)
        c = xb * Bri % 3 ** u                # h = c mod 3^u  <=>  h beta^r = X mod pbar^u
        eu = pow(e, u, 3)                    # g^u at p, mod 3 (unit)
        for t in range(3 if d0 != 0 else 1):
            if d0 == 0:
                key = (u, c); rho_ok = (0, 1, 2)
            else:
                z = c + t * 3 ** u           # class mod 3^{u+1}
                res_b = ((z * Br - xb) % 3 ** (u + 1)) // 3 ** u * pow(Bb, u, 3) % 3
                if res_b == bad: continue
                key = (u + 1, z)
                if r >= 1: rho_ok = tuple(rho for rho in range(3) if (-xp * pow(eu, -1, 3)) % 3 != bad)
                else: rho_ok = tuple(rho for rho in range(3) if ((rho - xp) * pow(eu, -1, 3)) % 3 != bad)
            if rho_ok:
                dct = balls.setdefault(key, {})
                if rho_ok not in dct or thr < dct[rho_ok][0]: dct[rho_ok] = (thr, w)
    dmax = max(k[0] for k in balls)
    print(f"[descent b={b} d={d0}] {nseg} segments (length <= {LS}, u > r), {len(balls)} usable balls, depth <= {dmax} "
          f"({time.time() - t0:.0f}s)")

    def uncovered(j, cls, rho, T):
        if j >= 1 and d0 != 0 and j == 1 and cls % 3 == bad: return []          # target not admissible
        for v in range(1, j + 1):
            for ok, (thr, w) in balls.get((v, cls % 3 ** v), {}).items():
                if thr <= T and rho in ok: return []
        if j >= dmax: return [(j, cls, rho)]
        out = []
        for t in range(3): out += uncovered(j + 1, cls + t * 3 ** j, rho, T)
        return out
    rhos = [rho for rho in range(3) if d0 == 0 or rho != bad]
    Tok = None
    for TG in Tlist:
        T = TG * S                           # thresholds are in H = 3^{d+} G units
        unc = [x for rho in rhos for x in uncovered(0, 0, rho, T)]
        print(f"   T = {T}: uncovered admissible classes {len(unc)}" + (f", e.g. {unc[:3]}" if unc else ""))
        if not unc: Tok = T; break
    if Tok is None:
        print("   covering FAILED"); return
    # chosen segment for a class
    def choose(h):
        z = (h[0] + h[1] * eb) % MOD; rho = (h[0] + h[1] * e) % 3
        best = None
        for (v, cls), lst in balls.items():
            if z % 3 ** v == cls:
                for ok, (thr, w) in lst.items():
                    if thr <= Tok and rho in ok and (best is None or thr < best[0]): best = (thr, w)
        return best[1]
    # base: all admissible H with |H| <= T reachable (BFS witnesses, replayed)
    R2 = max(100.0, 9 * Tok * Tok / 9 ** pos(d0))
    fw, bw = bfs(P, abs(d0) + 4, R2)
    lim = int(Tok * 2) + 4; lim += lim % 2
    base = [(d0, p, q) for p in range(-lim, lim + 1, 2) for q in range(-lim, lim + 1, 2)
            if P.norm(p, q) <= Tok * Tok and P.admissible((d0, p, q))]
    nr = sum(s in fw for s in base)
    okw = all(run(P, Z, witness(fw, s)) == s for s in base if s in fw)
    print(f"   base: {len(base)} admissible H with |H| <= {Tok}; reachable by BFS witness: {nr} (replayed exactly: {okw})")
    # sanity: every admissible H with T < |H| <= 4T: chosen segment gives an admissible preimage of smaller norm,
    # and replaying the segment from the preimage lands on H
    lim2 = int(4 * Tok * 2) + 4; lim2 += lim2 % 2
    ntest = bad_ = 0
    for p in range(-lim2, lim2 + 1, 2):
        for q in range(-lim2, lim2 + 1, 2):
            n = P.norm(p, q)
            if not (Tok * Tok < n <= 16 * Tok * Tok) or not P.admissible((d0, p, q)): continue
            ntest += 1
            w = choose((p // 2, q // 2))
            dd, r, u, mu, nu = seg_action(b, w, d0)
            pre = q_mul(b, (Fr(p) - S * nu[0], Fr(q) - S * nu[1]), q_inv(b, mu))
            if not all(x.denominator == 1 for x in pre): bad_ += 1; continue
            s0 = (d0, int(pre[0]), int(pre[1]))
            if not P.admissible(s0) or P.norm(s0[1], s0[2]) >= n or run(P, s0, list(w)) != (d0, p, q): bad_ += 1
    print(f"   descent check on all {ntest} admissible H with {Tok} < |H| <= {4 * Tok}: {ntest - bad_} ok, {bad_} fail")
    # wrong variant: drop the residue conditions from the target set (d0 != 0): the inadmissible classes are NOT reachable
    if d0 != 0:
        inad = [(d0, p, q) for p in range(-lim, lim + 1, 2) for q in range(-lim, lim + 1, 2)
                if P.norm(p, q) <= Tok * Tok and not P.admissible((d0, p, q))]
        print(f"   wrong variant: {len(inad)} non-admissible H with |H| <= {Tok}: in I(box) {sum(s in fw and s in bw for s in inad)} (must be 0)")
    print(f"   => I_{d0} = A_{d0} (every N1-admissible state at d = {d0} is reachable and co-reachable)  [{time.time() - t0:.0f}s]")


# ------------------------------------------------------------------ exact first-return DP (tables)
def first_returns(P, AM, BM, D=None, R2=None):
    """B0 (first returns of length >= 2) by path content (r, u) = (#R(p), #U(p)), r <= AM, u <= BM.
    No box unless D/R2 given (wrong variant).  Pruning: p-adic lattice (exact, N1) and |d| <= remaining steps."""
    N = AM + BM
    cur = Counter()
    B0 = Counter()
    for e, ep in STEPS:
        t = P.step(Z, e, ep, D, R2)
        if t is None: continue
        if t == Z: continue                          # RR, UU
        if not P.admissible(t): continue
        cur[(e, t)] += 1                             # key: (r so far, state)
    for j in range(2, N + 1):
        nxt = Counter()
        for (r, s), c in cur.items():
            for e, ep in STEPS:
                r2 = r + e; u2 = j - r2
                if r2 > AM or u2 > BM: continue
                t = P.step(s, e, ep, D, R2)
                if t is None: continue
                if t == Z:
                    B0[(r2, u2)] += c; continue
                if (t[0] > 0 and t[0] > BM - u2) or (t[0] < 0 and -t[0] > AM - r2): continue
                if not P.admissible(t): continue
                nxt[(r2, t)] += c
        cur = nxt
    return B0


def tables(b, AM, BM):
    P = Pt(b)
    fn = os.path.join(DATA, f"e538_tab_b{b}_{17 if b == 1 else 16}_{14 if b == 1 else 13}.json")
    d = json.load(open(fn))
    Bt = {tuple(map(int, k.split(','))): v for k, v in d["B0"].items()}
    ct = {tuple(map(int, k.split(','))): v for k, v in d["c"].items()}
    t0 = time.time()
    B0 = first_returns(P, AM, BM)
    print(f"[tables b={b}] exact first-return DP, contents r <= {AM}, u <= {BM}: {time.time() - t0:.0f}s, "
          f"{sum(B0.values())} B0 walks, {len(B0)} nonzero grades")
    box = [(a, c) for a in range(AM + 1) for c in range(BM + 1) if a <= d["LMAX"] - 1 and c <= d["EMAX"]]
    mism = [(k, B0.get(k, 0), Bt.get(k, 0)) for k in box if B0.get(k, 0) != Bt.get(k, 0)]
    print(f"   B0 vs e538 table on {len(box)} grades: {len(mism)} mismatches {mism[:5]}")
    # K = 1/(1 - x - y - B0) vs c_{L,E}: K_{a,b} = c_{a+1,b}
    K = {(0, 0): 1}
    for n in sorted(box, key=lambda k: (sum(k), k)):
        if n == (0, 0): continue
        v = K.get((n[0] - 1, n[1]), 0) + K.get((n[0], n[1] - 1), 0)
        for (a, c), bv in B0.items():
            if a <= n[0] and c <= n[1]: v += bv * K.get((n[0] - a, n[1] - c), 0)
        K[n] = v
    mk = [(n, K[n], ct.get((n[0] + 1, n[1]))) for n in box if K[n] != ct.get((n[0] + 1, n[1]))]
    print(f"   K = 1/(1-x-y-B0) vs c_(L,E) on {len(box)} grades: {len(mk)} mismatches {mk[:5]}")
    # max |d| and max |G| visited by B0 walks of the window (diagnostic)
    # wrong variant: truncated state set (box |d| <= 2, |G|^2 <= 12)
    Bw = first_returns(P, AM, BM, D=2, R2=12.0)
    mw = [k for k in box if Bw.get(k, 0) != Bt.get(k, 0)]
    lost = sum(Bt.get(k, 0) - Bw.get(k, 0) for k in box)
    print(f"   WRONG VARIANT (state set cut to |d| <= 2, |G|^2 <= 12): {len(mw)} grades differ, {lost} B0 walks lost; "
          f"first differing grade {min(mw, key=lambda k: (sum(k), k)) if mw else None}")


# ------------------------------------------------------------------ transfer matrix on a box (lower bound for theta_B)
def transfer(b, D, R2, thetas):
    import numpy as np
    import scipy.sparse as sp
    import scipy.sparse.linalg as spl
    P = Pt(b)
    t0 = time.time()
    fw, bw = bfs(P, D, R2)
    I = set(fw) & set(bw); I.discard(Z)
    idx = {s: i for i, s in enumerate(sorted(I))}
    n = len(idx)
    rows, cols, kinds = [], [], []
    a_in, b_out = [], []
    for s, i in idx.items():
        for e, ep in STEPS:
            t = P.step(s, e, ep, D, R2)
            if t is None: continue
            k = e + ep                                 # 2: RR (X), 0: UU (Y), 1: mixed (sqrt(XY))
            if t == Z: b_out.append((i, k))
            elif t in idx: rows.append(i); cols.append(idx[t]); kinds.append(k)
    for e, ep in STEPS[2:]:
        t = P.step(Z, e, ep, D, R2)
        if t in idx: a_in.append((idx[t], e + ep))
    rows = np.array(rows); cols = np.array(cols); kinds = np.array(kinds)
    print(f"[transfer b={b}] box |d|<={D}, |G|^2<={R2}: interior states {n}, edges {len(rows)} ({time.time() - t0:.0f}s)")

    def mats(X, Y):
        wk = np.array([Y, (X * Y) ** 0.5, X])
        Mx = sp.csr_matrix((wk[kinds], (rows, cols)), shape=(n, n))
        bo = np.zeros(n)
        for i, k in b_out: bo[i] += wk[k]
        ai = np.zeros(n)
        for i, k in a_in: ai[i] += wk[k]
        return Mx, bo, ai

    def B0val(th, iters=20000):
        X, Y = 3 * (1 - th) ** 2, th ** 2
        Mx, bo, ai = mats(X, Y)
        v = np.ones(n)
        for _ in range(400):
            w2 = Mx @ v; lam = w2.max() / v.max(); v = w2 / max(w2.max(), 1e-300)
        if lam >= 1: return float("inf"), lam
        z = bo.copy()
        for it in range(iters):                       # Neumann series z = sum M^k b (monotone)
            z2 = bo + Mx @ z
            if np.abs(z2 - z).max() <= 1e-15 * z2.max(): z = z2; break
            z = z2
        return float(ai @ z), lam

    for th in thetas:
        val, lam = B0val(th)
        X, Y = 3 * (1 - th) ** 2, th ** 2
        print(f"   theta={th}: B0^box = {val:.8f}, X+Y+B0^box = {X + Y + val:.8f}, rho(M_int) ~ {lam:.6f}")
    from scipy.optimize import brentq
    f = lambda th: 3 * (1 - th) ** 2 + th ** 2 + B0val(th)[0] - 1
    try:
        r = brentq(f, 0.5001, 0.5999, xtol=1e-9)
        print(f"   threshold of X + Y + B0^box = 1: theta(D={D}, R^2={R2}) = {r:.7f}  (lower bound for theta_B)", flush=True)
    except ValueError as ex:
        print("   no sign change:", ex); return
    if os.environ.get("CERT"):
        # interval certificate on [1/2, t*]: on a cell [ta, tb] every weight monomial is >= its value at
        # X(tb), Y(ta) (X decreasing, Y increasing, all coefficients >= 0).  Lower bound for a^T sum_k M^k b by the
        # truncated Neumann iteration in floats, each iterate scaled by (1 - 1e-12) (dominates the relative rounding
        # error of a nonnegative sparse mat-vec with <= 5 terms per row), weights rounded down by 1e-15 relative.
        tstar = Fr(int(r * 10 ** 5) - 2, 10 ** 5)
        NIT = int(os.environ.get("NIT", "900"))
        a = Fr(1, 2); ncell = 0; worst = None; ok = True
        while a < tstar:
            step = max(Fr(int((Fr(r) - a) / Fr(5, 2) * 10 ** 7), 10 ** 7), Fr(1, 10 ** 7))
            while True:
                bb_ = min(a + step, tstar)
                Xl = float(3 * (1 - bb_) ** 2) * (1 - 1e-15); Yl = float(a * a) * (1 - 1e-15)
                Mx, bo, ai = mats(Xl, Yl)
                Mx = Mx * (1 - 1e-15); bo *= (1 - 1e-15); ai *= (1 - 1e-15)
                z = np.zeros(n)
                for it in range(NIT):
                    z = (bo + Mx @ z) * (1 - 1e-12)
                lb = float(ai @ z) * (1 - 1e-12)
                mg = Xl + Yl + lb - 1 - 1e-14
                if mg > 0: break
                step /= 2
                if step < Fr(1, 10 ** 8): ok = False; break
            if not ok: break
            worst = mg if worst is None or mg < worst else worst
            a = bb_; ncell += 1
            print(f"      cell {ncell}: [.., {float(bb_):.7f}] margin {mg:.3e}", flush=True)
        print(f"   CERT: X + Y + B0^box > 1 on [1/2, {float(tstar)}]: {'OK' if ok else 'FAILED at ' + str(float(a))}, "
              f"{ncell} cells, min margin {worst:.3e}")


# ------------------------------------------------------------------ cycle means on a box
def cycles(b, D, R2, K=4000):
    """max / min mean of the R-indicator of p over cycles of the box graph, by max-plus value iteration:
    v_{k+1}(s) = max_t (A(s,t) + v_k(t)); (v_K - v_{K/2})/(K/2) -> max cycle mean reachable from s (finite graph)."""
    import numpy as np
    P = Pt(b)
    fw, bw = bfs(P, D, R2)
    I = set(fw) & set(bw)
    for excl in (True, False):
        V = sorted(I - {Z}) if excl else sorted(I)
        idx = {s: i for i, s in enumerate(V)}
        U_, W_, A_ = [], [], []
        for s, i in idx.items():
            for e, ep in STEPS:
                t = P.step(s, e, ep, D, R2)
                if t in idx: U_.append(i); W_.append(idx[t]); A_.append(e)
        U_ = np.array(U_); W_ = np.array(W_); A_ = np.array(A_, float); n = len(V)
        res = []
        for sgn in (1.0, -1.0):
            v = np.zeros(n); half = None
            for k in range(1, K + 1):
                new = np.full(n, -np.inf); np.maximum.at(new, U_, sgn * A_ + v[W_])
                new[np.isinf(new)] = -1e9                    # dead ends (cannot happen inside I: co-reachable)
                v = new
                if k == K // 2: half = v.copy()
            res.append(sgn * ((v - half).max() / (K - K // 2)))
        mx, mn = res[0], res[1]
        if excl:
            # exact test: no cycle with R-fraction > 3/4 (resp. < 1/4) <=> longest-path relaxation with integer
            # weights 4e - 3 (resp. 1 - 4e) converges (Bellman-Ford, at most n rounds)
            for name, wts in (("> 3/4", 4 * A_ - 3), ("< 1/4", 1 - 4 * A_)):
                dist = np.zeros(n); conv = False
                for it in range(n + 1):
                    new = dist.copy(); np.maximum.at(new, U_, wts + dist[W_])
                    if np.array_equal(new, dist): conv = True; break
                    dist = new
                print(f"   exact: cycle with R-fraction {name} in the box: {'none' if conv else 'EXISTS'} ({it} rounds)")
        print(f"[cycles b={b}] box |d|<={D}, |G|^2<={R2}, {'I minus (0,0)' if excl else 'I'} ({n} states, {len(U_)} edges): "
              f"R-fraction of p over cycles in [{mn:.4f}, {mx:.4f}] (K={K}); slope #U/#R in [{(1 - mx) / mx:.4f}, {(1 - mn) / mn:.4f}]")


# ------------------------------------------------------------------ control g = -1
def control(TMAX):
    P = Pt(None)
    # K(-1) via the DP vs brute-force parity-pattern merges
    AM = BM = TMAX // 2
    B0 = first_returns(P, AM, BM)
    K = {(0, 0): 1}
    for n in sorted([(a, c) for a in range(AM + 1) for c in range(BM + 1)], key=lambda k: (sum(k), k)):
        if n == (0, 0): continue
        v = K.get((n[0] - 1, n[1]), 0) + K.get((n[0], n[1] - 1), 0)
        for (a, c), bv in B0.items():
            if a <= n[0] and c <= n[1]: v += bv * K.get((n[0] - a, n[1] - c), 0)
        K[n] = v
    # brute: words with equal L, T and W(-1) equal
    bad = 0; tot = 0
    for T in range(1, min(TMAX, 13) + 1):
        cls = Counter()
        for mask in range(1 << (T - 1)):
            s = [(mask >> i) & 1 for i in range(T - 1)] + [1]
            u = []; run_ = 0
            for bit in s:
                run_ += 1
                if bit: u.append(run_); run_ = 0
            L = len(u); W = 0; S = 0
            for i, a in enumerate(u):
                S += a; W += 3 ** i * (-1) ** (T - S)
            cls[(L, W)] += 1
        cc = Counter()
        for (L, W), v in cls.items(): cc[L] += v * v
        for L, v in cc.items():
            a, c = L - 1, T - L
            if a <= AM and c <= BM:
                tot += 1; bad += (K.get((a, c)) != v)
    print(f"[control g=-1] DP K vs brute-force W(-1) merges (T <= {min(TMAX, 13)}): {tot} grades, {bad} mismatches; "
          f"c_(2,2) = {K[(1, 2)]}, c_(3,1) = {K[(2, 1)]}")
    for D, R in ((2, 20), (2, 80), (2, 320), (3, 80), (3, 320)):
        fw, bw = bfs(P, D, float(R * R))
        I = set(fw) & set(bw)
        byd = Counter(s[0] for s in I)
        print(f"   box |d|<={D}, |G|<={R}: I {len(I)}, by d {sorted(byd.items())}")


def slice_root(b, boxes):
    """root x* of 2x + B0^box(x, x) = 1 on the diagonal slice, for growing boxes (g = -1: must creep to 1/3, critical)."""
    import numpy as np
    import scipy.sparse as sp
    from scipy.optimize import brentq
    P = Pt(b)
    for D, R2 in boxes:
        D = int(D)
        fw, bw = bfs(P, D, R2)
        I = set(fw) & set(bw); I.discard(Z)
        idx = {s_: i for i, s_ in enumerate(sorted(I))}; n = len(idx)
        rows, cols, bo_i, ai_i = [], [], [], []
        for s_, i in idx.items():
            for e, ep in STEPS:
                t = P.step(s_, e, ep, D, R2)
                if t == Z: bo_i.append(i)
                elif t in idx: rows.append(i); cols.append(idx[t])
        for e, ep in STEPS[2:]:
            t = P.step(Z, e, ep, D, R2)
            if t in idx: ai_i.append(idx[t])
        A = sp.csr_matrix((np.ones(len(rows)), (rows, cols)), shape=(n, n))
        bo = np.zeros(n); np.add.at(bo, bo_i, 1.0); ai = np.zeros(n); np.add.at(ai, ai_i, 1.0)
        def B0(x):
            z = x * bo
            for _ in range(200000):
                z2 = x * bo + x * (A @ z)
                if np.abs(z2 - z).max() <= 1e-14 * max(z2.max(), 1e-300): z = z2; break
                if z2.max() > 1e12: return float("inf")
                z = z2
            return x * float(ai @ z)
        f = lambda x: 2 * x + B0(x) - 1
        r = brentq(f, 0.2, 0.4999, xtol=1e-10)
        print(f"[slice b={b}] box |d|<={D}, |G|^2<={R2}: {n} interior states; root of 2x + B0^box(x,x) = 1: x = {r:.7f}", flush=True)


if __name__ == "__main__":
    mode = sys.argv[1]
    bb = lambda s: None if s == "m1" else int(s)
    if mode == "struct": struct(bb(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]))
    elif mode == "descent":
        for d0 in [int(x) for x in sys.argv[3].split(",")]: descent(int(sys.argv[2]), d0, int(sys.argv[4]))
    elif mode == "tables": tables(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]))
    elif mode == "transfer": transfer(int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), [float(t) for t in sys.argv[5].split(",")])
    elif mode == "cycles": cycles(int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]))
    elif mode == "control": control(int(sys.argv[2]))
    elif mode == "slice": slice_root(bb(sys.argv[2]), [tuple(map(float, t.split(":"))) for t in sys.argv[3].split(",")])
