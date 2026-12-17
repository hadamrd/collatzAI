"""Exp 66: does the parity SIGN alone remove thin points?  Signed linear toy:
child = ((-1)^a y - a)/3, valid iff (-1)^a y = a (mod 3); weights 2^-a.  Digit shifts now propagate with sign (-1)^a
(the Collatz pattern), but the map is still linear (no 2^a scrambling of carries).
Compare: unsigned toy (Exp 31, child = (y - a)/3): exponentially thin.  Collatz: polynomial (n^-0.7).
Exact densities on Z/3^n (normalized to mean 1 over all residues). Usage: python e66_signed_toy.py NMAX"""
import sys
import numpy as np

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 12
AMAX = 60
w = np.array([2.0 ** -a for a in range(1, AMAX + 1)])
for signed in (False, True):
    d = np.ones(1); prev = None
    print(("SIGNED" if signed else "UNSIGNED") + " toy:  n  min/mean   step ratio   argmin digits (low first)")
    for n in range(1, NMAX + 1):
        N = 3 ** n; y = np.arange(N, dtype=np.int64); new = np.zeros(N)
        for a in range(1, AMAX + 1):
            sy = ((-1) ** a * y) if signed else y
            ok = (sy - a) % 3 == 0
            ch = ((sy[ok] - a) // 3) % (N // 3)
            new[ok] += w[a - 1] * d[ch]
        new /= new.mean(); d = new
        mn = d.min(); am = int(d.argmin())
        r = f"{mn / prev:.4f}" if prev else "      "
        print(f"   {n:2d}  {mn:.3e}   {r}   " + "".join(str((am // 3 ** j) % 3) for j in range(n)), flush=True)
        prev = mn
