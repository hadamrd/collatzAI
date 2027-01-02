"""e538: asymptotics of the irreducible merged pairs B0 at E1, and a quantitative test of CONJ E1-a.

Setting (paper/drafts_mirror_renewal.md, e537).  Merged path pairs at g are free on the bifix code B = {RR, UU} u B0,
K = 1/(1 - x - y - B0), and (Prop 4.1) the FULL first-return renewal sum exceeds 1 at theta iff
X + Y + B0(X, Y) > 1, X = 3(1-theta)^2, Y = theta^2.  theta_B := sup{theta : X + Y + B0 > 1} is the threshold of the
full first-return series, so CONJ E1-a (course, III.4) reads theta_c(E1) = theta_B.  With a time variable z per letter
the closed part of Q_n(E1) grows at rate Lambda(theta) = 1/z*, z* the root of zX + Y + B0(zX, Y) = 1
(renewal; e1_theory Prop 3.2), and the rate form of E1-a (e1_theory §3) is lambda(E1, theta) = max(1, Lambda(theta)).

Claims checked here (VERIFIED numerics on exact integer tables; the extrapolations are INFERENCE):
  (1) theta_B by two routes: (a) the shell-truncated thresholds theta_N (all B0 terms with a + b <= N), N <= 18
      rigorous-complete (rows a = 0, 1 vanish, PROVED), N <= 25 assuming the observed support cone
      a + 1 <= 2b, b + 1 <= 2a (VERIFIED on the whole window, INFERENCE beyond), extrapolated by block-geometric
      tails and by a power law; (b) the shell sums t_N = sum_{a+b=N} b_{a,b} X^a Y^b at the root: their ratio says
      whether the root is inside the convergence domain of B0 (ratio < 1: genuine root, geometric truncation error)
      or on its boundary (ratio -> 1: 'critical', as at g = -1).  Also the X = Y slice: growth of B0 against the
      growth of K (a pole of K at the renewal root makes K grow strictly faster than B0).
  (2) rate test: Lambda_k (closed rate from B0 rows a <= k, i.e. merges of length L <= k+1) against the direct
      single-point growth ratio lambda_k = delta_{k+1}/delta_k of e336 at the same depth, several theta, E1 and b = -2.
      Rigorous direction: lambda(E1) >= Lambda >= Lambda_k (closed part <= Q_n; B0 truncation is coefficientwise).
  (3) theta_c(direct) and theta_B from the same 3-level geometric extrapolation of lambda_k and Lambda_k.
Controls:
  - e537's box thresholds (7,6) 0.557586, (8,6) 0.559056, (12,10) 0.561913, (15,12) 0.562605, (17,14) 0.562955
    are reproduced from the cached tables (restriction of the box, mirrored);
  - g = -1, exact (parity-class merges, closed form): K(-1) has a square-root branch point, so the renewal root
    sits ON the boundary of B0's domain (x = y = 1/3 on the diagonal slice, PROVED in the note): the same diagnostics
    must report 'critical' there (shell ratio -> 1, truncated roots converging slowly, K and B0 with equal growth);
    the DP is checked against brute-force W(-1) merges (T <= 12) and c_{2,2} = 5, c_{3,1} = 3;
  - synthetic B0 = c (1 - sqrt(1 - 4 q kappa x y)), kappa = 1/(4 X0 Y0), c set so that the root is theta0 = 0.563:
    q = 0.88^2 and 0.95^2 (root inside, known shell ratio sqrt(q)) and q = 1 (critical); the extrapolations must
    recover theta0 and the ratio diagnostics must separate the cases;
  - b = -2 (second norm-3 point) through the same pipeline, with its own direct e336 run.
  - wrong variant: dropping the mirrored half of the window (no tau-extension) must lower every threshold.
Usage:
  python e538_B0_asymptotics.py tables B LMAX EMAX      # cache c, B0 (via e537.counts; E1 (17,14) ~30 s, < 4 GB)
  python e538_B0_asymptotics.py direct B K th1,th2,...  # cache e336 lambda_k at the root of x^2 + Bx + 3 (K <= 15 at 4 GB)
  python e538_B0_asymptotics.py analyze                 # everything else (light)
Results (2027-01-02; system python, run_capped --mem=3 --rss=4; tables ~30 s each, direct ~6 s per theta at K = 15,
analyze ~2 s; details in paper/drafts_E1a_B0.md):
  control 0: all five e537 box thresholds reproduced; without the mirror 0.562912 < 0.562955.
  E1 shells: theta_N (N = 18 rigorous, 25 with the cone) 0.561311, 0.562564; extrapolated theta_B = 0.56343 (block
    geometric), 0.56353 (ratio trend), 0.56425 (power law).  B0 shell ratio at the root: block means 0.805, 0.851,
    0.870, 0.876 (increments shrinking x0.4, x0.33), Domb-Sykes 0.990, 0.923; K at the same point: 0.995-0.998 (pole).
    Slice x = y: B0 growth 2.043 (N <= 25) vs K growth 2.285 -> 1/x* = 2.292 (root x* = 0.4363, B0 radius ~ 0.489).
  rate test E1: lambda_k < Lambda_k at every theta in {0.5, ..., 0.57}, k = 6..15; gap ~ -1.2e-3 (k = 10-12),
    -7.5e-4 (k = 13-14), -2.6e-4 (k = 15).  3-level extrapolation: theta_c(direct) 0.56244, 0.56283, 0.56343, 0.56402
    (k_end = 12..15), 0.56396 with the published lambda_17; theta_B(closed) 0.56303, 0.56331, 0.56343, 0.56333.
    theta = 1/2: Lambda_inf ~ 1.1301, lambda_inf ~ 1.1303.
  b = -2: theta_B 0.5162 (shells) / 0.5153-0.5161 (rate route); direct 0.5145-0.5153; noisy, undecidable.
  g = -1 (critical control): slice roots 0.34522 at N = 24 (limit 1/3), B0 and K growth 2.805, 2.937 -> 3, shell ratio
    at the root 0.968, Domb-Sykes 1.04; closed rate at theta = 0.6: 1.4674 at N = 24 -> 3 rho = 1.5937 (slow).
  synthetic: true per-shell ratio 0.88 / 0.95 / 1.00 -> Domb-Sykes 0.886 / 0.957 / 1.010; the true root lies in
    [geometric, power-law] extrapolation in all three cases.
"""
import sys, os, json, math, subprocess
import numpy as np
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
SEED = {1: 82488215, -2: 40610314}      # m with g = -4^m mod 3^18 at the roots = 2 mod 3 (checked in 'direct')


