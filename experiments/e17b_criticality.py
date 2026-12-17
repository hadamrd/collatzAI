"""Exp 17b: is lambda = 2 critical?  For the chain on x in Z_3 with probabilities p(lambda) (same maps as e17),
report per level: relative entropy H_n = sum rho log(3^n rho) (w.r.t. Haar mod 3^n), the median density, and the
Fourier energy ratio E_n/E_{n-1}.  Singular measure <=> H_n -> infinity (linearly if dim < 1).  N = 11 (< 10 s total).
"""
import math
import numpy as np

ALPHA = math.log2(3)
N = 11; M = 3 ** N
x = np.arange(M, dtype=np.int64)
i4, i2 = pow(4, -1, M), pow(2, -1, M)
g1, g2, g3 = ((x - 2) * i4) % M, (3 * x * i4) % M, ((3 * x + 1) * i2) % M
k = np.arange(M); v = np.zeros(M, dtype=int)
for j in range(1, N + 1):
    v[(k % 3 ** j) == 0] = j


def probs(lam):
    g = lam ** -2 + (lam ** (ALPHA - 2) + lam ** (ALPHA - 1)) / 3
    return lam ** -2 / g, lam ** (ALPHA - 2) / (3 * g), lam ** (ALPHA - 1) / (3 * g)


for lam in (2.0, 1.95, 1.9, 1.8, 1.7):
    p1, p2, p3 = probs(lam)
    rho = np.full(M, 1.0 / M)
    for it in range(2000):
        new = np.zeros(M)
        np.add.at(new, g1, p1 * rho); np.add.at(new, g2, p2 * rho); np.add.at(new, g3, p3 * rho)
        if np.abs(new - rho).sum() < 1e-14:
            rho = new; break
        rho = new
    F = np.fft.fft(rho)
    E = [float((np.abs(F[v == N - n]) ** 2).sum()) for n in range(N + 1)]
    Hs, meds = [], []
    for n in (3, 5, 7, 9, 11):
        r = np.bincount(x % 3 ** n, weights=rho, minlength=3 ** n)
        Hs.append(float(np.sum(r[r > 0] * np.log(3 ** n * r[r > 0]))))
        meds.append(float(np.median(3 ** n * r)))
    print(f"lam={lam}: p=({p1:.3f},{p2:.3f},{p3:.3f})  3*p3={3*p3:.3f}  iters {it}")
    print("   E_n/E_n-1 (n=6..11):", [round(E[n] / E[n - 1], 4) for n in range(6, N + 1)], " E_11 =", f"{E[N]:.3e}")
    print("   H_n (n=3,5,7,9,11):", [round(h, 4) for h in Hs], "  median d_n:", [round(m, 4) for m in meds])
