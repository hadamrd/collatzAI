"""e536: level-wise parity vs the real relaxation (Homework II.3 of paper/tangent_pairs_course.md).

Write-up: paper/drafts_parity_bound.md.  Base q = 3 throughout unless stated.  Nothing here bears on Collatz.

Claims checked here (labels as in the note):
  (1) Theorem C+ (PROVED, paper): every base-3 tangent pair of order k >= 1 has span N >= 4k^2 + 3.
      Proof ingredient checked exactly: f_k(W) = T_k(1+2/W) - T_k(1-2/W) >= 4k^2/W (all Taylor coefficients of
      T_k at 1 are >= 0), plus the large-gap case via Theorem C.  `cplus` also checks the inequality chain of the
      proof on the exact minimal pairs (k = 1..4) and the statement against them.
  (2) Single-function ceiling (VERIFIED, exact rational certificate): the LP relaxation "top level exact, rest =
      parity-signed masses, each side total < 1/2, per-point mass <= 1/3, x-rest <= x_t - 1, y-rest <= y_t - 1,
      integer points" is feasible at N = 4k^2 + 3 (k = 2..5), so no argument valid for that relaxation (in
      particular no single test polynomial, with or without parity) proves more than C+.  `lp`, `lpcert`.
      Control: if the rest may reach the top point (support [1, N]) the LP is feasible earlier.
  (3) k = 2, even gaps + integer linear carries, real midpoints, FREE signs: least span exactly 20 > 19.567 = R_3(2)
      (PROVED, computer-assisted, exact rational arithmetic, exhaustive over the a-priori box).  `carry2`.
      Wrong variant (half-integer carries allowed) must go below 20; control: the e493 real point, fed into the
      same closed-form LP with its real carries, must give <= 19.567.
  (5) Integer pairs with even gaps but FREE signs (exact DFS, VERIFIED): least spans 8, 20, 56 for k = 1, 2, 3 and
      none <= 88 at k = 4 (tied control 8, 21, 63; tied k = 5: none <= 135, 3.54e6 nodes).  `intdfs`.
  (4) Relaxation ladder (VERIFIED feasible points = upper bounds; local optimizer): R0 (e493), P (letter parity:
      same-sign consecutive letters >= 2; every gap >= 2), PS (P + points of different sign class >= 1 apart).
      `relax`.

Usage (through ./run_capped.sh, CLAUDE.md s3):
  python e536_parity_bound.py cplus [KMAX]
  python e536_parity_bound.py lp K H NLO NHI [par|free|par_full] [box]
  python e536_parity_bound.py lpcert K
  python e536_parity_bound.py carry2
  python e536_parity_bound.py intdfs K S free|tied                       (integer, even gaps, free or tied signs)
  python e536_parity_bound.py relax K LMIN LMAX STARTS MODE [SEED]      (MODE in R0, P, PS)
  python e536_parity_bound.py controls
"""
import itertools
import sys
from fractions import Fraction as Fr
from math import comb, cos, pi

import numpy as np

# ----------------------------------------------------------------------------------------------- exact helpers

MIN_PAIRS = {
    1: ((1, 6), (7, 8)),
    2: ((1, 12, 19), (7, 20, 21)),
    3: ((1, 16, 18, 31, 52, 61), (19, 22, 54, 55, 62, 63)),
    4: ((1, 16, 24, 26, 29, 39, 64, 82, 105, 145, 147), (19, 22, 24, 32, 67, 87, 96, 102, 125, 135, 149)),
}
R3 = {1: 7.5, 2: 19.5667, 3: 39.5666, 4: 69.2, 5: 109.8}   # e493 feasible real spans (upper bounds on R_3(k))
M3 = {1: 8, 2: 21, 3: 63, 4: 149}


def Tj(X, Y, j, q=3):
    return sum(q ** i * ((-1) ** X[i] * comb(X[i], j) - (-1) ** Y[i] * comb(Y[i], j)) for i in range(len(X)))


