"""e103 (queue item 18): EXACT rational verification of the pair-transfer growth certificate at depth j
for rational theta.  Builds h by float power iteration (any positive h is admissible), converts h to exact
rationals, then computes rho = max_cell max_children (L h)/h in Fractions (exact; P(b = r mod 2*3^j) exact).
Output: exact rho (as float with 15 digits) and the float value for comparison; dim_2 >= 1 - log rho/log 3.
usage: e103_exact_cert.py num den j iters    (theta = num/den)"""
import sys
from fractions import Fraction as Fr
import numpy as np
num, den, j, iters = map(int, sys.argv[1:5])
th = Fr(num, den)
Mj, Mj1 = 3**j, 3**(j+1); L = 2*3**j
units = [a for a in range(Mj) if a % 3]; uidx = {a: i for i, a in enumerate(units)}
P = [(1-th)*th**(r-1)/(1-th**L) for r in range(1, L+1)]
assert sum(P) == 1
inv2 = pow(2, -1, Mj1)
# transitions: for each refinement (a1, b1): list of (weight, image cell)
T_ = [pow(inv2, r, Mj1) for r in range(1, L+1)]
E_ = [pow(2, r, Mj) for r in range(1, L+1)]
W_ = [pow(2, d, Mj) for d in range(L)]          # 2^d mod 3^j, d = (r - r2) mod L
trans = []
for a1 in range(1, Mj1):
    if a1 % 3 == 0: continue
    a1T = [a1*T_[k] for k in range(L)]
    for b1 in range(Mj1):
        lst = []
        for r in range(L):
            base = b1 - T_[r]; e = E_[r]
            for r2 in range(L):
                n_ = (base + a1T[r2]) % Mj1
                if n_ % 3: continue
                al2 = a1 * W_[(r - r2) % L] % Mj
                lst.append((r, r2, uidx[al2]*Mj + e*(n_//3) % Mj))
        trans.append((uidx[a1 % Mj]*Mj + b1 % Mj, lst))
nS = len(units)*Mj
Pf = [float(x) for x in P]
h = np.ones(nS); rho_f = float('nan')
if len(sys.argv) > 5:            # h supplied by the C program (E101_DUMP_H); skip the float iteration
    h = np.fromfile(sys.argv[5], dtype=np.float64); assert h.size == nS and h.min() > 0; iters = 0
for _ in range(iters):
    Ch = np.zeros(nS)
    for cell, lst in trans:
        v = sum(3*Pf[r]*Pf[r2]*h[c] for r, r2, c in lst)
        Ch[cell] = max(Ch[cell], v)
    rho_f = max(Ch/h); h = Ch/Ch.max()
# exact pass in big integers: 3 P_r P_r2 = c2 * 3 * num^(r+r2) den^(2L-2-(r+r2)) / den^(2L-2), r,r2 0-based,
# c2 = ((1-th)/(1-th^L))^2.  h_int = round(h * 2^60) > 0 defines an exact positive rational h.
c2 = ((1-th)/(1-th**L))**2
Wint = [[3 * num**(r+r2) * den**(2*L-2-(r+r2)) for r2 in range(L)] for r in range(L)]
hi = [int(round(float(x) * 2**60)) for x in h]
assert min(hi) > 0
best_num, best_den = 0, 1
for cell, lst in trans:
    v = sum(Wint[r][r2]*hi[c] for r, r2, c in lst)
    # ratio = c2 * v / (den^(2L-2) * hi[cell]); compare v/hi[cell] exactly
    if v * best_den > best_num * hi[cell]: best_num, best_den = v, hi[cell]
rho = c2 * Fr(best_num, best_den * den**(2*L-2))
import math
rho_up = float(rho) * (1 + 1e-14)          # safe upper bound of the exact rational
bound = math.floor((1 - math.log(rho_up)/math.log(3)) * 1e9) / 1e9
print(f"theta={num}/{den} j={j}: float rho_hat={rho_f:.12f}  EXACT rho={float(rho):.12f}  "
      f"=> dim_2 >= {bound:.9f} (rigorous, rounded down)")
