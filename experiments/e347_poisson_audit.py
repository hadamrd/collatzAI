"""e347: statement audit for lean/BetPoisson.lean (QgInf_poisson, parseval_kap, Q_fourier, unlog/ell).

(0) EXACT (integers): unlog(x) = (4^x mod 3^{n+1})//3 satisfies 1+3*unlog = 4^x and is a bijection; 4^ell = g^2;
    unlog(x + c*ell) = T_c(unlog x).  WRONG variant ell+1 must fail.
(0') EXACT: the log shift by N/3 is the raw shift y -> y + N/3 mod N (4^{N/3} = 1 + 3^n mod 3^{n+1}), so raw and
    log coordinates give the same autocorrelation at lags in (N/3)Z.  WRONG: at N/9 the two shifts differ.
(1) law: the recursion (BetDefs.syrg, letters < L) equals direct enumeration of words, exact fractions, n = 2, L = 5.
(2) QgInf_poisson: Q_{n+1} = sum_k W(e(k ell/N)) |F kappa(k)|^2, W = 3(1-t)^2(1+t^2)/|1-t^2 z|^2, and
    parseval sum_k |F kappa|^2 = Q_n.  The infinite alphabet is truncated at t^L < 1e-20.
    WRONG variants (each must fail): radius t in place of t^2; phase ell+1; kappa read in raw y coordinates
    (skipped when 3 ell = 0 mod N, where the tie is forced by (0'));
    prefactor A_2 without the factor 1-t^4.
(3) Q_fourier: arbitrary random weights on [0, L) (P(0) != 0, not normalized).  WRONG variants: no parity
    constraint; no 1/N.
Usage: python e347_poisson_audit.py      (seconds)
"""
from fractions import Fraction as F
from itertools import product
import math
import numpy as np


