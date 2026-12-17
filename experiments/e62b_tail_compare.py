"""Exp 62b: true Lmin_n distribution over all unit residues (e48, exact) vs the decoupled BRW (e62 recursion, exact).
Compares upper tails: log10 P(Lmin_n >= L) for L near the top. Usage: python e62b_tail_compare.py NMAX"""
import sys
import numpy as np
from e48_lmin_distribution import lmin_levels

NMAX = int(sys.argv[1]); LMAX = 3 * NMAX + 20; A0 = {1: 2, 2: 1}
q = {t: (np.arange(LMAX + 1) <= 0).astype(float) for t in (1, 2)}
for n, L, pw in lmin_levels(NMAX):
    new = {}
    for tau in (1, 2):
        acc = np.zeros(LMAX + 1)
        for c0 in range(3):
            prod = np.ones(LMAX + 1)
            for i in range(0, LMAX // 2 + 2):
                ct = (c0 + i) % 3
                if ct == 0: continue
                s = A0[tau] + 2 * i
                if s > LMAX: break
                prev = np.ones(LMAX + 1); prev[s:] = q[ct][:LMAX + 1 - s]; prod *= prev
            acc += prod / 3
        new[tau] = acc
    q = new; tail_b = (q[1] + q[2]) / 2
    cnt = np.bincount(L, minlength=LMAX + 2)[:LMAX + 1]
    tail_t = cnt[::-1].cumsum()[::-1] / len(L)
    if n < 6: continue
    mx = int(L.max())
    row = [f"n={n:2d} mean true {L.mean():6.2f} brw {float(((tail_b[1:]).sum())):6.2f} | max true {mx}  "]
    for Lv in range(mx - 6, mx + 3):
        tt = tail_t[Lv] if Lv <= LMAX else 0
        row.append(f"L={Lv}: {np.log10(tt) if tt > 0 else -99:6.2f}/{np.log10(tail_b[Lv]):6.2f}")
    print(row[0]); print("   log10 tail true/brw  " + "  ".join(row[1:]), flush=True)
