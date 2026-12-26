"""e411: rigorous (paper) bound on the sup-norm shell energy E_pairs[3^phi_B] (I55).
B = residue ball of shell s (radius 3^-(s+1)); phi_B = Gauss valuation of D on B = min_k v3 d_k(c) + k(s+1).
phi_B >= j  <=>  v3 d_k(c) >= j - k(s+1) for all k.  Digit i of d_k depends on letters <= i; the new letter pair enters
via (C(S,m)(-1)^(S-m) mod 3)_m, so sequential conditioning + Cauchy-Schwarz give
  P(phi_B >= j) <= prod_{i<j} c_{n(i)},  n(i) = ceil((j-i)/(s+1)),  c_n = P(a = a' mod 2*3^e(n)), e(n) = floor(log3(n-1))+1
(c_1 = P(a = a' mod 2)).  By Lucas the digit vector determines a mod 2*3^e(n), and c_n -> sum p^2 = A2/3, so the bound is
finite iff A2 < 1 iff theta > 1/2.  Compared with the MC tail of e408b.
Usage: python e411_supnorm_energy_bound.py THETA S [JMAX=400]
"""
import sys
th = float(sys.argv[1]); s = int(sys.argv[2]); JM = int(sys.argv[3]) if len(sys.argv) > 3 else 400
def cmod(L): return sum(sum((1 - th) * th ** (a - 1) for a in range(r, 3000, L)) ** 2 for r in range(1, L + 1))
cache = {}
def c(n):
    if n == 1: return cmod(2)
    e = 0
    while 3 ** e <= n - 1: e += 1
    if e not in cache: cache[e] = cmod(2 * 3 ** e) if e < 7 else (1 - th) / (1 + th)
    return cache[e]
import math
tot = 1.0; terms = []
for j in range(1, JM + 1):
    lg = j * math.log(3) + sum(math.log(c(-(-(j - i) // (s + 1)))) for i in range(j))
    terms.append(math.exp(lg)); tot += (2 / 3) * math.exp(lg)
print(f"theta={th} s={s} A2={3*(1-th)/(1+th):.6f}  c_1..c_4 = {c(1):.5f} {c(2):.5f} {c(3):.5f} {c(4):.6f}")
print(" j   bound 3^j P(phi>=j)")
for j in (1, 2, 3, 4, 5, 6, 10, 20, 50, 100, 200, 400):
    if j <= JM: print(f" {j:3d}  {terms[j-1]:.4e}")
print(f" E[3^phi_B] <= {tot:.4e}  (partial sum to j={JM}; last term {terms[-1]:.2e})")