def is_pair(X, Y, k, q=3):
    ok = len(X) == len(Y) and X[0] >= 1 and Y[0] >= 1 and X[0] != Y[0] and X[-1] != Y[-1]
    ok = ok and all(X[i] < X[i + 1] for i in range(len(X) - 1)) and all(Y[i] < Y[i + 1] for i in range(len(Y) - 1))
    return ok and all(Tj(X, Y, j, q) == 0 for j in range(k + 1))


def cheb_coeffs(k):
    """integer coefficients of T_k (power basis)."""
    a, b = [1], [0, 1]
    if k == 0:
        return a
    for _ in range(k - 1):
        c = [0] + [2 * v for v in b]
        for i, v in enumerate(a):
            c[i] -= v
        a, b = b, c
    return b


def T(k, x):
    return sum(c * x ** i for i, c in enumerate(cheb_coeffs(k)))


# ----------------------------------------------------------------------------------------------- (1) Theorem C+

def cplus(KMAX=40):
    print("Theorem C+: N >= 4k^2+3.  (i) exact check f_k(W) >= 4k^2/W at W in {4k^2, 4k^2+1, 2k^2, k^2+1} and "
          "Taylor coefficients T_k^(j)(1) >= 0")
    bad = 0
    for k in range(1, KMAX + 1):
        co = cheb_coeffs(k)
        # Taylor coefficients at 1: T_k(1+s) = sum_j c_j s^j
        tay = [sum(Fr(co[i]) * comb(i, j) for i in range(j, len(co))) for j in range(k + 1)]
        assert tay[0] == 1 and tay[1] == k * k, (k, tay[:2])
        if min(tay) < 0:
            bad += 1
        for W in (4 * k * k, 4 * k * k + 1, 2 * k * k, k * k + 1):
            s = Fr(2, W)
            f = T(k, 1 + s) - T(k, 1 - s)
            if f < Fr(4 * k * k, W):
                bad += 1
        # at the boundary W = N - 2 = 4k^2 the proof needs f >= 1; at W slightly larger the claim is not needed
        assert T(k, 1 + Fr(2, 4 * k * k)) - T(k, 1 - Fr(2, 4 * k * k)) >= 1
    print(f"   k <= {KMAX}: violations = {bad}  ->", "PASS" if bad == 0 else "FAIL")
    print(" (ii) large-gap case: 1 + 8/(1-cos(pi/2k)) > 4k^2+2 for all k (uses 1-cos x <= x^2/2):")
    worst = min((1 + 8 / (1 - cos(pi / (2 * k)))) - (4 * k * k + 2) for k in range(1, 2000))
    print(f"   min over k < 2000 of [Theorem C gap-4 bound - (4k^2+2)] = {worst:.3f} (> 0) ->",
          "PASS" if worst > 0 else "FAIL")
    print(" (iii) table: Theorem C (q=3, gap 2) | C+ | real relaxation R_3(k) (e493 feasible) | true M_3(k)")
    for k in range(1, 6):
        c = 1 + 4 / (1 - cos(pi / (2 * k)))
        print(f"   k={k}: Thm C > {c:7.2f} (so >= {int(c) + 1}) | C+ >= {4 * k * k + 3} | R_3 <= {R3[k]} | M_3 = "
              f"{M3.get(k, '?')}")
    print(" (iv) statement and proof chain on the exact minimal pairs:")
    for k, (X, Y) in MIN_PAIRS.items():
        assert is_pair(X, Y, k)
        t = len(X) - 1
        N = max(X[-1], Y[-1])
        assert N >= 4 * k * k + 3
        if abs(X[-1] - Y[-1]) == 2:
            Wd = N - 2
            P = lambda x: T(k, 1 + Fr(2 * (x - (N - 1)), Wd))
            top = abs(P(X[-1]) - P(Y[-1])) * 3 ** t
            rest = sum(3 ** i * abs(P(X[i]) - P(Y[i])) for i in range(t))
            supp_ok = all(1 <= z <= N - 1 for z in X[:-1] + Y[:-1])
            # the identity (star): top and rest balance exactly
            star = sum(3 ** i * ((-1) ** X[i] * P(X[i]) - (-1) ** Y[i] * P(Y[i])) for i in range(t + 1))
            print(f"   k={k}: N={N} >= {4 * k * k + 3}; |d_t|*3^t = {float(top):.4g} <= rest {float(rest):.4g} "
                  f"<= 3^t-1 = {3 ** t - 1}; star = {star}; rest points in [1,N-1]: {supp_ok}; "
                  f"f_k(N-2) = {float(top / 3 ** t):.4f} < 1")
            assert star == 0 and supp_ok and rest <= 3 ** t - 1 and top <= rest
    # Proposition 2.2 (k = 1, N = 7, top x_t = 7, y_t = 5): class spreads of the lower levels
    ev = max(x - y for x in range(2, 7, 2) for y in range(2, 5, 2))
    od = max(y - x for x in range(1, 6, 2) for y in range(1, 4, 2))
    fr = max(abs(x - y) for x in range(1, 7) for y in range(1, 5))
    print(f" (iv') Prop 2.2: max eps*delta on even levels = {ev} (claim 4), odd levels = {od} (claim 2); "
          f"without the tie {fr} (> 4); needed 2*3^t > 4*(3^t-1)/2:", "PASS" if (ev, od) == (4, 2) else "FAIL")
    print(" (v) wrong variant of the statement (must fail): 'N >= 4k^2+5' fails at k = 1 (M_3(1) = 8):",
          "PASS" if M3[1] < 4 + 5 else "FAIL")
    print("     wrong variant of the key hypothesis (rest may reach the top point, support [1, N]): see "
          "`lp K 1 ... par_full`, feasible already at N = 16, 32, 54 (k = 2, 3, 4) < 4k^2+3.")
    print("     sharpness of the method: `lpcert K` (feasible relaxed measure at N = 4k^2+3).")