def XY(th):
    return 3 * (1 - th) ** 2, th ** 2


# ---------------------------------------------------------------- tables
def tables(b, L, E):
    sys.path.insert(0, HERE)
    from e537_mirror_renewal import counts
    c = counts(b, L, E, "exact")
    assert c is not None, "int64 overflow: exact counts unavailable"
    B = b0_from_c({(l - 1, e): v for (l, e), v in c.items() if l >= 1})
    out = {"b": b, "LMAX": L, "EMAX": E, "c": {f"{l},{e}": v for (l, e), v in c.items()},
           "B0": {f"{p},{q}": v for (p, q), v in B.items() if v}}
    fn = os.path.join(DATA, f"e538_tab_b{b}_{L}_{E}.json")
    json.dump(out, open(fn, "w"))
    print("saved", fn, len(out["B0"]), "nonzero B0 coefficients")


def b0_from_c(K):
    """B0 = 1 - 1/K - x - y on a down-closed set of grades (path grading)."""
    B = {}
    for n in sorted(K, key=lambda k: (sum(k), k)):
        if n == (0, 0): continue
        v = K[n]
        for mk, bv in B.items():
            if bv and mk[0] <= n[0] and mk[1] <= n[1] and mk != n:
                v -= bv * K[(n[0] - mk[0], n[1] - mk[1])]
        B[n] = v
    assert B.get((1, 0)) == 1 and B.get((0, 1)) == 1
    B.pop((1, 0)); B.pop((0, 1))
    return {k: v for k, v in B.items() if v}


