"""e503: computer-assisted no-merge radius for complex conjugates (CONJ 10.3 of e1_theory §10).

Claim (computer-assisted, floats with explicit error budget; not interval arithmetic yet). For every complex s with
|s| <= RMAX (argument given) no two distinct words of equal length and total merge at an algebraic g having s as a
conjugate. Reduction (e1_theory §10.4): a merge gives 1 + G_u = s^d (1 + G_v), d >= 1, where
G = sum_{k>=1} 3^{-k} s^{r_k}, r strictly increasing, r_k >= k (finite). Put rho = |s|/(3 - |s|), so |G| <= rho.
  d >= 3: impossible when (1 - rho) > |s|^3 (1 + rho)  [checked analytically for |s| <= 3/4].
  d = 1, 2 (written for d = 1; d = 2 replaces s by s^2 in the second set): impossible when |1 - s| > rho (1 + |s|)  (disks D(1, rho), D(s, |s| rho) disjoint), else we need a
          separating direction: for w = e^{-i phi},
            H1 = max_{z in Omega} Re(w z) = Re(w) + DPmax(w) + tail,   Omega = {1 + G},
            H2 = max_{z in s Omega} Re(-w z) = Re(-w s) + DPmax(-w s) + |s| tail,
          and H1 + H2 < 0 separates. DPmax(c) = sup over admissible finite sequences of sum_k 3^{-k} Re(c s^{r_k}),
          computed exactly over r_k <= RC, k <= KC (stopping allowed); tail bounds the rest:
          terms with k > KC: sum (R/3)^k;  terms with r > RC: <= R^{RC+1}/2.
Cells. The s-region is covered by polar cells; at the cell centre c the margin must exceed the perturbation bound
  E = delta * [ sum_k 3^{-k} M_k  (for Omega)  +  (1 + rho) + R * sum_k 3^{-k} M_k  (for s Omega) ],
  M_k = max_{r >= k} r R^{r-1},  delta = max |s - c| over the cell,  R = outer radius of the cell.
(|s^r - c^r| <= r delta R^{r-1}; each term moves by at most 3^{-k} M_k, and Re(w .) is 1-Lipschitz.)
Wrong variant: at RMAX slightly above 3/4 near the positive axis the certificate must fail (the (N,1^{L-2},2) family).
Usage: python e503_noMerge_complex.py RMIN RMAX [NR NT [THETA0 THETA1]]
"""
import sys, math, cmath
import numpy as np

RMIN = float(sys.argv[1]); RMAX = float(sys.argv[2])
KC, RC = 40, 80


def dpmax(c, s):
    # best[k][r] = 3^-k Re(c s^r) + max(0, max_{r'>r} best[k+1][r']); stopping allowed; r_k >= k
    pw = s ** np.arange(RC + 1)
    nxt = np.zeros(RC + 2)          # nxt[r] = max(0, max_{r' >= r} best[k+1][r'])
    for k in range(KC, 0, -1):
        cur = np.full(RC + 2, -np.inf)
        cur[k:RC + 1] = (3.0 ** -k) * np.real(c * pw[k:RC + 1]) + nxt[k + 1:RC + 2]
        suf = np.maximum.accumulate(cur[::-1])[::-1]
        nxt = np.maximum(suf, 0.0)
    return nxt[1]


def margin_d(s, d, nphi=96):
    R = abs(s); rho = R / (3 - R); sd = s ** d; Rd = R ** d
    tail = (R / 3) ** (KC + 1) / (1 - R / 3) + R ** (RC + 1) / 2
    disk = abs(1 - sd) - rho * (1 + Rd)
    if disk > 0.05:
        return disk
    best = disk                      # either certificate is valid; take the larger margin
    base = cmath.phase(sd - 1)
    for j in range(nphi):
        phi = base + (j - nphi // 2) * (math.pi / nphi)
        w = cmath.exp(-1j * phi)
        H1 = w.real + dpmax(w, s) + tail
        H2 = (-w * sd).real + dpmax(-w * sd, s) + Rd * tail
        best = max(best, -(H1 + H2))
    return best


def margin(s):
    return min(margin_d(s, 1), margin_d(s, 2)), "d=1,2"


def pert(R):
    Mk = [max(r * R ** (r - 1) for r in range(k, 400)) for k in range(1, KC + 1)]
    S = sum(3.0 ** -(k) * Mk[k - 1] for k in range(1, KC + 1)) + (R / 3) ** KC * 10
    rho = R / (3 - R)
    return max(S + d * R ** (d - 1) * (1 + rho) + R ** d * S for d in (1, 2))


# d >= 3 check (analytic; |G| <= rho): (1 - rho) > R^3 (1 + rho) for R <= 0.75 suffices for all d >= 3
for R in np.linspace(0.0, 0.75, 751):
    rho = R / (3 - R); assert (1 - rho) > R ** 3 * (1 + rho)
print("d>=3 excluded analytically for |s| <= 0.75; d = 1, 2 by disks or DP separation")

NR = int(sys.argv[3]) if len(sys.argv) > 3 else 40
NT = int(sys.argv[4]) if len(sys.argv) > 4 else 60
TH0 = float(sys.argv[5]) if len(sys.argv) > 5 else 0.0
TH1 = float(sys.argv[6]) if len(sys.argv) > 6 else math.pi
# angular range where the disk test can fail: solve conservatively by scanning
radii = np.linspace(RMIN, RMAX, NR + 1)
bad = []; ncell = 0; worst = (1e9, None)
for i in range(NR):
    r0, r1 = radii[i], radii[i + 1]
    thetas = np.linspace(TH0, TH1, NT + 1)
    # refine only where needed: cells where the disk test is not obviously fine
    stack = [(r0, r1, thetas[j], thetas[j + 1], 0) for j in range(NT)]
    while stack:
        a0, a1, t0, t1, depth = stack.pop()
        rc, tc = (a0 + a1) / 2, (t0 + t1) / 2
        c = rc * cmath.exp(1j * tc)
        delta = math.hypot((a1 - a0) / 2, a1 * (t1 - t0) / 2)
        m, how = margin(c)
        E = delta * pert(a1)
        ncell += 1
        if m > E:
            if m - E < worst[0]: worst = (m - E, (rc, tc, how))
            continue
        if depth >= 8:
            bad.append((a0, a1, t0, t1, m, E)); continue
        am, tm = (a0 + a1) / 2, (t0 + t1) / 2
        stack += [(a0, am, t0, tm, depth + 1), (a0, am, tm, t1, depth + 1), (am, a1, t0, tm, depth + 1), (am, a1, tm, t1, depth + 1)]
print(f"|s| in [{RMIN}, {RMAX}], cells checked {ncell}, uncovered {len(bad)}, worst slack {worst[0]:.3e} at {worst[1]}")
for b in bad[:10]:
    print("  uncovered cell r=[%.5f,%.5f] theta=[%.5f,%.5f] margin %.3e pert %.3e" % b)