# ----------------------------------------------------------------------------------------------- (2) top-H LP

def _rest_lp(K, target, xmax, ymax, N, mode, box):
    from scipy.optimize import linprog
    zs_x = np.arange(1, xmax + 1)
    zs_y = np.arange(1, ymax + 1)
    nx, ny = len(zs_x), len(zs_y)
    sc = np.array([comb(N, j) for j in range(K + 1)], float)
    if mode == 'free':
        Bx = np.array([[comb(int(z), j) / sc[j] for z in zs_x] for j in range(K + 1)])
        By = np.array([[comb(int(z), j) / sc[j] for z in zs_y] for j in range(K + 1)])
        A = np.hstack([Bx, -Bx, -By, By, np.zeros((K + 1, 1))])
        c = np.zeros(2 * nx + 2 * ny + 1)
        c[-1] = 1
        Aub = np.zeros((2, 2 * nx + 2 * ny + 1))
        Aub[0, :2 * nx] = 1
        Aub[0, -1] = -1
        Aub[1, 2 * nx:2 * nx + 2 * ny] = 1
        Aub[1, -1] = -1
        ub = [(0, box)] * (2 * nx + 2 * ny) + [(0, None)]
        res = linprog(c, A_ub=Aub, b_ub=[0, 0], A_eq=A, b_eq=target / sc, bounds=ub, method='highs')
        return (res.fun, None) if res.status == 0 else (np.inf, None)
    Ax = np.array([[(-1) ** int(z) * comb(int(z), j) / sc[j] for z in zs_x] for j in range(K + 1)])
    Ay = np.array([[-(-1) ** int(z) * comb(int(z), j) / sc[j] for z in zs_y] for j in range(K + 1)])
    A = np.vstack([np.hstack([Ax, Ay]), np.concatenate([np.ones(nx), -np.ones(ny)])])
    b = np.concatenate([target / sc, [0.0]])
    c = np.concatenate([np.ones(nx), np.zeros(ny)])
    res = linprog(c, A_eq=A, b_eq=b, bounds=(0, box), method='highs')
    if res.status != 0:
        return np.inf, None
    return res.fun, (zs_x, zs_y, res.x[:nx], res.x[nx:])