def law(g, P, n):
    """syrg g len(P) P n as a vector on [0, 3^n)."""
    f = np.ones(1)
    for m in range(n):
        M = 3 ** (m + 1); x = np.arange(M); out = np.zeros(M)
        for a, p in enumerate(P):
            t = pow(g, a, M) * x % M; ok = t % 3 == 1
            out[ok] += p * f[t[ok] // 3]
        f = out
    return f


def coords(g, n):
    N = 3 ** n; M = 3 * N; un = np.empty(N, dtype=np.int64); p = 1; lg = {}
    for j in range(N):
        un[j] = p // 3; lg[p] = j; p = p * 4 % M
    return un, lg[g * g % M]


fail = 0
# (0)
c0 = 0
for g in (2, 5, 8, 26, 80, 101):
    for n in range(0, 7):
        N = 3 ** n; M = 3 * N; un, l = coords(g, n); x = np.arange(N)
        good = sorted(un) == list(range(N)) and pow(4, l, M) == g * g % M
        good &= all((1 + 3 * int(un[j])) % M == pow(4, j, M) for j in range(N))
        for c in range(5):
            T = pow(g, 2 * c, M) * (3 * un + 1) % M // 3
            good &= bool((un[(x + c * l) % N] == T).all())
            if c % N: fail += bool((un[(x + c * (l + 1)) % N] == T).all())
            c0 += 1
        fail += not good
print(f"(0) exact transport: {c0} cases, failures so far {fail}")
# (0')
for n in range(1, 8):
    N = 3 ** n; un, _ = coords(2, n); x = np.arange(N)
    fail += not (un[(x + N // 3) % N] == (un + N // 3) % N).all()
    if n >= 3: fail += bool((un[(x + N // 9) % N] == (un + N // 9) % N).all())
print(f"(0') top-digit shift: failures so far {fail}")
# (1)
for g in (2, 5):
    P = [F(1, 7), F(2, 5), F(1, 3), F(1, 11), F(3, 13)]; n = 2; M = 9; gi = pow(g, -1, M)
    d = [F(0)] * M
    for w in product(range(5), repeat=n):
        y = 0; s = 0; wt = F(1)
        for i, a in enumerate(w):
            s += a; y += 3 ** i * pow(gi, s, M); wt *= P[a]
        d[y % M] += wt
    err = max(abs(float(a) - b) for a, b in zip(d, law(g, [float(p) for p in P], n)))
    fail += err > 1e-14; print(f"(1) g={g}: recursion vs word enumeration, max err {err:.1e}")
# (2)
worst = wp = 0.; wrong = np.full(4, np.inf); ties = set()
for t in (0.3, 0.5, 0.51, 0.6, 0.8):
    L = int(math.log(1e-20) / math.log(t)) + 2
    P = [0.] + [(1 - t) * t ** (a - 1) for a in range(1, L)]
    for g in (2, 5, 8, 26, 80, 101):
        for n in range(0, 7):
            N = 3 ** n; un, l = coords(g, n); f = law(g, P, n); Q1 = 3 * N * (law(g, P, n + 1) ** 2).sum()
            k = np.arange(N); S = abs(np.fft.fft(f[un])) ** 2
            ker = lambda r, s: 1 / abs(1 - r * np.exp(2j * np.pi * (k * s % N) / N)) ** 2
            c = 3 * (1 - t) ** 2 * (1 + t * t)
            worst = max(worst, abs(c * (ker(t * t, l) * S).sum() / Q1 - 1))
            wp = max(wp, abs(S.sum() / (N * (f ** 2).sum()) - 1))
            if n >= 2:
                raw = abs(np.fft.fft(f)) ** 2
                w = [c * (ker(t, l) * S).sum(), c * (ker(t * t, l + 1) * S).sum(), c * (ker(t * t, l) * raw).sum(),
                     3 * (1 - t) / (1 + t) * (ker(t * t, l) * S).sum()]
                e = np.array([abs(v / Q1 - 1) for v in w])
                if e[2] < 1e-7: ties.add((g, n, l, 3 * l % N == 0))
                if 3 * l % N == 0: e[2] = np.inf   # forced tie: see (0')
                wrong = np.minimum(wrong, e)
print(f"(2) Poisson identity: max rel err {worst:.1e}; Parseval {wp:.1e}")
print("    wrong variants, min rel err (radius t, ell+1, raw coords, no 1-t^4):", " ".join(f"{v:.1e}" for v in wrong))
print('    raw coords agree only at (g, n, ell, 3ell=0):', sorted(ties)); fail += any(not x[3] for x in ties)
fail += worst > 1e-11; fail += wp > 1e-11; fail += int((wrong < 1e-7).sum())
# (3)
rng = np.random.default_rng(1); worst = 0.; wrong = np.full(2, np.inf)
for g in (2, 5, 26):
    for n in range(0, 5):
        N = 3 ** n; P = rng.random(6); un, l = coords(g, n); f = law(g, P, n); k = np.arange(N)
        S = abs(np.fft.fft(f[un])) ** 2; Q1 = 3 * N * (law(g, P, n + 1) ** 2).sum()
        term = lambda a, b: P[a] * P[b] * (S * np.exp(2j * np.pi * (k * (abs(a - b) // 2) * l % N) / N)).sum() / N
        s_ok = sum(term(a, b) for a in range(6) for b in range(6) if (a - b) % 2 == 0)
        s_all = sum(term(a, b) for a in range(6) for b in range(6))
        worst = max(worst, abs(3 * N * s_ok / Q1 - 1))
        if n >= 1: wrong = np.minimum(wrong, [abs(3 * N * s_all / Q1 - 1), abs(3 * N * N * s_ok / Q1 - 1)])
print(f"(3) finite-letter form: max rel err {worst:.1e}; wrong variants (no parity, no 1/N): {wrong[0]:.1e} {wrong[1]:.1e}")
fail += worst > 1e-11; fail += int((wrong < 1e-6).sum())
print("FAILURES", fail)
