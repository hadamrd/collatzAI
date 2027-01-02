"""e535: rigorous version of the e503 cover (Theorem 10.7 of e1_theory §10.5-10.6): float64 with PROVEN error bounds.

Claim (computer-assisted, rigorous). For every s in the polar region |s| in [RMIN, RMAX], arg s in [TH0, TH1], and
d in {1, 2}, the equation 1 + G_u = s^d (1 + G_v), G in Omega_0(s) = {sum_{k>=1} 3^-k s^{r_k}: r strictly increasing,
r_k >= k, finite}, has no solution (e1_theory §10.4 reduction; d >= 3 is excluded analytically: (1 - rho) > R^3 (1 + rho)
is checked here in exact rationals at R = RB, and it is monotone in R).
Certificates per cell (polar cell [a0, a1] x [t0, t1], float centre c, R := a1 >= |s| for s in the cell, |c| <= a1
checked exactly, delta >= sup_cell |s - c| proven):
  disk (exact rationals):  |1 - c^d| > d delta R^(d-1) + rho(R)(1 + R^d)     (checked as squares in Fractions);
  direction w (float DP + proven error):  Fr(mf) - E_d - W tail(R)(1 + R^d) - W delta P_d(R) > 0   (in Fractions),
    mf = -(fl(Re w + DPf(w)) + fl(Re v + DPf(v))), v = fl(-w c^d), DPf = float64 DP over k <= 40, r <= 80,
    E_d = proven a-priori bound on |mf - m_exact(c, w)| (standard model, u = 2^-53; derivation in
    paper/drafts_e503_rigorous.md), W >= |w| (checked exactly), tail(R) = (R/3)^41/(1 - R/3) + R^81/(3 - R),
    P_d(R) = S(R) + d R^(d-1)(1 + rho) + R^d S(R), S(R) = sum_{k>=1} 3^-k max_{r>=k} r R^(r-1) in closed form.
  delta = sqrt((max(a1-rc, rc-a0))^2 + a1^2 (max(t1-tc, tc-t0))^2) (rounded up) + |c - rc e^{i tc}| (mpmath.iv).
Every float op in the DP is a separate IEEE-754 round-to-nearest op (numpy ufuncs / Python floats; x86-64 SSE2);
underflow is covered by an additive 2^-1000 budget in E_d (review CORRECTION: the old 'no underflow' argument bounded moduli only). Max is exact.
Self-test (--selftest): exact-Fraction DP at sample points; observed |float - exact| must be > 0 and <= the proven bound.
Wrong variant: RMAX = 0.7502 (past 3/4) must leave uncovered cells near arg 0 and pi.
Usage: python e535_noMerge_rigorous.py RMIN RMAX NR NT TH0 TH1      (TH1 = 'pi+' means the next float above pi)
       python e535_noMerge_rigorous.py --selftest
"""
import sys, math, cmath, time
from fractions import Fraction as Fr
from functools import lru_cache
import numpy as np
import mpmath
from mpmath import iv

KC, RC = 40, 80
NPHI = 96
U = Fr(1, 2 ** 53)


def gam(n):
    return n * U / (1 - n * U)


SQ2 = Fr(14143, 10000)          # > sqrt(2)
MU = SQ2 * gam(2)               # complex multiplication: |fl(xy) - xy| <= sqrt2 gamma_2 |x||y| (with or without FMA)
W = 1 + Fr(1, 2 ** 48)          # asserted bound on |w| of every direction used
RB = Fr(751, 1000)              # global bound on a1 (and |c|) for every run of this script
FL3 = [0.0] + [float(Fr(1, 3 ** k)) for k in range(1, KC + 1)]   # correctly rounded 3^-k


def rho(R):
    return R / (3 - R)