def _mom(K, z):
    return np.array([comb(int(z), j) for j in range(K + 1)], float)


def lp_scan(K, H, NLO, NHI, mode='par', box=False, full=False, verbose=True):
    """least N in [NLO, NHI] at which the top-H LP relaxation is feasible.  full=True: control where the rest may
    use the whole [1, N] (no letter gap below the top points)."""
    corC = lambda N: (N - 1) * (1 - cos(pi / (2 * K))) / 2
    cap = 0.5 * 3.0 ** (-(H - 1))
    bx = 3.0 ** (-H) if box else None
    for N in range(NLO, NHI + 1):
        tops = []
        for dl in range(2, N, 2):
            if dl >= corC(N):
                break
            tops += [((N,), (N - dl,)), ((N - dl,), (N,))]
        confs = tops
        for _ in range(1, H):
            confs = [(xs + (a,), ys + (b,)) for xs, ys in confs for a in range(1, xs[-1]) for b in range(1, ys[-1])
                     if a != b and (a - b) % 2 == 0]
        feas = None
        for xs, ys in confs:
            target = np.zeros(K + 1)
            for l, (a, b) in enumerate(zip(xs, ys)):
                target -= 3.0 ** (-l) * (-1) ** a * (_mom(K, a) - _mom(K, b))
            xm, ym = (N, N) if full else (xs[-1] - 1, ys[-1] - 1)
            s, _ = _rest_lp(K, target, xm, ym, N, mode, bx)
            if s < cap - 1e-12:
                feas = (xs, ys, round(s / cap, 6))
                break
        if feas is None and H >= 2:   # a tie at level t-1: rest weights <= 3^-2, below the tie point
            for xs, ys in tops:
                target = -((-1) ** xs[0]) * (_mom(K, xs[0]) - _mom(K, ys[0]))
                s, _ = _rest_lp(K, target, xs[0] - 1, ys[0] - 1, N, mode, bx)
                if s < 0.5 / 3 - 1e-12:
                    feas = ('tie', xs, ys)
        if verbose:
            print(f"   k={K} H={H} mode={mode}{' box' if box else ''}{' full-support' if full else ''} N={N}: "
                  f"{'FEASIBLE ' + str(feas) if feas else 'infeasible'}", flush=True)
        if feas:
            return N, feas
    return None, None