def load(b, L, E, mirror=True):
    d = json.load(open(os.path.join(DATA, f"e538_tab_b{b}_{L}_{E}.json")))
    B = {tuple(map(int, k.split(','))): v for k, v in d["B0"].items()}
    c = {tuple(map(int, k.split(','))): v for k, v in d["c"].items()}
    assert min(B.values()) > 0
    inW = lambda p, q: p <= L - 1 and q <= E
    asym = sum(1 for (p, q), v in B.items() if inW(q, p) and B.get((q, p), 0) != v)
    assert asym == 0, "B0 not mirror-symmetric on the overlap"
    D = dict(B)
    if mirror:
        for (p, q), v in B.items(): D.setdefault((q, p), v)
    known = (lambda p, q: inW(p, q) or (mirror and inW(q, p)) or p <= 1 or q <= 1)
    return D, c, known


# ---------------------------------------------------------------- generic diagnostics on a coefficient dict
def shells(D, X, Y, NN):
    t = np.zeros(NN + 1)
    for (p, q), v in D.items():
        if p + q <= NN: t[p + q] += v * X ** p * Y ** q
    return t


def theta_root(D, NN, lo=0.5 + 1e-9, hi=0.7):
    f = lambda th: sum(XY(th)) + shells(D, *XY(th), NN).sum() - 1
    if f(lo) <= 0: return None
    return brentq(f, lo, hi, xtol=1e-15)


def block_extrap(seq, p, label=""):
    """seq: dict N -> value (increasing to a limit).  Block-p differences Delta_j = s_{N_j} - s_{N_j - p};
    geometric tail with the last block ratio, and a power-law tail fitted on the last two blocks."""
    Ns = sorted(seq); Nl = Ns[-1]
    blk = [(N, seq[N] - seq[N - p]) for N in Ns if N - p in seq and N % p == Nl % p]
    if len(blk) < 3: return None
    (N1, d1), (N2, d2), (N3, d3) = blk[-3:]
    r1, r2 = d2 / d1, d3 / d2
    geo = seq[Nl] + d3 * r2 / (1 - r2) if 0 < r2 < 1 else float('inf')
    geo_up = seq[Nl] + d3 * (2 * r2 - r1) / (1 - (2 * r2 - r1)) if 0 < 2 * r2 - r1 < 1 else float('inf')
    s = math.log(d2 / d3) / math.log(N3 / N2)              # Delta ~ N^{-s}
    powl = seq[Nl] + (d3 * (N3 / p) / (s - 1) if s > 1 else float('inf'))
    return dict(r_blocks=(r1, r2), geo=geo, geo_trend=geo_up, pow_exp=s, pow=powl)


