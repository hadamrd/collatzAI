"""Headline (EHead.lean Q_unbounded) statement audit.
(1) Q_n by the pull-back recursion of `syr` (same definition as Lean, letters grouped by 2^a mod 3^(k+1)),
(2) Q_n by Tao's push-forward  Y = 2^{-a1}(1 + 3Y'),  law_n(y) = sum_a P(a) law_{n-1}(y'), y = 2^{-a}(1+3y') mod 3^n,
    with Geom(1/2) letters a >= 1 folded mod ord(2 mod 3^n) = 2*3^(n-1)  (independent of syr's form),
exact Fractions for n <= 3 (expect 5/3, 15/7, 177005/67963) and float64 for n <= NMAX; (1) == (2) required.
(3) wrong variant 2(b): the X-law X_2 = 2^{-(a1+a2)} + 3*2^{-a2} mod 9 vs Tao's Y mod 9 = 2^{-a1} + 3*2^{-(a1+a2)}."""
import sys
from fractions import Fraction as F
import numpy as np
NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 9

def fold_weights(m, exact):
    # P(a mod m = b) for a ~ Geom(1/2) on {1,2,...}: b in 1..m-1 -> 2^{-b}/(1-2^{-m}); b = 0 -> 2^{-m}/(1-2^{-m})
    if exact:
        z = 1 - F(1, 2 ** m)
        return [F(1, 2 ** m) / z] + [F(1, 2 ** b) / z for b in range(1, m)]
    z = 1 - 2.0 ** (-m)
    return np.array([2.0 ** (-m) / z] + [2.0 ** (-b) / z for b in range(1, m)])

def tao_law(n, exact):
    law = [F(1)] if exact else np.array([1.0])      # level 0: point mass on Z/1
    for k in range(1, n + 1):
        M = 3 ** k; m = 2 * 3 ** (k - 1); W = fold_weights(m, exact)
        inv2 = pow(2, -1, M)
        yprev = np.arange(3 ** (k - 1))
        base = (1 + 3 * yprev) % M
        new = [F(0)] * M if exact else np.zeros(M)
        for b in range(m):
            y = (pow(inv2, b, M) * base) % M
            if exact:
                for yy, pv in zip(y.tolist(), law): new[yy] += W[b] * pv
            else:
                np.add.at(new, y, W[b] * law)
        law = new
    return law

def syr_law(n, exact):
    # Lean syr with L = 2*3^(n-1), P = Pfold L; level-k step groups letters a by a mod 2*3^k (2^a mod 3^(k+1))
    L = 2 * 3 ** (n - 1)
    if exact:
        P = [F(1, 2 ** L - 1)] + [F(2 ** (L - a), 2 ** L - 1) for a in range(1, L)]
    else:
        P = np.array([2.0 ** (-L) / (1 - 2.0 ** (-L))] + [2.0 ** (-a) / (1 - 2.0 ** (-L)) for a in range(1, L)])
    law = [F(1)] if exact else np.array([1.0])
    for k in range(0, n):          # level k -> k+1
        M = 3 ** (k + 1); per = 2 * 3 ** k
        Wg = [sum(P[a] for a in range(b, L, per)) for b in range(per)] if exact else \
             np.array([P[b::per].sum() for b in range(per)])
        x = np.arange(M)
        new = [F(0)] * M if exact else np.zeros(M)
        for b in range(per):
            t = (pow(2, b, M) * x) % M
            ok = (t % 3 == 1)
            if exact:
                for xx in x[ok].tolist():
                    new[xx] += Wg[b] * law[(pow(2, b, M) * xx % M) // 3]
            else:
                new[ok] += Wg[b] * law[t[ok] // 3]
        law = new
    return law

def Qof(law, n, exact):
    return 3 ** n * (sum(v * v for v in law) if exact else float(np.dot(law, law)))

bad = 0
for n in (1, 2, 3):
    a, b = Qof(tao_law(n, True), n, True), Qof(syr_law(n, True), n, True)
    print(f"exact n={n}: Tao-pushforward Q={a}  syr-pullback Q={b}  equal={a == b}")
    bad += a != b
print("tao law mod 9 *63:", [v * 63 for v in tao_law(2, True)])
prev = None
for n in range(1, NMAX + 1):
    lt, ls = tao_law(n, False), syr_law(n, False)
    d = float(np.abs(lt - ls).max()); qa = Qof(lt, n, False)
    print(f"float n={n}: Q={qa:.9f}  max|law diff|={d:.2e}" + (f"  increment={qa - prev:.6f}" if prev else ""))
    bad += d > 1e-12; prev = qa
# (3) X-law mod 9
W = fold_weights(6, True)
X = [F(0)] * 9; Y = [F(0)] * 9
for a1 in range(6):
    for a2 in range(6):
        w = W[a1] * W[a2]
        X[(pow(5, a1 + a2, 9) + 3 * pow(5, a2, 9)) % 9] += w
        Y[(pow(5, a1, 9) + 3 * pow(5, a1 + a2, 9)) % 9] += w
print("Y (Tao) mod 9 *63:", [v * 63 for v in Y], " matches pushforward:", Y == tao_law(2, True))
print("X_2 mod 9 *63:", [v * 63 for v in X], " differs from Tao:", X != Y)
bad += (Y != tao_law(2, True)) + (X == Y)
print("BAD", bad); sys.exit(1 if bad else 0)
