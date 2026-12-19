"""e118 (queue item 49): exact rational Q_m, R_m at theta = 1/5 for small m, to validate the float32 law pipeline.
mu_m = sum_a p_a (phi_a)_* mu_{m-1}  (phi_a(y) mod 3^m depends only on y mod 3^{m-1}); letters grouped by
a mod P, P = 2*3^{m-1} = ord of 2 mod 3^m; class weight sum_{a = r mod P} 4/5^a = 4*5^{-r}/(1-5^{-P}) exactly.
usage: e118_exact_R.py MMAX"""
import sys
from fractions import Fraction as F
MMAX = int(sys.argv[1]); th = F(1, 5); A2 = 3*(1-th)/(1+th)
mu = {0: F(1)}; Q = {0: F(1)}
for m in range(1, MMAX+1):
    M, Mp = 3**m, 3**(m-1); P = 2*3**(m-1)
    inv2 = pow(2, -1, M); new = [F(0)]*M
    tail = 1/(1 - F(1, 5**P))
    for r in range(1, P+1):
        wr = F(4, 5**r)*tail; i2r = pow(inv2, r, M)
        for y, py in mu.items():                     # y runs over residues mod 3^{m-1}; phi_r(y) = 2^{-r}(3y+1)
            new[(i2r*(3*y + 1)) % M] += wr*py
    mu = {x: v for x, v in enumerate(new) if v}
    assert sum(mu.values()) == 1
    Q[m] = M*sum(v*v for v in mu.values())
    R = Q[m] - A2*Q[m-1]
    print(f"m={m}: Q_m = {float(Q[m]):.12f}  R_m = {float(R):.12f}", flush=True)