def lpcert(K):
    """exact rational certificate: a parity-signed rest measure (masses <= 1/3 per point, each side total < 1/2,
    x-rest in [1, N-1], y-rest in [1, N-3]) cancelling the top dipole (N, N-2) on all polynomials of degree <= K,
    at N = 4K^2 + 3.  Returns True if certified."""
    N = 4 * K * K + 3
    for xs, ys in (((N,), (N - 2,)), ((N - 2,), (N,))):
        target = -((-1) ** xs[0]) * (_mom(K, xs[0]) - _mom(K, ys[0]))
        s, sol = _rest_lp(K, target, xs[0] - 1, ys[0] - 1, N, 'par', 1 / 3)
        if sol is None or s >= 0.5:
            continue
        zx, zy, p, n = sol
        # exact rational solve on the support: unknowns = masses on support points
        supp = [('x', int(z)) for z, v in zip(zx, p) if v > 1e-10] + [('y', int(z)) for z, v in zip(zy, n) if v > 1e-10]
        rows = []
        for j in range(K + 1):
            rows.append([Fr((-1) ** z * comb(z, j)) * (1 if side == 'x' else -1) for side, z in supp])
        rows.append([Fr(1 if side == 'x' else -1) for side, z in supp])
        rhs = [Fr(-((-1) ** xs[0]) * (comb(xs[0], j) - comb(ys[0], j))) for j in range(K + 1)] + [Fr(0)]
        guess = [float(p[list(zx).index(z)] if sd == 'x' else n[list(zy).index(z)]) for sd, z in supp]
        # masses at the box bound 1/3 are fixed exactly at 1/3 (moved to the right-hand side)
        fixed = [i for i, v in enumerate(guess) if abs(v - 1 / 3) < 1e-9]
        keep = [i for i in range(len(supp)) if i not in fixed]
        rows2 = [[r[i] for i in keep] for r in rows]
        rhs2 = [b - sum(r[i] * Fr(1, 3) for i in fixed) for r, b in zip(rows, rhs)]
        part = _exact_solve(rows2, rhs2, [guess[i] for i in keep])
        sol_ex = None
        if part is not None:
            sol_ex = [None] * len(supp)
            for i in fixed:
                sol_ex[i] = Fr(1, 3)
            for i, v in zip(keep, part):
                sol_ex[i] = v
        if sol_ex is None:
            continue
        tot = sum(v for (sd, z), v in zip(supp, sol_ex) if sd == 'x')
        ok = all(v >= 0 and v <= Fr(1, 3) for v in sol_ex) and tot < Fr(1, 2)
        # re-check every moment exactly
        for j in range(K + 1):
            m = sum(v * (-1) ** z * comb(z, j) * (1 if sd == 'x' else -1) for (sd, z), v in zip(supp, sol_ex))
            m += (-1) ** xs[0] * (comb(xs[0], j) - comb(ys[0], j))
            ok = ok and m == 0
        ok = ok and all((z <= xs[0] - 1) if sd == 'x' else (z <= ys[0] - 1) for sd, z in supp)
        print(f"   k={K}, N={N}, top x_t={xs[0]}, y_t={ys[0]}: exact certificate {'VALID' if ok else 'INVALID'}; "
              f"side total = {tot} = {float(tot):.6f} (< 1/2); support {len(supp)} points: "
              f"{[(sd, z, str(v)) for (sd, z), v in zip(supp, sol_ex)]}")
        if ok:
            return True
    print(f"   k={K}: no exact certificate found")
    return False


def _exact_solve(rows, rhs, guess):
    """solve rows * v = rhs exactly; if underdetermined, fix the free variables at rationalized guesses."""
    m, n = len(rows), len(rows[0])
    A = [r[:] + [b] for r, b in zip(rows, rhs)]
    piv = []
    r = 0
    for c in range(n):
        pr = next((i for i in range(r, m) if A[i][c] != 0), None)
        if pr is None:
            continue
        A[r], A[pr] = A[pr], A[r]
        inv = 1 / A[r][c]
        A[r] = [v * inv for v in A[r]]
        for i in range(m):
            if i != r and A[i][c] != 0:
                f = A[i][c]
                A[i] = [a - f * b for a, b in zip(A[i], A[r])]
        piv.append(c)
        r += 1
        if r == m:
            break
    if any(all(v == 0 for v in A[i][:n]) and A[i][n] != 0 for i in range(m)):
        return None
    free = [c for c in range(n) if c not in piv]
    x = [None] * n
    for c in free:
        x[c] = Fr(guess[c]).limit_denominator(10 ** 6)
    for i, c in enumerate(piv):
        x[c] = A[i][n] - sum(A[i][f] * x[f] for f in free)
    return x


# ----------------------------------------------------------------------------------------------- (3) k = 2 carries

def lp_value(g, ee, q=3):
    """closed-form LP: min sum Delta_r s.t. sum_r q^r g_r Delta_r = 0, Delta_r >= 1 + |e_{r+1}-e_r|.
    Returns the span 1 + |e_0| + sum Delta + |e_t| (exact Fraction) or None if infeasible."""
    t = len(g)
    lo = [1 + abs(ee[r + 1] - ee[r]) for r in range(t)]
    w = [q ** r * g[r] for r in range(t)]
    S0 = sum(wr * l for wr, l in zip(w, lo))
    if S0 == 0:
        extra = 0
    else:
        cand = [abs(wr) for wr in w if wr * S0 < 0]
        if not cand:
            return None
        extra = abs(S0) / max(cand)
    return 1 + abs(ee[0]) + sum(lo) + extra + abs(ee[t])


