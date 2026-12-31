"""e476: exact (fractions) audit for BetLawMeas.law_cyl / BetACZ3.  (Replaces e475's float check, per its audit.)
(1) Exact law of Y_g mod 3^n, theta = 251/500: letters reduced mod the period p = 2*3^(n-1) of c = g^{-1} mod 3^n,
    with exact geometric class weights W_k = (1-theta) theta^(k-1) / (1 - theta^p), k = 1..p.  Checks: mass = 1,
    Q_1 = 3(1+theta^2)/(1+theta)^2 exactly.
(2) BetACZ3.sq_le_of_cyl_union: mu(U)^2 <= E_n(mu) * haar(U) for every union U of level-n classes (all subsets at
    n = 2, random subsets at n = 3).  Wrong variant mu(U)^2 <= haar(U) (energy dropped) must fail.
Usage: python e476_lawz3_exact.py"""
from fractions import Fraction as F
import itertools, random
random.seed(476)
th = F(251, 500)
def law(g, n):
    N = 3 ** n; p = 2 * 3 ** (n - 1); c = pow(g, -1, N)
    W = [(1 - th) * th ** (k - 1) / (1 - th ** p) for k in range(1, p + 1)]
    L = [F(0)] * N
    for ks in itertools.product(range(p), repeat=n):
        w, S, s = F(1), 0, 0
        for i, k in enumerate(ks):
            w *= W[k]; S += k + 1; s += 3 ** i * pow(c, S, N)
        L[s % N] += w
    return L
bad = badw = tot = 0
for g in (2, 5, 8, 11):
    for n in (1, 2, 3):
        L = law(g, n); N = 3 ** n
        assert sum(L) == 1, (g, n)
        E = N * sum(x * x for x in L)
        if n == 1: assert E == 3 * (1 + th ** 2) / (1 + th) ** 2, (g, E)
        subs = [s for r in range(N + 1) for s in itertools.combinations(range(N), r)] if n <= 2 else \
               [random.sample(range(N), random.randint(1, N)) for _ in range(300)]
        for U in subs:
            m = sum(L[x] for x in U); h = F(len(U), N); tot += 1
            bad += not (m * m <= E * h); badw += not (m * m <= h)
        print(f"g={g} n={n}: mass 1 exact, E_n = {float(E):.6f}")
print(f"sq_le_of_cyl_union fails {bad}/{tot} | wrong variant (no energy) fails {badw}/{tot}")
