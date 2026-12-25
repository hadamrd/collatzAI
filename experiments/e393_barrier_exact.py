"""e393: rigorous barrier at g = -1 from an exact truncated return sum: phi_r -> infinity for theta in (1/2, theta_low).

Barrier lemma (outline 5b, PROVED given the -1 chain): tau_r >= A2 tau_{r-1} + sum_l g_l tau_{r-l}, where g_l = 3^l x the
weight of first-return excursions of l digits from the tied state (c, D) = (0, 0), and phi_{r+1} >= 3 tau_r.  If
A2 + sum_l g_l > 1 the Perron root of the renewal exceeds 1 and phi_r -> infinity (tau_2..tau_L > 0 as in 5b).
Any sub-family of excursions gives a valid lower bound (all terms are >= 0).  Here:
  G_low(theta) = sum_{l <= LMAX} g_l restricted to letters <= LC.  Computed in float64 (exact rationals were too slow
  at LMAX = 60) with a PROVEN relative error bound: every quantity is a sum of nonnegative products, so (Higham) the
  computed value has relative error <= gamma_N, N <= LMAX*(3*LC + 2 + NCLASS) (NCLASS = number of (sign, d) letter
  classes = max summands into one state per digit); we use G_low = Ghat * (1 - 10 gamma_N), then exact Fractions.
  The D-range |D| <= LMAX*(LC-1) is never left, so no mass is dropped except letters > LC and lengths > LMAX.
Chain: e237's (c, D) chain; tied self-loop A2 = 3(1-theta)/(1+theta) is exact (all letters).
Certificate (CORRECTION 2026-12-25, fresh review: the monotonicity argument first described here is NOT used, it
fails since |G'| <= 5.5): an adaptive interval grid on [1/2, 0.50024]; on [t, t+h] every letter weight keeps the factor
(1 - h/(1-t)) and A2 decreases, so F >= A2(t+h) + G_low(t) (1 - h/(1-t))^(2 LMAX) - 1, tested in exact Fractions.
Float caveats (review): weights are computed at float(theta) with libm pow (<= 3e-13 relative, inside the x10 slack),
and gradual underflow (absolute ~1e-295) is negligible.
Checks: (i) the l = 3 term against the closed form g_3 of e238 (truncated <= closed form, close for large LC);
(ii) float comparison with e237 (J = 120): G(1) = 6.43e-4 at 1/2; (iii) wrong variant: dropping excursions of length
>= 4 must give a smaller theta (the old theta_3 = 0.50014917).
e237 note: its renewal root uses lambda^-(j+1) for the list index j, i.e. one power too few (g[l-2] is an l-digit
excursion).  This shifts only the printed lambda by O(1e-7); A2 + G(1) and theta_c are unaffected.
Usage: python e393_barrier_exact.py [LC=16] [LMAX=60]
"""
import sys
from fractions import Fraction as F
import numpy as np

LC = int(sys.argv[1]) if len(sys.argv) > 1 else 16
LMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 60


def weights(th):
    th = float(th)
    p = {x: (1 - th) * th ** (x - 1) for x in range(1, LC + 1)}
    w = {}
    for x in range(1, LC + 1):
        for y in range(1, LC + 1):
            if (x - y) % 2:
                continue
            s = 1 if x % 2 == 0 else -1
            key = (s, y - x)
            w[key] = w.get(key, 0.0) + p[x] * p[y]
    return w


def returns(th):
    """g_l (float64) for l = 2..LMAX, letters <= LC; g_l = 3^l * weight of first returns after l digits"""
    w = weights(th)
    DM = LMAX * (LC - 1) + 2; CM = DM // 2 + 2
    nC, nD = 2 * CM + 1, 2 * DM + 1
    W = np.zeros((nC, nD))
    for (s, d), wt in w.items():
        if d != 0:
            W[CM, d + DM] += 3 * wt
    qi = np.arange(nC) - CM
    g = {}
    for l in range(2, LMAX + 1):
        Wq = np.zeros_like(W)
        for Di in range(nD):
            D = Di - DM
            ct = 3 * qi - D
            ok = (ct >= -CM) & (ct <= CM)
            Wq[ok, Di] = W[ct[ok] + CM, Di]
        N = np.zeros_like(W)
        for (s, d), wt in w.items():
            src = Wq if s == 1 else Wq[::-1, :]
            if d >= 0:
                N[:, d:] += 3 * wt * src[:, :nD - d]
            else:
                N[:, :nD + d] += 3 * wt * src[:, -d:]
        assert N[:, :LC].sum() == 0 and N[:, -LC:].sum() == 0, "D range left"
        g[l] = float(N[CM, DM]); N[CM, DM] = 0.0
        W = N
    return g