def carry2(TARGET=20, q=3, half=False, verbose=True):
    """exhaustive: all integer carry sequences g_0..g_{t-1} (g_0 >= 1, g_{t-1} != 0, g_{-1}=g_t=0), all free signs
    of e_i = +-(q g_i - g_{i-1}), e_0 = q g_0; least LP span.  A priori box for span N < TARGET:
    |g_r| < (N-1)/(2(q-1)) (mq2 Lemma 1 consequences) and t <= N - 1 - 2*max|e|.
    half=True: WRONG VARIANT, carries in (1/2)Z (not a valid rule)."""
    Nmax = TARGET  # we search spans < TARGET (strictly) and report the minimum found (or >= TARGET)
    gmax = Fr(Nmax - 1, 2 * (q - 1))
    step = Fr(1, 2) if half else Fr(1)
    vals = [Fr(0)]   # intermediate carries may vanish (g_0 > 0 and g_{t-1} != 0 are enforced below)
    v = step
    while v < gmax:
        vals += [v, -v]
        v += step
    vals.sort(key=abs)
    best = [Fr(10 ** 9), None]
    nodes = [0]

    def dfs(g, ee):
        nodes[0] += 1
        # lower bound for any completion: 1 + |e_0| + sum lo so far + (>=1 more level) + return |e_R| to 0
        lo_sum = sum(1 + abs(ee[r + 1] - ee[r]) for r in range(len(ee) - 1))
        lb = 1 + abs(ee[0]) + lo_sum + 1 + abs(ee[-1])
        if lb >= min(best[0], Nmax):
            return
        # try closing: g_t = 0 -> e_t = +- g_{t-1}
        last = g[-1]
        for s in ((1, -1) if last != 0 else ()):
            val = lp_value(g, ee + [s * (-last)], q)
            if val is not None and val < best[0]:
                best[0], best[1] = val, (tuple(g), tuple(ee + [s * (-last)]))
        for gn in vals:
            d = q * gn - last
            for s in ((1, -1) if d != 0 else (1,)):
                dfs(g + [gn], ee + [s * d])

    for g0 in vals:
        if g0 > 0:
            dfs([g0], [q * g0])
    if verbose:
        print(f"   q={q} {'HALF-INTEGER carries (wrong variant)' if half else 'integer carries'}: search spans < "
              f"{Nmax}; nodes {nodes[0]}; least LP span found = {best[0]} = {float(best[0]):.4f} at g, e = {best[1]}")
    return best


# ----------------------------------------------------------------------------------------------- (4) ladder

