"""Exp 74: validate the Stage 1 Lean statements on the actual (Tao) law, and Stage 1c numerics.
(1) branch_sum (PhaseEdgesQ.lean): sum over valid x < 3^(n+1) of f((2^a x mod 3^(n+1)) / 3) = sum_{y < 3^n} f(y),
    random integer f, n <= 7, a <= 24 (exact integers).  Non-vacuity: multiplier 3 instead of 2^a breaks it.
(2) renyi_min_bound / renyi_words (PhaseEdgesRenyi.lean) on Tao's law with letters truncated at a <= AMAX:
    K * m^s <= (sum_a P(a)^s)^N.  Report the implied bound on min/mean = m*K:  (K^(s-1) Z_s^N)^(1/s), best s,
    next to the true min/mean.  Non-vacuity: at theta = 1/2 the best bound is >= 1 (no thinness claim).
(3) Shannon point theta_1 (H = log 3) and A_q table.
(4) Stage 1c: S_n and OFF_n = S_n - A S_(n-1) at theta = 1/2 up to NC (default 15).
Usage: python e74_stage1_validate.py [NC]"""
import sys
import random
import numpy as np

NC = int(sys.argv[1]) if len(sys.argv) > 1 else 15
random.seed(74)

# (1)
bad = 0; nv_bad = 0
for n in range(0, 8):
    M = 3 ** (n + 1)
    f = [random.randint(-50, 50) for _ in range(3 ** n)]
    rhs = sum(f)
    for a in range(0, 25):
        lhs = sum(f[(pow(2, a) * x % M) // 3] for x in range(M) if (pow(2, a) * x % M) % 3 == 1)
        bad += lhs != rhs
    lhs3 = sum(f[(3 * x % M) // 3] for x in range(M) if (3 * x % M) % 3 == 1)
    nv_bad += lhs3 != rhs
print(f"(1) branch_sum mismatches: {bad} of {8 * 25};  multiplier-3 control mismatches: {nv_bad} of 8 (expect 8 unless f sums to 0)")

AMAX = 60


def law(theta, N):
    P = np.array([(1 - theta) * theta ** (a - 1) for a in range(1, AMAX + 1)]); P /= P.sum()
    d = None; out = []
    for n in range(1, N + 1):
        M = 3 ** n; y = np.arange(M, dtype=np.int64); new = np.zeros(M)
        for a in range(1, AMAX + 1):
            t = (pow(2, a, 3 * M) * y - 1) % (3 * M)
            ok = t % 3 == 0
            new[ok] += P[a - 1] * (d[(t[ok] // 3) % (M // 3)] if n > 1 else 1.0)
        d = new; out.append(new.copy())
    return P, out


def renyi(theta, q):
    a = np.arange(1, 600); P = (1 - theta) * theta ** (a - 1)
    return float(-(P * np.log(P)).sum()) if abs(q - 1) < 1e-12 else float(np.log((P ** q).sum()) / (1 - q))


# (2)
print("(2) Renyi bound on Tao's law (truncated a <= 60, renormalized):")
for theta in (0.2, 0.3, 0.35, 0.5):
    P, laws = law(theta, 12)
    for N in (6, 9, 12):
        mu = laws[N - 1]; K = 2 * 3 ** (N - 1)
        units = np.arange(3 ** N) % 3 != 0
        m = mu[units].min(); ok = True; best = np.inf; bs = None
        for s in np.linspace(0.05, 1.0, 96):
            Zs = (P ** s).sum()
            lhs = K * m ** s; rhs = Zs ** N
            ok &= lhs <= rhs * (1 + 1e-9)
            bound = (K ** (s - 1) * rhs) ** (1 / s)          # bound on min/mean = m*K
            if bound < best:
                best, bs = bound, s
        print(f"   theta={theta}: N={N:2d}  inequality holds for all s: {ok}   true min/mean={m * K:.3e}   "
              f"best Renyi bound={best:.3e} (s={bs:.2f})", flush=True)

# (3)
lo, hi = 0.05, 0.95
for _ in range(80):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if renyi(mid, 1) < np.log(3) else (lo, mid)
print(f"(3) Shannon point theta_1 (H = log 3): {lo:.5f};  A_q at theta=1/2: " +
      ", ".join(f"q={q}: {3 ** (q - 1) * sum(2.0 ** (-a * q) for a in range(1, 200)):.6f}" for q in (1.5, 2, 3, 4)))

# (4)
print(f"(4) Stage 1c at theta = 1/2: S_n, OFF_n = S_n - S_(n-1)  (A_2 = 1)", flush=True)
P = np.array([2.0 ** -a for a in range(1, AMAX + 1)])
d = None; Sprev = None
for n in range(1, NC + 1):
    M = 3 ** n; new = np.zeros(M)
    for a in range(1, AMAX + 1):
        y = np.arange(M, dtype=np.int64)
        t = (pow(2, a, 3 * M) * y - 1) % (3 * M)
        del y
        ok = t % 3 == 0
        new[ok] += P[a - 1] * (d[(t[ok] // 3) % (M // 3)] if n > 1 else 1.0)
        del t, ok
    d = new
    units = np.arange(M) % 3 != 0
    D = d[units] / d[units].mean(); S = float((D ** 2).mean()); del D, units
    print(f"   n={n:2d}  S={S:.6f}" + (f"  OFF={S - Sprev:.6f}" if Sprev else ""), flush=True)
    Sprev = S
