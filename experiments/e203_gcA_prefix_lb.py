"""e203 (GC attack A): identical-prefix lower bound for F(n,k,l).

Exact (big-integer) lower bound, valid for every (n,k,l) with k <= n:
    F(n,k,l) >= LB_m := 3^m * sum_t C(t-1,m-1) * C(l-t-1,k-m-1)^2 / C(l-1,k-1)^2     (0 <= m <= k)
Proof: split words by their first m letters v (total t). Words with the same prefix collide mod 3^n iff
their suffixes collide mod 3^(n-m); Cauchy-Schwarz over 3^(n-m) residues gives >= N_v^2 / 3^(n-m) pairs.
Prediction: for l/k = rho < 2, max_m LB_m grows like A2^(eps k), A2 = 3/(2 rho - 1) > 1.

usage: python e203_gcA_prefix_lb.py
"""
import math
from fractions import Fraction


def C(a, b):
    if b < 0 or a < 0 or b > a:
        return 1 if (a == -1 and b == -1) else 0
    return math.comb(a, b)


def lb_profile(n, k, l):
    N = C(l - 1, k - 1)
    best = (Fraction(0), -1)
    out = []
    for m in range(0, k + 1):
        s = 0
        if m == 0:
            s = N * N
        else:
            for t in range(m, l - (k - m) + 1):
                s += C(t - 1, m - 1) * C(l - t - 1, k - m - 1) ** 2
        val = Fraction(3 ** m * s, N * N)
        out.append(val)
        if val > best[0]:
            best = (val, m)
    return N, best, out


def first_l(n, k, C_exp):
    l = k
    while C(l - 1, k - 1) < 3 ** n * n ** C_exp:
        l += 1
    return l


if __name__ == "__main__":
    print("A) k = n, l = smallest with N >= 3^n n^2 (GC hypothesis with C = 2)")
    print("  n    l   rho    log(N/3^n)/log n   maxLB      argmax m   (1/n) log maxLB")
    for n in [10, 14, 20, 30, 40, 60, 80, 120, 160, 200, 300]:
        k = n
        l = first_l(n, k, 2)
        N, (v, m), _ = lb_profile(n, k, l)
        lv = math.log(v.numerator) - math.log(v.denominator)
        print(f"{n:4d} {l:4d} {l / k:6.3f}   {math.log(N / 3 ** n) / math.log(n):8.3f}      {float(v):10.4g}   {m:4d}      {lv / n:.5f}")
    print()
    print("B) k = n, l = round(rho n); A2 = 3/(2rho-1)")
    for rho in [1.70, 1.80, 1.90, 2.00, 2.20, 2.50]:
        print(f" rho={rho}  A2={3 / (2 * rho - 1):.4f}")
        for n in [20, 40, 80, 160, 300]:
            k = n; l = round(rho * n)
            N, (v, m), _ = lb_profile(n, k, l)
            lv = math.log(v.numerator) - math.log(v.denominator)
            adm = math.log(N) - n * math.log(3)
            print(f"   n={n:4d} l={l:4d} log(N/3^n)={adm:8.2f}  maxLB={float(v):12.5g} at m={m:4d}  (1/n)log={lv / n:.5f}")
