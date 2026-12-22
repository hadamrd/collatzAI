"""e355: blow-up at g = -1. Near -1 the measures mu_g are projections of ONE two-dimensional measure.

Claim (PROVED by first-order expansion, checked here exactly): for g = -1 + 3^s u and levels N = s + j with j <= s,
    Y_g = A + 3^s u B  (mod 3^N),
where (A, B) is the random pair  A = (-1)^a (1 + 3A'),  B = (-1)^a (a (1 + 3A') + 3B')  (a = first letter, primes = tail),
i.e. A = Y_{-1} and B = dY_g/dg at g = -1 (up to sign conventions).  Hence Q_N(g) = Q_N(pi_u nu) with nu = law(A, B)
and pi_u(a, b) = a + 3^s u b.  This is the 3-adic analogue of a Marstrand/Kaufman projection family.
Check: Q_N(g) computed directly from Y_g = g^{-a}(1 + 3Y') against the projection formula, for every u mod 3^j.
Wrong variant (must fail): dropping the derivative term (B := 0), i.e. pretending g = -1.
Also prints the shell average E_u Q_{s+j} (Kaufman energy) for j = 1..s.
Usage: python e355_blowup_projection.py THETA S [A_letters]
"""
import sys
import numpy as np

th = float(sys.argv[1]); s = int(sys.argv[2]); L = int(sys.argv[3]) if len(sys.argv) > 3 else 30
pw = np.array([(1 - th) * th ** (a - 1) for a in range(1, L + 1)]); pw /= pw.sum()   # letters 1..L, renormalized


def law_AB(N, j):
    MA, MB = 3 ** N, 3 ** j
    lw = np.zeros(MA * MB); lw[0] = 1.0
    idx = np.arange(MA * MB); Ap = idx % MA; Bp = idx // MA
    for _ in range(N):
        new = np.zeros_like(lw)
        for a in range(1, L + 1):
            sg = -1 if a % 2 else 1
            A = (sg * (1 + 3 * Ap)) % MA
            B = (sg * (a * (1 + 3 * Ap) + 3 * Bp)) % MB
            new += np.bincount(A + MA * B, weights=pw[a - 1] * lw, minlength=MA * MB)
        lw = new
    return lw


def Q_direct(g, N):
    M = 3 ** N; gi = pow(g % M, -1, M); lw = np.zeros(M); lw[0] = 1.0; y = np.arange(M)
    for _ in range(N):
        new = np.zeros(M)
        for a in range(1, L + 1):
            new += np.bincount((pow(gi, a, M) * (1 + 3 * y)) % M, weights=pw[a - 1] * lw, minlength=M)
        lw = new
    return M * float(np.dot(lw, lw))


def Q_proj(lw, N, j, u, drop=False):
    MA, MB = 3 ** N, 3 ** j; idx = np.arange(MA * MB); A = idx % MA; B = idx // MA
    x = (A + (0 if drop else 3 ** s * u) * B) % MA
    m = np.bincount(x, weights=lw, minlength=MA)
    return MA * float(np.dot(m, m))


worst = 0.0; worst_wrong = 0.0
for j in range(1, s + 1):
    N = s + j; lw = law_AB(N, j); qs = []
    for u in range(3 ** j):
        qd = Q_direct(-1 + 3 ** s * u, N); qp = Q_proj(lw, N, j, u); qw = Q_proj(lw, N, j, u, drop=True)
        worst = max(worst, abs(qd - qp) / qd); worst_wrong = max(worst_wrong, abs(qd - qw) / qd); qs.append(qd)
    qs = np.array(qs); unit = np.array([u % 3 != 0 for u in range(3 ** j)])
    print(f"theta={th} s={s} j={j} N={N}: E_u Q_N over shell exactly s = {qs[unit].mean():.5f} "
          f"(min {qs[unit].min():.4f}, max {qs[unit].max():.4f}); Q_N(-1) = {Q_direct(-1, N):.4f}", flush=True)
print(f"exactness: max rel |Q_direct - Q_proj| = {worst:.2e} ({'OK' if worst < 1e-10 else 'FAIL'}); "
      f"wrong variant (B dropped): max rel diff {worst_wrong:.2e} ({'fails, good' if worst_wrong > 1e-3 else 'DOES NOT FAIL'})")