def E_bound(d):
    """proven bound on |mf - m_exact(c,w)| (no tail, no perturbation), uniform over |c| <= RB, |w| <= W"""
    rb = rho(RB)
    eps_pow = (1 + MU) ** (RC - 1) - 1                      # |p_r - c^r| <= eps_pow |c|^r, r <= RC
    beta = eps_pow + gam(2) * (1 + eps_pow) * (2 + gam(2))  # per-term error / (3^-k |v| |c|^r)
    edp = rb * (beta + gam(KC - 1) * (1 + beta))            # |DPf(v) - DPex(v)| <= |v| edp
    eps_sd = 0 if d == 1 else MU
    V = W * RB ** d * (1 + eps_sd) * (1 + MU)               # |v_f| bound
    ev = W * RB ** d * (eps_sd + MU * (1 + eps_sd))         # |v_f - (-w c^d)| bound
    sumabs = (W + V) * (1 + rb + edp)                       # |Re w| + |DPf(w)| + |Re v| + |DPf(v)|
    # underflow (review 2027-01-02): fl(x*y) = xy(1+e) + eta, |eta| <= 2^-1075; addition of floats is exact
    # relative to the standard model even with subnormals. Each margin uses < 10^5 multiplications, each eta is
    # propagated with factors <= 1.02, so 2^-1000 (~1e-301) is a very conservative additive budget.
    E_UF = Fr(1, 2 ** 1000)
    return W * edp + V * edp + ev * rb + ev + gam(3) * sumabs + E_UF


E_D = {1: E_bound(1), 2: E_bound(2)}


@lru_cache(maxsize=None)
def tail_up(a1):
    R = Fr(a1)
    return (R / 3) ** (KC + 1) / (1 - R / 3) + R ** (RC + 1) / (3 - R)


@lru_cache(maxsize=None)
def S_up(a1):
    """S(R) = sum_{k>=1} 3^-k M_k, M_k = sup_{r>=k} r R^(r-1); exact (r R^(r-1) is decreasing for r >= R/(1-R))"""
    R = Fr(a1)
    K0 = max(3, math.ceil(R / (1 - R)))
    full = Fr(3) / (3 - R) ** 2                       # sum_k 3^-k k R^(k-1)
    corr = Fr(0)
    for k in range(1, K0 + 1):
        Mk = max(r * R ** (r - 1) for r in range(k, K0 + 2))
        corr += Fr(1, 3 ** k) * (Mk - k * R ** (k - 1))
    return full + corr


@lru_cache(maxsize=None)
def P_up(a1, d):
    R = Fr(a1); S = S_up(a1)
    return S + d * R ** (d - 1) * (1 + rho(R)) + R ** d * S


def fr_up_sqrt(q):
    x = math.sqrt(float(q))
    while Fr(x) ** 2 < q:
        x = math.nextafter(x, math.inf)
    return Fr(x)


def mpf_fr(t):
    """exact value of a raw mpmath mpf tuple (sign, man, exp, bc) -- the interval endpoints, no re-rounding"""
    sgn, man, ex, bc = t
    return (-1) ** sgn * Fr(man) * Fr(2) ** ex


iv.prec = 120


def cell_centre(a0, a1, t0, t1):
    rc = (a0 + a1) / 2; tc = (t0 + t1) / 2
    c = complex(rc * math.cos(tc), rc * math.sin(tc))
    cr, ci = Fr(c.real), Fr(c.imag)
    if not (cr * cr + ci * ci <= Fr(a1) ** 2): raise SystemExit('soundness check failed: cr * cr + ci * ci <= Fr(a1) ** 2')
    hr = max(Fr(a1) - Fr(rc), Fr(rc) - Fr(a0)); ht = max(Fr(t1) - Fr(tc), Fr(tc) - Fr(t0))
    d1 = fr_up_sqrt(hr * hr + Fr(a1) ** 2 * ht * ht)
    T = iv.mpf(tc); co = iv.mpf(rc) * iv.cos(T); si = iv.mpf(rc) * iv.sin(T)
    (ca, cb), (sa, sb) = co._mpi_, si._mpi_
    if not (mpf_fr(ca) <= mpf_fr(cb) and mpf_fr(sa) <= mpf_fr(sb)): raise SystemExit('soundness check failed: mpf_fr(ca) <= mpf_fr(cb) and mpf_fr(sa) ')
    ex = max(abs(mpf_fr(ca) - cr), abs(mpf_fr(cb) - cr))
    ey = max(abs(mpf_fr(sa) - ci), abs(mpf_fr(sb) - ci))
    return c, d1 + ex + ey, rc, tc


