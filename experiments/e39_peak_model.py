"""Exp 39: the (S, delta) model for the Fourier peaks of f_K.

Model: Zhat_K(t)/2^K ~ (2/pi) * sum_{s<=j} P(S_K=s) * E[exp(-i pi 3^{j-s} delta) | S_K=s] * phase,
for t = (3^j +- 1)/2, where delta = c_v/2^K, with delta_{k+1} = (3^p delta_k + p)/2 along a uniform parity vector.
Part 1: exact (enumerate all v) model value vs the true |Zhat| for K <= 20.
Part 2: Monte Carlo chi_rho(pi) = E[exp(-i pi delta)] for rho = s/K at large K: does |chi| ~ (1/2 - rho)?
"""
import os, sys, math
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from e33_parity_anf import f_table


def enumerate_delta(K):
    d = np.zeros(1, dtype=np.float64); S = np.zeros(1, dtype=np.int64)
    for _ in range(K):          # append one more step: delta -> delta/2 or (3 delta + 1)/2
        d = np.concatenate([d / 2, (3 * d + 1) / 2]); S = np.concatenate([S, S + 1])
    return d, S


print("Part 1: model vs exact peak size")
for K in (12, 16, 20):
    d, S = enumerate_delta(K)
    tt = f_table(K); r = np.arange(1 << K)
    sg = 1 - 2 * tt.astype(float)
    for j in range(K // 4, K // 2 + 2):
        for sgn in (-1, +1):
            t = (3**j + sgn) // 2
            exact = np.sum(sg * np.exp(2j * np.pi * t * r / (1 << K))) / (1 << K)
            model = 0
            for s in range(0, j + 1):
                m = S == s
                model += m.mean() * np.mean(np.exp(-1j * np.pi * 3**(j - s) * d[m]))
            model *= 2 / np.pi
            if sgn == -1:
                print(f"  K={K} j={j:>2}  |exact(t=(3^j-1)/2)|={abs(exact):.4f}  |model|={abs(model):.4f}", end="")
            else:
                print(f"   |exact(t=(3^j+1)/2)|={abs(exact):.4f}")

print("Part 2: Monte Carlo |E exp(-i pi delta)| at density rho, K large")
rng = np.random.default_rng(7)
for K in (100, 400):
    for rho in (0.30, 0.35, 0.40, 0.44, 0.47, 0.49, 0.50):
        s = int(round(rho * K)); n = 200000
        d = np.zeros(n)
        # uniform placement of s odd steps among K: shuffle rows
        P = np.zeros((n, K), dtype=bool); P[:, :s] = True
        P = rng.permuted(P, axis=1)
        for k in range(K):
            p = P[:, k]
            d = np.where(p, (3 * d + 1) / 2, d / 2)
        chi = np.mean(np.exp(-1j * np.pi * d))
        print(f"  K={K} rho={s/K:.3f} |chi(pi)|={abs(chi):.4f}  /(1/2-rho)={abs(chi)/max(0.5-s/K,1e-9):.3f}  "
              f"median delta={np.median(d):.2f}  P(delta>100)={np.mean(d>100):.3f}")
