"""e206 (attack D): class-level irreducible collision F_irr(n,k,l) vs the iid IrrQ.

F_irr(n,k,l) := 3^n #{(w,w') in C(k,l)^2 : w_1 != w'_1, O(w) = O(w') mod 3^n} / N^2
             = [3^n sum_x c_{n,k,l}(x)^2 - sum_b 3^n sum_y c_{n-1,k-1,l-b}(y)^2] / N^2
(pairs sharing the first letter b collide mod 3^n iff their suffixes collide mod 3^{n-1}).
usage: python e206_gcD_firr.py rho nmin nmax      (k = n, l = round(rho k))
"""
import sys, math
import numpy as np
sys.path.insert(0, ".")
from e202_gc_test import class_counts


def pairs(n, k, l):
    if k == 0:
        return 1 if l == 0 else 0
    if n == 0:
        return math.comb(l - 1, k - 1) ** 2
    c = class_counts(n, k, l).astype(object)
    return int(sum(int(x) * int(x) for x in c if x))


rho = float(sys.argv[1])
print(f"rho={rho}  (theta={1 - 1 / rho:.4f})   k = n, l = round(rho n)")
print("  n   l    F        F_irr     shared-first-letter part")
for n in range(int(sys.argv[2]), int(sys.argv[3]) + 1):
    k = n; l = round(rho * k); N = math.comb(l - 1, k - 1)
    P = pairs(n, k, l)
    S = sum(3 * pairs(n - 1, k - 1, l - b) for b in range(1, l - k + 2))
    F = 3 ** n * P / N ** 2; Fs = 3 ** (n - 1) * S / N ** 2
    print(f"{n:3d} {l:3d}  {F:8.4f}  {F - Fs:8.4f}   {Fs:8.4f}", flush=True)
