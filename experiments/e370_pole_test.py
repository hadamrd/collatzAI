"""e370: CONJ Pole_theta (topos_view.md 6.3): is Q_infty(g) * (3 pi)^{-v3(g+1)} bounded uniformly in g?

Lower bound (PROVED, parity law): Q_s(g) = (3 pi)^s on the shell v3(g+1) = s (BetJet / e361 with j = 0), so
W(g) := sup_N Q_N(g) / (3 pi)^{v3(g+1)} >= 1 everywhere.  The conjecture is the matching upper bound for theta above
the largest overlap-root threshold (it fails below: E1 is in B for theta <= 0.511, LEAN).
Check: for shells s, the u maximizing the nearby fiber R_6(u) (e361 law, exact) and random u, compute Q_k(-1 + 3^s u)
exactly for k <= N (one pass at modulus 3^N, then marginals), print W_k = Q_k / (3 pi)^s and its last increments.
Control: Q_s / (3 pi)^s must equal 1 exactly (parity law); Q_{2s} / (3 pi)^s must equal R_s(u) when s <= 6.
Usage: python e370_pole_test.py THETA N s1 [s2 ...] [--nrand 4] [--L 30]
"""
import sys
import numpy as np

args = [a for a in sys.argv[1:] if not a.startswith('--')]
th, N = float(args[0]), int(args[1]); shells = [int(x) for x in args[2:]]
NR = int(sys.argv[sys.argv.index('--nrand') + 1]) if '--nrand' in sys.argv else 4
L = int(sys.argv[sys.argv.index('--L') + 1]) if '--L' in sys.argv else 30
sys.argv = ['e361', str(th), '1', str(L)]
src = open('e361_nearby_fiber.py').read().split('print(f"theta=')[0]
exec(src)                                     # pw, pi, Q_direct, law_A, law_Z, R  (letters <= L, renormalized)
tp = 3 * pi


def Q_levels(g, N):
    M = 3 ** N; gi = pow(g % M, -1, M); lw = np.zeros(M); lw[0] = 1.0; y = np.arange(M)
    for _ in range(N):
        new = np.zeros(M)
        for a in range(1, L + 1):
            new += np.bincount((pow(gi, a, M) * (1 + 3 * y)) % M, weights=pw[a - 1] * lw, minlength=M)
        lw = new
    out = []
    for k in range(1, N + 1):
        m = np.bincount(np.arange(M) % 3 ** k, weights=lw, minlength=3 ** k); out.append(3 ** k * float(m @ m))
    return out


R6 = R(6); units = [u for u in range(3 ** 6) if u % 3]
top = sorted(units, key=lambda u: -R6[u])[:3]
rng = np.random.default_rng(370)
print(f"theta={th} 3pi={tp:.5f} letters<={L}; top R_6 directions {top} (R_6 = {[round(R6[u], 4) for u in top]})", flush=True)
for s in shells:
    us = [(u, 'top') for u in top] + [(int(u), 'rand') for u in rng.choice(units, NR, replace=False)]
    for u, tag in us:
        g = -1 + 3 ** s * u; q = Q_levels(g, N); W = [x / tp ** s for x in q]
        ctrl = abs(W[s - 1] - 1)
        c2 = abs(W[2 * s - 1] - R(s)[u % 3 ** s]) if 2 * s <= N and s <= 6 else float('nan')
        inc = [W[k] - W[k - 1] for k in range(N - 3, N)]
        print(f"  s={s} u={u:4d} ({tag}): W_k k={N - 3}..{N}: " + " ".join(f"{w:.4f}" for w in W[N - 4:]) +
              f"  incr {' '.join(f'{d:.4f}' for d in inc)}  | ctrl |W_s-1|={ctrl:.1e} |W_2s-R_s|={c2:.1e}", flush=True)
