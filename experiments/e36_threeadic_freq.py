"""Exp 36: correlation of the K-th parity f_K(r) with r mod 3^j, i.e. G_K at 3-adic frequencies x = a/3^j.

G_K(x) = 2^-K sum_{r<2^K} (-1)^{f_K(r)} e(x r).  By Prop B the frequencies Z[1/3]/Z form a closed subsystem.
Also the bias G_K(0) and the peak frequencies x = (3^j - 1)/2^{K+1}.
"""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from e33_parity_anf import f_table

print(" K   |G(0)|*2^(K/2)  max_{a} |G(a/3)|  |G(a/9)|  |G(a/27)| |G(a/81)| |G(a/243)|   (x 2^(K/2))")
for K in range(6, 24, 2):
    s = 1 - 2 * f_table(K).astype(np.float64)
    r = np.arange(1 << K)
    out = [abs(s.mean()) * 2 ** (K / 2)]
    for j in range(1, 6):
        q = 3 ** j
        # sum over residue classes mod q, then a small DFT
        cls = np.bincount(r % q, weights=s, minlength=q)
        F = np.fft.fft(cls) / (1 << K)
        a = [t for t in range(1, q) if t % 3]          # primitive frequencies a/3^j
        out.append(np.abs(F[a]).max() * 2 ** (K / 2))
    print(f"{K:>2}  " + "  ".join(f"{v:9.3f}" for v in out))