def G_low(th):
    g = returns(th)
    ncl = len(weights(th))
    Nops = LMAX * (3 * LC + 2 + ncl)
    u = 2.0 ** -53
    gam = Nops * u / (1 - Nops * u)
    Ghat = sum(g.values())            # float sum of nonnegatives, its error is covered by Nops as well
    return F(Ghat) * (1 - 10 * F(gam)), g, gam


def A2(t):
    return 3 * (1 - t) / (1 + t)


def g3_closed(t):
    return 54 * (1 - t) ** 4 / ((1 + t) ** 2 * (1 - t ** 4)) * (t ** 18 / (1 - t ** 16) + t ** 12 / (1 - t ** 12))


def main():
    print(f"e393  letters <= {LC}, excursion lengths <= {LMAX}, float64 with proven error bound, exact sign tests")
    half = F(1, 2)
    G, g, gam = G_low(half)
    print(f"theta=1/2: g_3..g_8 = {[f'{v:.3e}' for v in list(g.values())[1:7]]}, g_LMAX = {g[LMAX]:.2e};  "
          f"G_low = {float(G):.6e} (rounding gamma_N = {gam:.1e}; e237 float, J=120, all letters: 6.43e-4)")
    print(f"  (i) g_3 truncated {g[3]:.9e} vs closed form {float(g3_closed(half)):.9e} (must be <=, close)")
    assert g[3] <= float(g3_closed(half)) * (1 + 1e-12)
    # bisection with exact sign tests
    lo, hi = F(1, 2), F(5003, 10000)
    for _ in range(16):
        mid = (lo + hi) / 2
        mid = F(round(mid * 10 ** 9), 10 ** 9)
        Gm = G_low(mid)[0]
        if A2(mid) + Gm > 1:
            lo = mid
        else:
            hi = mid
        print(f"  theta={float(mid):.9f}: A2+G_low-1 = {float(A2(mid) + Gm - 1):+.3e}", flush=True)
    tt = lo
    Gt = G_low(tt)[0]
    Ft = A2(tt) + Gt - 1
    print(f"certified point theta_t = {tt} = {float(tt):.9f}: F = {float(Ft):+.3e} (exact sign {'> 0' if Ft > 0 else '<= 0'})")
    # interval certificate on [1/2, theta_star] by an adaptive grid (the crude derivative bound fails: |G'| <= 5.5).
    # For theta in [t_i, t_i + h]: A2 is decreasing, and each letter weight p_x(theta) >= p_x(t_i) (1 - h/(1 - t_i)), so each
    # path (2 letters per digit, <= LMAX digits) keeps a factor >= (1 - h/(1 - t_i))^(2 LMAX).  Hence
    #   F(theta) >= A2(t_i + h) + G_low(t_i) (1 - h/(1 - t_i))^(2 LMAX) - 1,
    # which is checked exactly.  Step h_i = F(t_i)/3, stopping at theta_star.
    theta_star = F(50024, 100000)
    t = half; steps = 0; ok = True
    while t < theta_star:
        Gi = G_low(t)[0]; Fi = A2(t) + Gi - 1
        h = min(Fi / 3, theta_star - t)
        h = F(int(h * 10 ** 12), 10 ** 12)
        lower = A2(t + h) + Gi * (1 - h / (1 - t)) ** (2 * LMAX) - 1
        steps += 1
        print(f"  grid step {steps}: t = {float(t):.9f}, F(t) = {float(Fi):+.3e}, h = {float(h):.2e}, "
              f"interval lower bound {float(lower):+.3e}", flush=True)
        if lower <= 0 or h <= 0:
            ok = False; break
        t = t + h
    print(f"=> PROVED (given the barrier lemma of outline 5b): phi_r -> infinity for every theta in (1/2, {float(theta_star)}]"
          if ok else "=> interval certificate FAILED")
    # wrong variant
    g3only = lambda t: A2(t) + F(returns(t)[3]) - 1
    q = F(5002, 10000)
    print(f"(iii) wrong variant (length-3 returns only) at theta=0.5002: {float(g3only(q)):+.3e} (must be < 0: "
          f"the length-3 family alone stops at theta_3 = 0.50014917)")


if __name__ == '__main__':
    main()
