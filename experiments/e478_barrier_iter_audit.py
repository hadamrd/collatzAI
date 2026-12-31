"""e478: audit for BetBarrierIter.Q_iter.  If g = 2 mod 3 and g^2 = 1 mod 3^s then Q_n(g) = lam^n for n <= s,
lam = 3(1+t^2)/(1+t)^2.  Exact fractions (letters reduced mod the period 2*3^(n-1), exact class weights), t = 251/500
and t = 1/2.  Cases: g = 8 (s = 2), g = 26 (s = 3).  Wrong variant: n = s+1 (g = 8, n = 3) must NOT equal lam^n.
Usage: python e478_barrier_iter_audit.py"""
from fractions import Fraction as F
import itertools
def Q(g, n, th):
    N = 3 ** n; p = 2 * 3 ** (n - 1); c = pow(g, -1, N)
    W = [(1 - th) * th ** (k - 1) / (1 - th ** p) for k in range(1, p + 1)]
    L = [F(0)] * N
    for ks in itertools.product(range(p), repeat=n):
        w, S, s = F(1), 0, 0
        for i, k in enumerate(ks):
            w *= W[k]; S += k + 1; s += 3 ** i * pow(c, S, N)
        L[s % N] += w
    return N * sum(x * x for x in L)
for th in (F(251, 500), F(1, 2)):
    lam = 3 * (1 + th ** 2) / (1 + th) ** 2
    for g, s in ((8, 2), (26, 3)):
        for n in range(1, s + 1):
            q = Q(g, n, th); assert q == lam ** n, (th, g, n)
        print(f"theta={th}: g={g}, Q_n = lam^n exactly for n <= {s}")
    q3 = Q(8, 3, th)
    print(f"theta={th}: wrong variant g=8, n=3: Q_3 = {float(q3):.6f} vs lam^3 = {float(lam**3):.6f}, equal: {q3 == lam**3}")