def relax(K, LMIN, LMAX, STARTS, MODE, seed=1, Q=3.0):
    from scipy.optimize import minimize
    rng = np.random.default_rng(seed)

    def binom(x, j):
        r = np.ones_like(x)
        for tt in range(j):
            r = r * (x - tt) / (tt + 1)
        return r

    def solve(L, eps, sgn, x0):
        lo = np.ones(L)
        if MODE in ('P', 'PS'):
            for i in range(1, L):
                lo[i] = 2.0 if eps[i] == eps[i - 1] else 1.0

        def unpack(x):
            a = np.concatenate([[1.0], x[1:L]])
            b = np.concatenate([[x[0]], x[L:2 * L - 1]])
            return np.cumsum(a), np.cumsum(b), x[-1]
        Wt = Q ** np.arange(L) * eps

        def eqs(x):
            S, Sp, _ = unpack(x)
            scale = max(S[-1], Sp[-1], 1.0)
            return np.array([np.dot(Wt, binom(S, j) - binom(Sp, j)) / (Q ** (L - 1) * scale ** j)
                             for j in range(1, K + 1)])
        cons = [{'type': 'eq', 'fun': eqs},
                {'type': 'ineq', 'fun': lambda x: sgn * (unpack(x)[0][-1] - unpack(x)[1][-1]) - 2},
                {'type': 'ineq', 'fun': lambda x: x[-1] - unpack(x)[0][-1]},
                {'type': 'ineq', 'fun': lambda x: x[-1] - unpack(x)[1][-1]}]
        if MODE in ('P', 'PS'):
            cons.append({'type': 'ineq', 'fun': lambda x: (unpack(x)[0] - unpack(x)[1]) ** 2 - 4})
        if MODE == 'PS':
            def sep(x):
                S, Sp, _ = unpack(x)
                out = [(S[i] - Sp[j]) ** 2 - 1 for i in range(L) for j in range(L) if i != j and eps[i] != eps[j]]
                return np.array(out) if out else np.array([1.0])
            cons.append({'type': 'ineq', 'fun': sep})
        bnds = [(3, None)] + [(lo[i], None) for i in range(1, L)] * 2 + [(0, None)]
        r = minimize(lambda x: x[-1], x0, method='SLSQP', constraints=cons, bounds=bnds,
                     options={'maxiter': 800, 'ftol': 1e-12})
        if not r.success or np.max(np.abs(eqs(r.x))) > 1e-9:
            return None
        if min(np.min(np.atleast_1d(c['fun'](r.x))) for c in cons[1:]) < -1e-7:
            return None
        S, Sp, _ = unpack(r.x)
        return max(S[-1], Sp[-1]), S, Sp

    best = (np.inf,)
    for L in range(LMIN, LMAX + 1):
        bestL = (np.inf,)
        for eps in itertools.product([1, -1], repeat=L):
            if eps[0] != 1:
                continue
            for sgn in (1, -1):
                for _ in range(STARTS):
                    scale = Q ** rng.uniform(0.5, K + 1)
                    x0 = np.concatenate([[3 + scale * rng.random()], 2 + scale * rng.random(2 * L - 2), [0]])
                    x0[-1] = max(np.cumsum(np.concatenate([[1], x0[1:L]]))[-1],
                                 np.cumsum(np.concatenate([[x0[0]], x0[L:2 * L - 1]]))[-1])
                    out = solve(L, np.array(eps, float), sgn, x0)
                    if out and out[0] < bestL[0]:
                        bestL = (out[0], L, eps, out[1], out[2])
        print(f"   k={K} mode={MODE} L={L}: {bestL[0]:.4f} eps={bestL[2] if len(bestL) > 1 else None}", flush=True)
        if len(bestL) > 1:
            print("      x=", np.round(bestL[3], 3), " y=", np.round(bestL[4], 3), flush=True)
        if bestL[0] < best[0]:
            best = bestL
    print(f"   BEST k={K} mode={MODE}: {best[0]:.4f}")
    return best


# ----------------------------------------------------------------------------------------------- (5) integer DFS