def powers(c):
    p = [1 + 0j]
    for r in range(1, RC + 1):
        p.append(p[-1] * c)
    return np.array([z.real for z in p]), np.array([z.imag for z in p])


def dp_vec(vr, vi, PR, PI):
    """float DP, vectorized over directions; every op is one IEEE op per entry"""
    m = vr.shape[0]
    re = vr[:, None] * PR[None, :] - vi[:, None] * PI[None, :]
    nxt = np.zeros((m, RC + 2))
    for k in range(KC, 0, -1):
        cur = np.full((m, RC + 2), -np.inf)
        cur[:, k:RC + 1] = FL3[k] * re[:, k:RC + 1] + nxt[:, k + 1:RC + 2]
        suf = np.maximum.accumulate(cur[:, ::-1], axis=1)[:, ::-1]
        nxt = np.maximum(suf, 0.0)
    return nxt[:, 1]


def directions(c, d):
    sd = c if d == 1 else c * c
    base = cmath.phase(sd - 1)
    ws = [cmath.exp(-1j * (base + (j - NPHI // 2) * (math.pi / NPHI))) for j in range(NPHI)]
    wr = np.array([w.real for w in ws]); wi = np.array([w.imag for w in ws])
    return sd, wr, wi


def float_margins(c, d, PR, PI):
    sd, wr, wi = directions(c, d)
    v2r = -(wr * sd.real - wi * sd.imag); v2i = -(wr * sd.imag + wi * sd.real)
    H1 = wr + dp_vec(wr, wi, PR, PI)
    H2 = v2r + dp_vec(v2r, v2i, PR, PI)
    return -(H1 + H2), wr, wi


def certify_d(c, d, delta, a1, PR, PI):
    """returns (ok, slack_float, how)"""
    R = Fr(a1); cr, ci = Fr(c.real), Fr(c.imag)
    if d == 1:
        zr, zi = cr, ci
    else:
        zr, zi = cr * cr - ci * ci, 2 * cr * ci
    X = d * delta * R ** (d - 1) + rho(R) * (1 + R ** d)
    q = (1 - zr) ** 2 + zi ** 2
    disk_slack = math.sqrt(float(q)) - float(X)
    if q > X * X:
        return True, disk_slack, "disk"
    m, wr, wi = float_margins(c, d, PR, PI)
    j = int(np.argmax(m))
    if not (Fr(float(wr[j])) ** 2 + Fr(float(wi[j])) ** 2 <= W * W): raise SystemExit('soundness check failed: Fr(float(wr[j])) ** 2 + Fr(float(wi[j]))')
    lhs = Fr(float(m[j])) - E_D[d] - W * tail_up(a1) * (1 + R ** d) - W * delta * P_up(a1, d)
    return lhs > 0, float(lhs), "dp"


def run(RMIN, RMAX, NR, NT, TH0, TH1):
    if not (Fr(RMAX) <= RB): raise SystemExit('soundness check failed: Fr(RMAX) <= RB')
    # d >= 3: (1 - rho) > R^3 (1 + rho), LHS decreasing, RHS increasing in R: exact check at RB suffices
    if not (1 - rho(RB) > RB ** 3 * (1 + rho(RB))): raise SystemExit('soundness check failed: 1 - rho(RB) > RB ** 3 * (1 + rho(RB))')
    print(f"E_total: d=1 {float(E_D[1]):.3e}, d=2 {float(E_D[2]):.3e} (proven, uniform over |c| <= {float(RB)})")
    t_start = time.time()
    radii = np.linspace(RMIN, RMAX, NR + 1); thetas = np.linspace(TH0, TH1, NT + 1)
    if not (radii[0] == RMIN and radii[-1] == RMAX and thetas[0] == TH0 and thetas[-1] == TH1): raise SystemExit('soundness check failed: radii[0] == RMIN and radii[-1] == RMAX a')
    bad = []; ncell = 0; nleaf = 0; worst = (math.inf, None); ndisk = ndp = 0
    for i in range(NR):
        stack = [(float(radii[i]), float(radii[i + 1]), float(thetas[j]), float(thetas[j + 1]), 0) for j in range(NT)]
        while stack:
            a0, a1, t0, t1, depth = stack.pop()
            ncell += 1
            c, delta, rc, tc = cell_centre(a0, a1, t0, t1)
            PR, PI = powers(c)
            ok = True; slack = math.inf; hows = []
            for d in (1, 2):
                okd, sl, how = certify_d(c, d, delta, a1, PR, PI)
                hows.append(how)
                if not okd:
                    ok = False; break
                slack = min(slack, sl)
            if ok:
                nleaf += 1
                ndisk += hows.count("disk"); ndp += hows.count("dp")
                if slack < worst[0]:
                    worst = (slack, (rc, tc, "/".join(hows)))
                continue
            if depth >= 8:
                bad.append((a0, a1, t0, t1)); continue
            am = (a0 + a1) / 2; tm = (t0 + t1) / 2
            stack += [(a0, am, t0, tm, depth + 1), (a0, am, tm, t1, depth + 1),
                      (am, a1, t0, tm, depth + 1), (am, a1, tm, t1, depth + 1)]
    print(f"|s| in [{RMIN!r}, {RMAX!r}], arg in [{TH0!r}, {TH1!r}], NR NT = {NR} {NT}: cells checked {ncell}, "
          f"accepted leaves {nleaf}, uncovered {len(bad)}")
    print(f"  certificates used: disk {ndisk}, dp {ndp}; worst rigorous slack {worst[0]:.4e} at (|s|, arg, d1/d2) = "
          f"{worst[1]}; time {time.time() - t_start:.0f}s")
    if bad:
        past = [b for b in bad if b[0] >= 0.75]
        print(f"  uncovered summary: radii [{min(b[0] for b in bad):.6f}, {max(b[1] for b in bad):.6f}], "
              f"args [{min(b[2] for b in bad):.6f}, {max(b[3] for b in bad):.6f}]; with a0 >= 3/4: {len(past)} "
              f"(args near 0: {sum(b[3] <= 0.0924 for b in past)}, near pi: {sum(b[2] >= 3.0368 for b in past)}); "
              f"inside the band 0.0923 <= arg <= 3.0369: {sum(b[3] > 0.0923 and b[2] < 3.0369 for b in bad)}")
        for b in sorted(bad, key=lambda b: -b[0])[:6]:
            print("  uncovered cell r=[%.8f,%.8f] theta=[%.6f,%.6f]" % b)


def selftest():
    """exact-Fraction DP at sample centres; float error must be <= proven bound (and > 0)"""
    def dp_exact(vr, vi, pr, pi):
        nxt = [Fr(0)] * (RC + 2)
        for k in range(KC, 0, -1):
            cur = [None] * (RC + 2)
            for r in range(k, RC + 1):
                cur[r] = Fr(1, 3 ** k) * (vr * pr[r] - vi * pi[r]) + nxt[r + 1]
            new = [Fr(0)] * (RC + 2); best = Fr(0)
            for r in range(RC, 0, -1):
                if cur[r] is not None and cur[r] > best:
                    best = cur[r]
                new[r] = best
            nxt = new
        return nxt[1]
    worst_ratio = 0.0; nz = 0
    for (R, th) in [(0.7498, 3.1412), (0.7, 1.0), (0.62, 0.3), (0.7499, 0.05), (0.745, 2.0)]:
        c = complex(R * math.cos(th), R * math.sin(th)); PR, PI = powers(c)
        cr, ci = Fr(c.real), Fr(c.imag)
        pr = [Fr(1)]; pi = [Fr(0)]
        for r in range(1, RC + 1):
            pr, pi = pr + [pr[-1] * cr - pi[-1] * ci], pi + [pr[-1] * ci + pi[-1] * cr]
        for d in (1, 2):
            m, wr, wi = float_margins(c, d, PR, PI)
            sdr, sdi = (cr, ci) if d == 1 else (cr * cr - ci * ci, 2 * cr * ci)
            for j in (0, NPHI // 3, NPHI // 2, NPHI - 1):
                w_r, w_i = Fr(float(wr[j])), Fr(float(wi[j]))
                v_r, v_i = -(w_r * sdr - w_i * sdi), -(w_r * sdi + w_i * sdr)
                mex = -(w_r + dp_exact(w_r, w_i, pr, pi) + v_r + dp_exact(v_r, v_i, pr, pi))
                err = abs(Fr(float(m[j])) - mex)
                ratio = float(err / E_D[d]); worst_ratio = max(worst_ratio, ratio); nz += err > 0
                assert err <= E_D[d], (R, th, d, j, float(err))
        print(f"  sample |c|={R} arg={th}: ok")
    print(f"selftest: max observed error / proven bound = {worst_ratio:.3e}; nonzero errors {nz} of 40")
    # closed form S vs brute force (finite r range), and tail vs brute force over one extremal sequence
    for a1 in (0.6, 0.7, 0.745, 0.75):
        brute = sum(Fr(1, 3 ** k) * max(r * Fr(a1) ** (r - 1) for r in range(k, k + 60)) for k in range(1, 60))
        assert brute <= S_up(a1) <= brute + Fr(1, 10 ** 20), a1
    print("selftest: closed-form S(R) matches brute force at R = 0.6, 0.7, 0.745, 0.75")
    # delta: sup over the cell of |s - c| (corners, edge points, random points; 50-digit mpmath) must be <= delta
    import random
    random.seed(535); mpmath.mp.prec = 170; worst = 0.0
    for (a0, a1, t0, t1) in [(0.6, 0.605, 0.0, 0.05), (0.7499, 0.75, 3.0369 - 0.01, 3.0369), (0.74, 0.745, 3.09, 3.15),
                             (0.6, 0.745, 1.0, 1.5), (0.749, 0.7499, 2.94, math.nextafter(math.pi, 4.0))]:
        c, delta, rc, tc = cell_centre(a0, a1, t0, t1)
        pts = [(a, t) for a in (a0, a1) for t in (t0, t1)] + [(random.uniform(a0, a1), random.uniform(t0, t1)) for _ in range(200)]
        for (a, t) in pts:
            dist = mpmath.fabs(mpmath.mpf(a) * mpmath.expj(mpmath.mpf(t)) - mpmath.mpc(c.real, c.imag))
            assert dist <= mpmath.mpf(delta.numerator) / delta.denominator
            worst = max(worst, float(dist / (mpmath.mpf(delta.numerator) / delta.denominator)))
    print(f"selftest: sampled |s - c| / delta <= {worst:.6f} (<= 1 required) on 5 cells incl. arg near pi")


if __name__ == "__main__":
    if sys.argv[1] == "--selftest":
        selftest(); sys.exit(0)
    RMIN = float(sys.argv[1]); RMAX = float(sys.argv[2]); NR = int(sys.argv[3]); NT = int(sys.argv[4])
    TH0 = float(sys.argv[5]); TH1 = math.nextafter(math.pi, 4.0) if sys.argv[6] == "pi+" else float(sys.argv[6])
    run(RMIN, RMAX, NR, NT, TH0, TH1)
