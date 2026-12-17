"""Exp 33c: exact invariants of f_k (weight, ANF of degree <= 2, top-variable structure)."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from e33_parity_anf import f_table, anf

for k in range(2, 23):
    tt = f_table(k); A = anf(tt, k)
    w = int(tt.sum())
    lin = [i for i in range(k) if A[1 << i]]
    quad = [(i, j) for i in range(k) for j in range(i+1, k) if A[(1 << i) | (1 << j)]]
    top = (1 << k) - 1
    # dependence on top variable: f = g + x_{k-1} h ; h = derivative
    half = 1 << (k - 1)
    h = tt[:half] ^ tt[half:]
    print(f"k={k:>2} weight={w:>8} (w-2^(k-1)={w-(1<<(k-1)):>6}) odd={w%2} top={A[top]} "
          f"lin={lin} #quad={len(quad)} wt(D_top)={int(h.sum())}/{half}")