def intdfs(K, S, mode):
    """exact bottom-up DFS over integer pairs with EVEN gaps (x_i = y_i mod 2), span <= S, order K.
    mode 'free': signs eps_i free (NOT tied to parity) -- the 'integer, even gaps, free signs' relaxation;
    mode 'tied': eps_i = (-1)^{x_i} (the true problem; control: 8, 21, 63).  Carries mod 3 level by level
    (drafts_m34 (R1)), ties allowed at levels >= 1, stop at closure, normalization x_0 = 1 < y_0, eps_0 fixed."""
    sys.setrecursionlimit(100000)
    Cb = [[comb(n, j) for j in range(K + 1)] for n in range(S + 2)]
    best = [S + 1, None]
    nodes = [0]

    def dfs(xp, yp, g, path):
        nodes[0] += 1
        if max(xp, yp) >= best[0]:
            return
        for x in range(xp + 1, best[0]):
            Cx = Cb[x]
            for y in range(yp + 1, best[0]):
                if (x - y) & 1:
                    continue
                epss = ((-1) ** x,) if mode == 'tied' else ((1, -1) if x != y else (1,))
                Cy = Cb[y]
                for e in epss:
                    ng = []
                    for j in range(1, K + 1):
                        v = g[j - 1] + e * (Cx[j] - Cy[j])
                        if v % 3:
                            break
                        ng.append(v // 3)
                    else:
                        if x != y and not any(ng):
                            if max(x, y) < best[0]:
                                best[0], best[1] = max(x, y), path + [(x, y, e)]
                            continue
                        dfs(x, y, ng, path + [(x, y, e)])

    e0 = -1 if mode == 'tied' else 1
    for y0 in range(3, S + 1, 2):
        g = []
        for j in range(1, K + 1):
            v = e0 * (Cb[1][j] - Cb[y0][j])
            if v % 3:
                break
            g.append(v // 3)
        else:
            if any(g):
                dfs(1, y0, g, [(1, y0, e0)])
    if best[1]:
        X = tuple(p[0] for p in best[1])
        Y = tuple(p[1] for p in best[1])
        E = [p[2] for p in best[1]]
        ok = all(sum(3 ** i * E[i] * (comb(X[i], j) - comb(Y[i], j)) for i in range(len(X))) == 0
                 for j in range(K + 1))
        print(f"   k={K} S={S} mode={mode}: least span {best[0]}; nodes {nodes[0]}; x={X} y={Y} eps={E}; "
              f"exact re-check {'OK' if ok else 'FAIL'}")
    else:
        print(f"   k={K} S={S} mode={mode}: no pair of span <= {S}; nodes {nodes[0]}")
    return best


# ----------------------------------------------------------------------------------------------- controls

def controls():
    print("[controls] minimal pairs exact:", all(is_pair(X, Y, k) for k, (X, Y) in MIN_PAIRS.items()))
    print("[controls] wrong pair (swap last y) must fail:", not is_pair((1, 6), (7, 9), 1))
    print("[controls] carry LP on the true k=2 minimal pair g=(1,-1), e=(-3,-4,-1) gives <= 21:",
          lp_value((1, -1), [3, 4, 1]))
    # e493 real point at k=2 (x=(1,2,9.238,17.566), y=(8.488,9.488,18.566,19.566), eps=(1,1,-1,1)): real carries
    x = np.array([1, 2, 9.238, 17.566])
    y = np.array([8.488, 9.488, 18.566, 19.566])
    eps = np.array([1, 1, -1, 1])
    e = (x - y) / 2
    d = eps * e
    G = np.cumsum(3.0 ** np.arange(4) * d)
    g = [G[r] / 3 ** (r + 1) for r in range(3)]
    ee = [abs(e[0])] + list(np.sign(e[0]) * e[1:])
    # closed-form LP with real carries (the LP value is <= the real span; only the inequality is checked)
    t = 3
    lo = [1 + abs(ee[r + 1] - ee[r]) for r in range(t)]
    w = [3 ** r * g[r] for r in range(t)]
    S0 = sum(a * b for a, b in zip(w, lo))
    cand = [abs(a) for a in w if a * S0 < 0]
    val = 1 + abs(ee[0]) + sum(lo) + (abs(S0) / max(cand) if cand else 0) + abs(ee[t])
    print(f"[controls] e493 real point: real carries g = {np.round(g, 4)}; closed-form LP value {val:.4f} <= 19.567:",
          val <= 19.5667 + 1e-3)


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'controls'
    a = sys.argv[2:]
    if cmd == 'cplus':
        cplus(int(a[0]) if a else 40)
    elif cmd == 'lp':
        mode = a[4] if len(a) > 4 else 'par'
        lp_scan(int(a[0]), int(a[1]), int(a[2]), int(a[3]), mode='free' if mode == 'free' else 'par',
                box=('box' in a), full=(mode == 'par_full'))
    elif cmd == 'lpcert':
        lpcert(int(a[0]))
    elif cmd == 'carry2':
        carry2(20)
        carry2(20, half=True)
    elif cmd == 'relax':
        relax(int(a[0]), int(a[1]), int(a[2]), int(a[3]), a[4], int(a[5]) if len(a) > 5 else 1)
    elif cmd == 'intdfs':
        intdfs(int(a[0]), int(a[1]), a[2])
    elif cmd == 'controls':
        controls()
    else:
        print(__doc__)
