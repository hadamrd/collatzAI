"""e124 (queue item 64): exact rational L_m = 3^m sum_y mu_m(1+3y) mu_{m-1}(y) and check R_m = (2t/(1+t)) L_m exactly,
plus s_m = Q_m - Q_{m-1} (= Pratiher's s_m at theta = 1/2).  usage: e124_exact_L.py MMAX tnum tden"""
import sys
from fractions import Fraction as F
MMAX, tn, td = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]); th = F(tn, td); A2 = 3*(1-th)/(1+th)
mu = [F(1)]; Q = {0: F(1)}
for m in range(1, MMAX+1):
    M, P = 3**m, 2*3**(m-1); inv2 = pow(2, -1, M); new = [F(0)]*M; tail = 1/(1 - th**P)
    for r in range(1, P+1):
        wr = (1-th)*th**(r-1)*tail; i2r = pow(inv2, r, M)
        for y, py in enumerate(mu):
            if py: new[(i2r*(3*y + 1)) % M] += wr*py
    prev, mu = mu, new
    Q[m] = M*sum(v*v for v in mu)
    L = M*sum(mu[(1 + 3*y) % M]*prev[y] for y in range(3**(m-1)))
    R = Q[m] - A2*Q[m-1]
    ok = (R == 2*th/(1+th)*L)
    print(f"m={m}: L_m = {float(L):.12f}{' = '+str(L) if m <= 3 else ''}  R_m == (2t/(1+t))L_m exactly: {ok}  s_m = Q_m-Q_(m-1) = {float(Q[m]-Q[m-1]):.10f}", flush=True)
