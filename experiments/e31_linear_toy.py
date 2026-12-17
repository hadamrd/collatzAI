"""Exp 31: control for (MIN).  A LINEAR digit model with the same self-similar structure.

Toy: X = sum_i 3^i a_i with a_i iid geometric (P(a) = 2^-a, a >= 1).  Like the Collatz dual chain it is a random
translation followed by division by 3, and its law restricted to any ball is a mixture of translates of itself.
But there is no multiplication by 2, so no scrambling of the carries.
Density at level n:  pi_n(y) = sum_{a = y mod 3} P(a mod 3^n) pi_(n-1)((y - a)/3).
Question: does the minimum density decay exponentially (thin points exist) or polynomially (as for Collatz)?"""
import sys, math
import numpy as np
sys.stdout.reconfigure(encoding='utf-8')

AMAX = 60                                   # geometric tail beyond 2^-60 is dropped
pa = np.array([2.0 ** -a for a in range(1, AMAX + 1)]); pa /= pa.sum()
d = np.ones(1)                              # density on Z/3^0
print("  n   min d_n     ratio     max d_n     ||d||^2     argmin (base 3, low digit first)")
prev = 1.0
for n in range(1, 13):
    N = 3 ** n; y = np.arange(N, dtype=np.int64)
    new = np.zeros(N)
    for a in range(1, AMAX + 1):
        ok = (y - a) % 3 == 0
        t = ((y[ok] - a) // 3) % (N // 3)
        new[ok] += 3 * pa[a - 1] * d[t]
    d = new
    am = int(d.argmin())
    print(f" {n:>2}   {d.min():.3e}   {d.min() / prev:.4f}   {d.max():9.3f}   {(d ** 2).mean():8.3f}    " +
          "".join(str((am // 3 ** j) % 3) for j in range(n)) + f"   mean={d.mean():.6f}")
    prev = d.min()
