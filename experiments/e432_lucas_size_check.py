"""e432: refutes the wall.md 7.16 candidate mechanism (equidistribution of high Lucas digits of partial sums).  At depth K the
components m <= n = ceil(K/2) need Lucas digits up to e with 3^e > n; S_K (theta = 1/2: mean 2K, sd 2 sqrt K) mod 3^(e+1) is
measured against uniform.  Equidistribution would need TV -> 0 as K grows; it does not, because 3^(e+1) ~ 1.5K-4.5K
exceeds the CLT spread 2 sqrt K.  Usage: python e432_lucas_size_check.py
"""
import random
from collections import Counter
random.seed(3)
def letter():
    a = 1
    while random.random() < 0.5: a += 1
    return a
for K in (8, 12, 20, 40, 80):
    n = (K + 1) // 2; e = 0
    while 3 ** e <= n: e += 1
    M = 3 ** (e + 1); c = Counter()
    for _ in range(200000): c[sum(letter() for _ in range(K)) % M] += 1
    occ = sum(1 for v in c.values() if v > 200); tv = 0.5 * sum(abs(c.get(r, 0) / 200000 - 1 / M) for r in range(M))
    print(f"K={K}: n={n} e={e} modulus {M}  residues with >0.1% mass: {occ}/{M}  TV to uniform = {tv:.3f}")
