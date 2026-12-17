"""Exp 18b: (1) g1(x) = (x-2)/4 is a single cycle on Z/3^n (odometer), n <= 10; control: g(x) = x/4 is not.
(2) exact formula E_n/E_{n-1} = 3(p2^2+p3^2)/(1+p1^2-2 p1 kappa_n), kappa_n = Re<Ta,a>/||a||^2;
    L^2 threshold kappa* = (1+p1^2-3(p2^2+p3^2))/(2 p1).
"""
import math
import numpy as np

def cycle_len(f, M):
    x, L = 0, 0
    while True:
        x = f(x); L += 1
        if x == 0: return L

for n in range(1, 11):
    M = 3 ** n; i4 = pow(4, -1, M)
    assert cycle_len(lambda x: ((x - 2) * i4) % M, M) == M
print("g1 single cycle mod 3^n for n=1..10: True;  control x/4 orbit of 1 mod 3^10 has length",
      (lambda M: (lambda i4: next(L for L in range(1, M + 1) if pow(i4, L, M) == 1))(pow(4, -1, M)))(3 ** 10), "< 3^10")

ALPHA = math.log2(3); N = 11; M = 3 ** N
x = np.arange(M, dtype=np.int64); i4, i2 = pow(4, -1, M), pow(2, -1, M)
g1, g2, g3 = ((x - 2) * i4) % M, (3 * x * i4) % M, ((3 * x + 1) * i2) % M
v = np.zeros(M, dtype=int)
for j in range(1, N + 1): v[(x % 3 ** j) == 0] = j
ph = np.exp(2j * np.pi * ((x * i2) % M) / M)
for lam in (2.0, 1.9, 1.8, 1.7):
    g = lam ** -2 + (lam ** (ALPHA - 2) + lam ** (ALPHA - 1)) / 3
    p1, p2, p3 = lam ** -2 / g, lam ** (ALPHA - 2) / (3 * g), lam ** (ALPHA - 1) / (3 * g)
    rho = np.full(M, 1.0 / M)
    for it in range(3000):
        new = np.zeros(M)
        np.add.at(new, g1, p1 * rho); np.add.at(new, g2, p2 * rho); np.add.at(new, g3, p3 * rho)
        if np.abs(new - rho).sum() < 1e-15: rho = new; break
        rho = new
    F = np.fft.fft(rho); TF = ph * F[(x * i4) % M]
    ks, oks = [], True
    for n in range(3, N + 1):
        S = v == N - n; S1 = v == N - n + 1
        En, En1 = (np.abs(F[S]) ** 2).sum(), (np.abs(F[S1]) ** 2).sum()
        kap = float(np.vdot(F[S], TF[S]).real / En)
        pred = 3 * (p2 ** 2 + p3 ** 2) / (1 + p1 ** 2 - 2 * p1 * kap)
        oks &= abs(pred - En / En1) < 1e-9
        ks.append(round(kap, 4))
    print(f"lam={lam}: p1={p1:.4f}  kappa_n (n=3..11) {ks}   threshold kappa*={(1+p1**2-3*(p2**2+p3**2))/(2*p1):.4f}   exact formula holds: {oks}")
