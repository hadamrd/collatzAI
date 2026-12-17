"""Exp 72 (Stage 0): reconcile the two "Syracuse law" codes.
Letters a_k iid, P(a) = (1-theta) theta^(a-1), a >= 1.
  X-law (mission brief):  X_k = 2^-a_k (3^(k-1) + X_(k-1)), X_0 = 0   =>  X_N = sum_m 3^(m-1) 2^-(a_m+...+a_N)
                          (lowest 3-adic digit carries the SUM OF ALL letters)
  Y-law (our e41/e70):    p_n(y) = sum_a P(a) p_(n-1)((2^a y - 1)/3)  <=>  Y_n = (3 Y_(n-1) + 1) / 2^a_n
                          =>  Y_N = sum_m 3^(N-m) 2^-(a_m+...+a_N)   (lowest digit carries ONE letter)
Both computed exactly mod 3^N; brute force over letter words (a_i <= AB) for small N.
Statistic: min atom over the support (units), normalized so the mean atom over the support is 1; also max atom.
Usage: python e72_stage0_reconcile.py NMAX [theta]"""
import sys
import itertools
import numpy as np

NMAX = int(sys.argv[1]); TH = float(sys.argv[2]) if len(sys.argv) > 2 else 0.5
AMAX = 64
P = np.array([(1 - TH) * TH ** (a - 1) for a in range(1, AMAX + 1)])


def x_law(N):
    M = 3 ** N; y = np.arange(M, dtype=np.int64)
    p = np.zeros(M); p[0] = 1.0                                   # X_0 = 0
    for k in range(1, N + 1):
        new = np.zeros(M); s = pow(3, k - 1, M)
        for a in range(1, AMAX + 1):                              # X_k = y  <=>  X_(k-1) = 2^a y - 3^(k-1)
            new += P[a - 1] * p[(pow(2, a, M) * y - s) % M]
        p = new
    return p


def y_law(N):
    p = None
    for n in range(1, N + 1):
        M = 3 ** n; y = np.arange(M, dtype=np.int64); new = np.zeros(M)
        for a in range(1, AMAX + 1):
            t = (pow(2, a, 3 * M) * y - 1) % (3 * M)
            ok = t % 3 == 0
            if n == 1:
                new[ok] += P[a - 1]
            else:
                new[ok] += P[a - 1] * p[(t[ok] // 3) % (M // 3)]
        p = new
    return p


def brute(N, which, AB=14):
    M = 3 ** N; p = np.zeros(M); inv2 = pow(2, -1, M)
    for w in itertools.product(range(1, AB + 1), repeat=N):
        pr = np.prod([P[a - 1] for a in w])
        if which == "X":
            x = 0
            for k, a in enumerate(w, 1):
                x = pow(inv2, a, M) * (pow(3, k - 1, M) + x) % M
        else:
            x = None
            for a in w:
                x = pow(inv2, a, M) * ((3 * x + 1) if x is not None else 1) % M
        p[x] += pr
    return p


def stats(p, N):
    M = 3 ** N; units = np.arange(M) % 3 != 0
    q = p[units]; q = q / q.mean()
    return q.min(), q.max(), (p[~units].sum())


for N in range(1, min(NMAX, 5) + 1):
    for which, f in (("X", x_law), ("Y", y_law)):
        e = f(N); b = brute(N, which)
        err = np.abs(e - b).max()
        print(f"brute N={N} {which}: max|exact-brute| = {err:.2e} (brute truncation mass {1 - b.sum():.1e})", flush=True)

print(f"theta={TH}:  N   X: min  max  (3/2)^(N-1)  |  Y: min  max   |  mass off units X,Y")
for N in range(1, NMAX + 1):
    xm, xM, x0 = stats(x_law(N), N); ym, yM, y0 = stats(y_law(N), N)
    print(f"   {N:2d}   {xm:.4f}  {xM:8.3f}  {1.5 ** (N - 1):8.3f}  |  {ym:.4f}  {yM:8.3f}  |  {x0:.1e} {y0:.1e}", flush=True)