def ratio_blocks(t, p, N0):
    """geometric means over blocks of p consecutive two-step ratios sqrt(t_N / t_{N-2})."""
    r2 = {N: math.sqrt(t[N] / t[N - 2]) for N in range(N0, len(t)) if t[N - 2] > 0 and t[N] > 0}
    Ns = sorted(r2); out = []
    for j in range(len(Ns) // p):
        blk = Ns[len(Ns) - (j + 1) * p: len(Ns) - j * p]
        out.append((blk[-1], math.exp(sum(math.log(r2[N]) for N in blk) / p)))
    return sorted(out)


def incr(rb):
    """increments of consecutive block means and their ratios (fast decay: ratio converging geometrically)."""
    d = [b - a for (_, a), (_, b) in zip(rb, rb[1:])]
    return " ".join(f"{x:+.3f}" for x in d) + "  (ratios " + " ".join(f"{y / x:.2f}" for x, y in zip(d, d[1:]) if x) + ")"


def domb_sykes(rb):
    """fit r_N = r_inf (1 + g/N) through consecutive block means (N, r)."""
    out = []
    for (N1, a), (N2, b) in zip(rb, rb[1:]):
        g = (b - a) / (a / N2 - b / N1)
        out.append((N2, b / (1 + g / N2), g))
    return out


# ---------------------------------------------------------------- closed-part rate
def Lambda(D, th, keep):
    X, Y = XY(th)
    items = [(p, q, v) for (p, q), v in D.items() if keep(p, q)]
    f = lambda z: z * X + Y + sum(v * (z * X) ** p * Y ** q for p, q, v in items) - 1
    return 1 / brentq(f, 0.2, 1.5, xtol=1e-15)


# ---------------------------------------------------------------- g = -1 exact (parity-class merges)
def c_minus1(LM, EM):
    """c_{L,E}(-1): pairs of words, equal length L and excess E, letterwise equal parity (DP over (E_u, E_v))."""
    c = {(0, 0): 1}
    T = np.zeros((EM + 1, EM + 1), dtype=object); T[0, 0] = 1
    for L in range(1, LM + 1):
        N = np.zeros_like(T)
        for i in range(EM + 1):
            for j in range(EM + 1):
                if T[i, j] == 0: continue
                for da in range(EM + 1 - i):
                    for db in range(da % 2, EM + 1 - j, 2):
                        N[i + da, j + db] += T[i, j]
        T = N
        for e in range(EM + 1): c[(L, e)] = int(T[e, e])
    return c


def brute_minus1(TB):
    """independent check: c_{L,E}(-1) from W = sum_i 3^i (-1)^{T - S_{i+1}} (integers), T <= TB."""
    from collections import Counter
    cnt = Counter()
    for T in range(1, TB + 1):
        cls = Counter()
        for mask in range(1 << (T - 1)):
            s = [(mask >> i) & 1 for i in range(T - 1)] + [1]
            S = [i + 1 for i in range(T) if s[i]]
            W = sum(3 ** i * (-1) ** (T - S[i]) for i in range(len(S)))
            cls[(len(S), W)] += 1
        for (L, W), n in cls.items(): cnt[(L, T - L)] += n * n
    return cnt


# ---------------------------------------------------------------- analysis
def analyze():
    pr = lambda *a: print(*a, flush=True)
    # ---- control 0: e537 box thresholds
    D1, c1, known1 = load(1, 17, 14)
    pr("== control 0: e537 box thresholds from the cached E1 table (mirrored) ==")
    for (L, E), ref in (((7, 6), 0.557586), ((8, 6), 0.559056), ((12, 10), 0.561913), ((15, 12), 0.562605),
                        ((17, 14), 0.562955)):
        sub = {k: v for k, v in D1.items() if (k[0] <= L - 1 and k[1] <= E) or (k[1] <= L - 1 and k[0] <= E)}
        th = theta_root(sub, 99)
        pr(f"   ({L},{E}): {th:.6f}  (e537 {ref})  {'OK' if abs(th - ref) < 2e-6 else 'MISMATCH'}")
    Dn, _, _ = load(1, 17, 14, mirror=False)
    pr(f"   wrong variant (no mirror extension): {theta_root(Dn, 99):.6f} < {theta_root(D1, 99):.6f}")

    for b, (L, E), p in ((1, (17, 14), 3), (-2, (16, 13), 3)):
        D, c, known = load(b, L, E)
        name = "E1" if b == 1 else "b=-2"
        pr(f"\n== {name}: window ({L},{E}) + mirror; {len(D)} nonzero coefficients ==")
        cone = lambda q, r: 2 * r >= q + 1 and 2 * q >= r + 1
        out_cone = [k for k in D if not cone(*k)]
        if out_cone:                                     # fall back to the weaker cone a <= 2b, b <= 2a
            cone = lambda q, r: 2 * r >= q and 2 * q >= r
            assert all(cone(*k) for k in D)
        Nrig = max(N for N in range(2, 80) if all(known(q, N - q) for q in range(N + 1)))
        Ncone = max(N for N in range(2, 80) if all(known(q, N - q) or not cone(q, N - q) for q in range(N + 1)))
        pr(f"   support cone a+1 <= 2b, b+1 <= 2a violated by: {out_cone} (then the cone a <= 2b, b <= 2a is used); complete shells: N <= {Nrig} (rigorous),"
           f" N <= {Ncone} (cone)")
        thN = {}
        for N in range(4, Ncone + 1):
            t = theta_root(D, N)
            if t is not None: thN[N] = t
        pr("   shell-truncated thresholds theta_N: " + ", ".join(f"{N}:{t:.6f}" for N, t in thN.items() if N >= 12))
        for top in (Nrig, Ncone):
            ex = block_extrap({N: t for N, t in thN.items() if N <= top}, p)
            pr(f"   extrapolation from N <= {top} (blocks of {p}): block ratios {ex['r_blocks'][0]:.3f}, {ex['r_blocks'][1]:.3f};"
               f" geometric {ex['geo']:.6f}; geometric with ratio trend {ex['geo_trend']:.6f};"
               f" power law (Delta ~ N^-{ex['pow_exp']:.2f}) {ex['pow']:.6f}")
        thB = theta_root(D, 999)
        # shell sums at the best root estimate, B0 and K
        th0 = block_extrap(thN, p)['geo']
        X, Y = XY(th0)
        t = shells(D, X, Y, Ncone)
        rb = ratio_blocks(t, p, 10)
        pr(f"   shell sums of B0 at theta = {th0:.5f} (X + Y = {X + Y:.4f}): block-mean ratios "
           + ", ".join(f"N<={N}: {r:.3f}" for N, r in rb))
        pr("   increments of the block means: " + incr(rb))
        pr("   Domb-Sykes r_inf from consecutive blocks: " + ", ".join(f"N={N}: {r:.3f} (g={g:+.2f})" for N, r, g in domb_sykes(rb)))
        K = {(l - 1, e): v for (l, e), v in c.items() if l >= 1}
        for (q, r), v in list(K.items()): K.setdefault((r, q), v)
        NK = max(N for N in range(2, 40) if all((q, N - q) in K for q in range(N + 1)))
        tK = np.array([sum(K[(q, N - q)] * X ** q * Y ** (N - q) for q in range(N + 1)) for N in range(NK + 1)])
        pr(f"   shell sums of K (all merged pairs) at the same point, N <= {NK}: two-step ratios "
           + " ".join(f"{math.sqrt(tK[N] / tK[N - 2]):.3f}" for N in range(NK - 5, NK + 1))
           + f"  vs B0: " + " ".join((f"{math.sqrt(t[N] / t[N - 2]):.3f}" if t[N - 2] > 0 else "nan") for N in range(NK - 5, NK + 1)))
        # diagonal slice x = y
        s = [sum(v for k, v in D.items() if sum(k) == N) for N in range(Ncone + 1)]
        kN = [sum(K[(q, N - q)] for q in range(N + 1)) for N in range(NK + 1)]
        xr = {N: brentq(lambda x: 2 * x + sum(s[M] * x ** M for M in range(N + 1)) - 1, 0.2, 0.5) for N in range(8, Ncone + 1)}
        rbs = ratio_blocks([float(v) for v in s], p, 10)
        pr(f"   slice x = y: B0 shell growth (block means of two-step ratios) " + ", ".join(f"N<={N}: {r:.3f}" for N, r in rbs)
           + f";  K shell growth k_N/k_(N-1) at N = {NK-2}..{NK}: " + " ".join(f"{kN[N] / kN[N - 1]:.4f}" for N in range(NK - 2, NK + 1)))
        pr("   increments of the slice-growth block means: " + incr(rbs))
        exs = block_extrap({N: -x for N, x in xr.items()}, p)
        pr(f"   slice root x* of 2x + B0(x,x) = 1: N={Ncone}: {xr[Ncone]:.5f}, geometric extrapolation {-exs['geo']:.5f}"
           f" (1/x* = {-1 / exs['geo']:.4f}, vs K growth); B0 radius on the slice ~ 1/{rbs[-1][1]:.3f} = {1 / rbs[-1][1]:.4f}")
        # diagonal b_{n,n}
        nd = min(L - 1, E)
        dg = [D.get((n, n), 0) for n in range(2, nd + 1)]
        pr(f"   diagonal b_(n,n), n = 2..{nd}: " + " ".join(map(str, dg)))
        pr(f"   log(b_(n,n) / C(2n,n)), n = 8..{nd}: " + " ".join(f"{math.log(D[(n, n)] / math.comb(2 * n, n)):.2f}" for n in range(8, nd + 1))
           + f";  3-step growth (b_(n,n)/b_(n-3,n-3))^(1/3), n = 11..{nd}: "
           + " ".join(f"{(D[(n, n)] / D[(n - 3, n - 3)]) ** (1 / 3):.3f}" for n in range(11, nd + 1)))
        pr(f"   full known window threshold (box + mirror, all coefficients): {thB:.6f}")

    # ---- rate test
    for b, (L, E), ths in ((1, (17, 14), (0.5, 0.55, 0.56, 0.5625, 0.565, 0.57)),
                           (-2, (16, 13), (0.5, 0.51, 0.5125, 0.515, 0.5175, 0.52))):
        D, c, known = load(b, L, E)
        fn = os.path.join(DATA, f"e538_direct_b{b}.json")
        if not os.path.exists(fn):
            pr(f"(no direct data for b={b}; run the 'direct' mode)"); continue
        dd = {float(k): {int(kk): vv for kk, vv in v.items()} for k, v in json.load(open(fn)).items()}
        name = "E1" if b == 1 else "b=-2"
        kmax_clean = min(L - 2, 14)                       # rows a <= k complete up to the cone edge via the mirror
        pr(f"\n== rate test at {name}: direct lambda_k (e336) vs closed Lambda_k (B0 rows a <= k) ==")
        res = {}
        for th in ths:
            lam = dd[th]
            Lam = {k: Lambda(D, th, lambda q, r, k=k: q <= k) for k in range(4, L)}
            diff = {k: lam[k] - Lam[k] for k in lam if k in Lam}
            pr(f"   theta={th}: " + " ".join(f"k={k}: {lam[k]:.6f}/{Lam[k]:.6f}" for k in range(9, max(lam) + 1) if k in Lam))
            pr("      lambda_k - Lambda_k: " + " ".join(f"{diff[k]:+.1e}" for k in range(6, max(lam) + 1) if k in diff))
            res[th] = (lam, Lam)
        # extrapolate both sequences by 3-level geometric tails, several end points
        pr("   3-level geometric extrapolation (triples k-6, k-3, k), limits lambda_inf / Lambda_inf:")
        for kend in range(kmax_clean - 2, kmax_clean + 2):
            row = []
            for th in ths:
                lam, Lam = res[th]
                e1 = geo3(lam, kend) if kend in lam else None
                e2 = geo3(Lam, kend) if kend <= kmax_clean + 1 else None
                row.append((th, e1, e2))
            pr(f"     k_end={kend}: " + "  ".join(f"{th}: {fmt(a)}/{fmt(bb)}" for th, a, bb in row))
            for lab, idx in (("direct theta_c", 1), ("closed theta_B", 2)):
                pts = [(th, v[idx]) for th, v in zip(ths, row) if v[idx] is not None]
                cr = crossing(pts)
                if cr: pr(f"        {lab} (lambda_inf = 1, linear interpolation): {cr:.5f}")
        if b == 1:   # SOURCED: lambda_16 (e336 table, 4 digits) and lambda_17 (l2_geometry §7.8h review, low-memory rfft)
            pub = {0.5: (1.1298, 1.129882), 0.56: (1.0060, 1.006168), 0.565: (None, 0.995873), 0.57: (0.9854, 0.985555)}
            ex17 = []
            for th, (l16, l17) in pub.items():
                lam = dict(res[th][0]) if th in res else {}
                lam[17] = l17
                e = geo3(lam, 17) if all(j in lam for j in (11, 14)) else None
                if e is not None: ex17.append((th, e))
                pr(f"   published lambda_16 = {l16}, lambda_17 = {l17} at theta = {th}; triple (11,14,17) limit: {fmt(e)}")
            pr(f"   direct theta_c from the (11,14,17) limits: {crossing(ex17):.5f};  raw lambda_17 crossing: "
               f"{crossing([(t, v[1]) for t, v in pub.items()]):.5f}")
        for lab, seqsel in (("raw crossing lambda_k = 1", 0), ("raw crossing Lambda_k = 1", 1)):
            for k in (kmax_clean, kmax_clean + 1):
                pts = [(th, res[th][seqsel].get(k)) for th in ths if res[th][seqsel].get(k) is not None]
                cr = crossing(pts)
                if cr: pr(f"   {lab} at k = {k}: {cr:.5f}")

    # ---- control: g = -1
    pr("\n== control: g = -1 (exact parity-class merges; critical by the closed form) ==")
    LM = EM = 24
    cm = c_minus1(LM, EM)
    br = brute_minus1(12)
    bad = [k for k, v in br.items() if k[0] + k[1] <= 12 and cm.get(k) != v]
    pr(f"   DP vs brute W(-1), T <= 12: {len(bad)} mismatches; c_(2,2) = {cm[(2, 2)]}, c_(3,1) = {cm[(3, 1)]} (expect 5, 3)")
    Km = {(l - 1, e): v for (l, e), v in cm.items() if l >= 1 and l - 1 <= EM}
    Bm = b0_from_c({k: v for k, v in Km.items() if k[0] <= EM and k[1] <= EM})
    Nm = EM
    s = [sum(v for k, v in Bm.items() if sum(k) == N) for N in range(Nm + 1)]
    kN = [sum(Km.get((q, N - q), 0) for q in range(N + 1)) for N in range(Nm + 1)]
    xr = {N: brentq(lambda x: 2 * x + sum(s[M] * x ** M for M in range(N + 1)) - 1, 0.1, 0.5) for N in range(6, Nm + 1)}
    pr("   slice roots x*_N: " + ", ".join(f"{N}:{xr[N]:.5f}" for N in range(8, Nm + 1, 2)) + "  (exact limit 1/3)")
    ex = block_extrap({N: -x for N, x in xr.items()}, 2)
    pr(f"   extrapolated: geometric {-ex['geo']:.5f}, power law {-ex['pow']:.5f} (exp {ex['pow_exp']:.2f})")
    rbs = ratio_blocks([float(v) for v in s], 2, 6)
    pr("   B0 slice growth (block means) " + ", ".join(f"N<={N}: {r:.3f}" for N, r in rbs[-4:])
       + f";  K growth k_N/k_(N-1): " + " ".join(f"{kN[N] / kN[N - 1]:.4f}" for N in range(Nm - 2, Nm + 1)) + "  (exact limit 3)")
    tm = [s[N] * xr[Nm] ** N for N in range(Nm + 1)]
    rb = ratio_blocks(tm, 2, 6)
    pr("   increments of the block means (slice growth): " + incr(rbs[-5:]) + "; (ratios at the root): " + incr(rb[-5:]))
    pr("   B0 shell ratios at the root: " + ", ".join(f"N<={N}: {r:.3f}" for N, r in rb[-4:])
       + "  Domb-Sykes: " + ", ".join(f"{r:.3f}" for N, r, g in domb_sykes(rb)[-3:]))

    th = 0.6; rho3 = 3 * (1 + th * th) / (1 + th) ** 2
    Lm = [Lambda(Bm, th, lambda q, r, k=k: q + r <= k) for k in (8, 12, 16, 20, 24)]
    pr(f"   closed rate at theta = 0.6 from B0(-1) shells <= 8,12,16,20,24: " + " ".join(f"{v:.4f}" for v in Lm)
       + f"  -> 3 rho = {rho3:.4f} (the full rate of Q_n(-1), reached at the boundary of B0's domain)")

    # ---- control: synthetic
    pr("\n== control: synthetic B0 = c (1 - sqrt(1 - 4 q kappa xy)), root placed at theta0 = 0.563 ==")
    th0 = 0.563; X0, Y0 = XY(th0); kap = 1 / (4 * X0 * Y0)
    for q in (0.88 ** 2, 0.95 ** 2, 1.0):
        cc = (1 - X0 - Y0) / (1 - math.sqrt(1 - q))
        Ds = {}
        cat = 1
        for n in range(1, 13):                           # 2 c Cat_{n-1} (q kappa)^n (xy)^n, shells N = 2n <= 24
            Ds[(n, n)] = 2 * cc * cat * (q * kap) ** n
            cat = cat * 2 * (2 * n - 1) // (n + 1)
        thN = {N: theta_root(Ds, N) for N in range(4, 25, 2)}
        ex = block_extrap(thN, 2)
        X, Y = XY(ex['geo'])
        t = shells(Ds, X, Y, 24)
        rb = ratio_blocks(t, 2, 6)
        pr(f"   q = {q:.4f} (true per-shell ratio at the root {math.sqrt(q):.3f}): theta_N(N=24) = {thN[24]:.6f};"
           f" geometric {ex['geo']:.6f}, power law {ex['pow']:.6f}; shell ratios "
           + ", ".join(f"{r:.3f}" for N, r in rb[-3:]) + "; Domb-Sykes " + ", ".join(f"{r:.3f}" for N, r, g in domb_sykes(rb)[-2:])
           + "; increments " + incr(rb[-4:]))


def geo3(seq, k):
    if not all(j in seq for j in (k - 6, k - 3, k)): return None
    d1, d2 = seq[k - 3] - seq[k - 6], seq[k] - seq[k - 3]
    r = d2 / d1
    return seq[k] + d2 * r / (1 - r) if 0 < r < 1 else None


def fmt(v):
    return f"{v:.5f}" if v is not None else "  -  "


def crossing(pts):
    pts = sorted(pts)
    for (t1, v1), (t2, v2) in zip(pts, pts[1:]):
        if v1 >= 1 > v2: return t1 + (t2 - t1) * (v1 - 1) / (v1 - v2)
    return None


def direct(b, K, ths):
    """run e336 at the root of x^2 + b x + 3 (seed = discrete log of -g) and cache lambda_k."""
    g = 2
    for k in range(2, 20):
        g = next(g + t * 3 ** (k - 1) for t in range(3) if ((g + t * 3 ** (k - 1)) ** 2 + b * (g + t * 3 ** (k - 1)) + 3) % 3 ** k == 0)
    m = SEED[b]
    assert (pow(4, m, 3 ** 18) + g) % 3 ** 18 == 0, "seed does not match the root"
    fn = os.path.join(DATA, f"e538_direct_b{b}.json")
    res = json.load(open(fn)) if os.path.exists(fn) else {}
    for th in ths:
        out = subprocess.run([sys.executable, os.path.join(HERE, "e336_branch_follow.py"), str(th), str(K),
                              "--seed", str(m), "--s", "17"], capture_output=True, text=True, check=True).stdout
        lam = {}
        for line in out.splitlines():
            w = line.split()
            if w and w[0].isdigit() and len(w) >= 8: lam[int(w[0])] = float(w[-2])
            if w and w[0] == "final": assert int(w[-3]) == g % 3 ** (K + 1), "e336 did not follow the root"
        res[str(th)] = lam
        print(f"b={b} theta={th}: lambda_{K} = {lam[K]:.6f}", flush=True)
    json.dump(res, open(fn, "w"))


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "tables":
        tables(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]))
    elif mode == "direct":
        direct(int(sys.argv[2]), int(sys.argv[3]), [float(t) for t in sys.argv[4].split(",")])
    else:
        analyze()
