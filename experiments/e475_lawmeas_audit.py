"""e475: audit for BetLawMeas.law_cyl.  The push-forward of i.i.d. geometric letters by Phi_c (c = g^{-1} in Z_3)
gives level-n cylinder masses = lawInf g (Pgeo theta) n x = sum over words w in N^n (letters >= 1) of prod P(w_i)
[serg g n w = x].  Check: Monte Carlo of the 3-adic series (sampled letters, c = g^{-1} mod 3^12, truncated at 12
terms) against the exact word sum (letters truncated at L, tail < 1e-9) at n = 3, g = 5, theta = 251/500.
Wrong variant: c = g instead of g^{-1} must fail.  Usage: python e475_lawmeas_audit.py"""
import random, itertools
from fractions import Fraction
random.seed(475)
th, g, n, L = 251 / 500, 5, 3, 40
N = 3 ** n; P = lambda a: (1 - th) * th ** (a - 1)
def serg(c, w, mod):
    s, S = 0, 0
    for i, a in enumerate(w):
        S += a; s += 3 ** i * pow(c, S, mod)
    return s % mod
cinv = pow(g, -1, N)
exact = [0.0] * N
for w in itertools.product(range(1, L), repeat=n):
    pw = P(w[0]) * P(w[1]) * P(w[2]); exact[serg(cinv, w, N)] += pw
print(f"exact mass {sum(exact):.9f}")
M = 3 ** 12; ci, cw = pow(g, -1, M), g
def geo():
    a = 1
    while random.random() < th: a += 1
    return a
T = 400000; mc = [0] * N; mcw = [0] * N
for _ in range(T):
    w = [geo() for _ in range(12)]
    mc[serg(ci, w, M) % N] += 1; mcw[serg(cw, w, M) % N] += 1
d = max(abs(mc[x] / T - exact[x]) for x in range(N)); dw = max(abs(mcw[x] / T - exact[x]) for x in range(N))
print(f"max |MC - lawInf| = {d:.4f} (MC noise ~ {3 * (max(exact) / T) ** .5:.4f}) | wrong variant c = g: {dw:.4f}")
