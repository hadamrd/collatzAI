"""e367: does the -1 barrier bind at g = 2? Layer ratios of Q_n(2) inside the window (1/2, theta_c), theta_c = 0.500242.

Question (R7a, 2026-12-22): coset ("region") methods cannot reach below theta_c because of the exact collisions at
g = -1 (outline 5b). Is g = 2 itself affected, or only the neighbourhoods of -1?
Observable: Q_n(g) is nondecreasing; delta_k = Q_k - Q_{k-1}, lambda_k = delta_{k+1}/delta_k (product law, LEAN
BetLayerProduct). sup Q < infinity iff sum delta_k < infinity; a limit lambda < 1 means bounded, > 1 unbounded.
Near theta = 1/2 the diagonal rate A2 is within 5e-4 of 1, so Q_n itself cannot separate the two at n <= 17;
lambda_k can (exact float64, e283 log-coordinate recursion, checked there against an independent fold to 1e-12).
Points: g = 2; positive controls E1, D2 (LEAN exceptional points, certified supercritical up to theta = 0.5199 and
0.5063, e295) and B (half-spin point, subcritical control); two random shell-1 units (typical controls).
Reference rates: A2, the -1 renewal rate (outline 5b / e366 review: 1.000111 at 0.5002).
Also: the depth at which the e348 coset containing g = 2 is certified closing (A2 + fU < 1), from the e348 dumps.
Mode R (R9, 2026-12-22): off-diagonal mass R_m = Q_m - A2 Q_{m-1} (lq_3adic 11.5: R_m is the relation-state mass fed
by first separations; Lemma B: no return to the diagonal at g = 2), and the normalized scaling deviation
eps_k/(1 - A2), eps_k = lambda_k(theta)/(A2 lambda_k(1/2)) - 1, for theta approaching 1/2 (uniformity test).
Usage: python e367_g2_window.py K THETA1 THETA2 ...
       python e367_g2_window.py R K THETA1 THETA2 ...      (theta = 1/2 is always included as the reference)
"""
import sys, json, os
import numpy as np
sys.argv, _argv = [sys.argv[0]], sys.argv
import e283_g2_layers as E   # noqa: E402  (module has its CLI under a mode switch)
sys.argv = _argv

PTS = {'g=2': 2, 'E1': 424491824, 'D2': 2433713, 'B': 71316464}
rng = np.random.default_rng(7)
while len(PTS) < 6:
    g = int(rng.integers(0, 3 ** 19))
    g -= (g % 3) - 2
    if g % 9 != 8: PTS[f'rand{len(PTS) - 3}'] = g % 3 ** 19


def region_depth(th):
    f = f"data/e348_th{th}_r9_A40.json"
    if not os.path.exists(f): return None
    d = json.load(open(f)); A2 = 3 * (1 - th) / (1 + th)
    for r in range(2, 10):
        g0 = 2 % 3 ** (r - 1)
        k = f"{r},{g0}"
        if k in d and A2 + d[k][1] < 1: return r, d[k][1]
    return 'open at depth 9'


def mode_R():
    K = int(sys.argv[2]); ths = [float(t) for t in sys.argv[3:]]
    pw, dl = E.tables(K); names = list(PTS); gs = [PTS[n] for n in names]
    Q0 = E.Q_batch(gs, 0.5, K, pw, dl); L0 = E.lams(Q0)
    print("theta = 1/2: R_m = Q_m - Q_{m-1} (A2 = 1), m = K-5..K, and R ratio at m = K")
    for i, n in enumerate(names):
        R = [Q0[i, m] - Q0[i, m - 1] for m in range(K - 5, K + 1)]
        print(f"{n:6s} " + " ".join(f"{x:.6f}" for x in R) + f"   ratio {R[-1] / R[-2]:.6f}")
    for th in ths:
        A2 = 3 * (1 - th) / (1 + th); Q = E.Q_batch(gs, th, K, pw, dl); L = E.lams(Q)
        print(f"theta = {th}: 1-A2 = {1 - A2:.3e}; R_K = Q_K - A2 Q_(K-1); eps_k/(1-A2) for k = K-6..K-1")
        for i, n in enumerate(names):
            e = [(L[i, k] / (A2 * L0[i, k]) - 1) / (1 - A2) for k in range(K - 7, K - 1)]
            print(f"{n:6s} R_K = {Q[i, K] - A2 * Q[i, K - 1]:.6f}   " + " ".join(f"{x:+.4f}" for x in e))


def main():
    if sys.argv[1] == 'R': return mode_R()
    K = int(sys.argv[1]); ths = [float(t) for t in sys.argv[2:]]
    pw, dl = E.tables(K)
    names = list(PTS); gs = [PTS[n] for n in names]
    for th in ths:
        A2 = 3 * (1 - th) / (1 + th)
        Q = E.Q_batch(gs, th, K, pw, dl); L = E.lams(Q)
        print(f"\n=== theta = {th}  A2 = {A2:.6f}  1-A2 = {1 - A2:.2e}  region containing 2: {region_depth(th)}")
        print("point     Q_K          lambda_k for k = K-6 .. K-1                                   gm(last4)  verdict")
        for i, n in enumerate(names):
            lk = L[i, K - 7:K - 1]; gm = float(np.exp(np.mean(np.log(L[i, K - 5:K - 1]))))
            v = 'growing (>1)' if gm > 1 else 'below 1'
            print(f"{n:6s} {Q[i, K]:12.6f}  " + " ".join(f"{x:.6f}" for x in lk) + f"   {gm:.6f}  {v}")


main()
