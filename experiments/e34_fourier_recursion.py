"""Exp 34: exact frequency recursion for the parity function f_K(r) = T^K(r) mod 2.

Zhat_K(theta) = sum_{r<2^K} (-1)^{f_K(r)} e(theta r / 2^K),  theta real.
Claim (paper/LOG.md 2026-12-05, Prop B):
  Zhat_K(theta) = Zhat_{K-1}(theta) + sum_{b=0}^{2} C_b(theta) Zhat_{K-1}((theta + b M)/3),  M = 2^{K-1},
  C_b(theta) = (1/3) sum_{q=0}^{2} (-1)^q e(theta (q M - 1/2)/(3M)) e(b (q M - 2)/3).
Check directly for random real theta; control: drop the (-1)^q carry sign.
"""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from e33_parity_anf import f_table

e = lambda x: np.exp(2j * np.pi * x)
rng = np.random.default_rng(1)
tabs = {K: f_table(K) for K in range(0, 15)}


def Z(K, th):
    r = np.arange(1 << K)
    return np.sum((1 - 2 * tabs[K].astype(float)) * e(th * r / (1 << K)))


def C(K, th, b, carry=True):
    M = 1 << (K - 1)
    return sum(((-1) ** q if carry else 1) * e(th * (q * M - 0.5) / (3 * M)) * e(b * (q * M - 2) / 3) for q in range(3)) / 3


for carry in (True, False):
    worst = 0
    for K in range(1, 15):
        M = 1 << (K - 1)
        for th in rng.uniform(-50, 50, 5).tolist() + [0.0, 0.5, (3**4 - 1) / 2]:
            rhs = Z(K - 1, th) + sum(C(K, th, b, carry) * Z(K - 1, (th + b * M) / 3) for b in range(3))
            worst = max(worst, abs(Z(K, th) - rhs) / (1 << K))
    print(f"carry sign {'on ' if carry else 'off'}: max normalised error over K<=14 = {worst:.2e}")
