"""e117 (queue item 48): exact BFS from translation states Z' = Z + c (alpha = 1, beta = -c) to the loop 2Z+1
(alpha = 1/2, beta = -1/2); report depth and the best path weight (product of 3 p_b p_b') at theta.
usage: e117_reach.py theta CAP c..."""
import sys, math
from fractions import Fraction as F
th, CAP = float(sys.argv[1]), int(sys.argv[2]); cs = [int(c) for c in sys.argv[3:]]
LMAX, KMAX, HMAX = 8, 24, 2**24
def v3n(n):
    if n == 0: return 99
    c = 0
    while n % 3 == 0: n //= 3; c += 1
    return c
def succ(st):
    k, beta = st; alpha = F(2)**k
    for b in range(1, LMAX+1):
        for bp in range(1, LMAX+1):
            br = beta - F(1, 2**b) + alpha*F(1, 2**bp)
            if v3n(br.numerator) < 1: continue
            k2 = k + b - bp; beta2 = F(2**b)*br/3
            if abs(k2) > KMAX or max(abs(beta2.numerator), beta2.denominator) > HMAX: continue
            yield (k2, beta2), math.log(3*(1-th)*th**(b-1)*(1-th)*th**(bp-1))
loop = (-1, F(-1, 2)); invloop = (1, F(1))   # K is inversion-invariant (Z, Z' iid); graph is equivariant
targets = {loop: 'loop', invloop: 'inverse loop'}
from collections import deque
for c in cs:                                   # plain BFS (weights can exceed 1, so no shortest-path in -log w)
    src = (0, F(-c)); seen = {src: (0, 0.0)}; dq = deque([src]); found = None
    while dq and len(seen) < CAP:
        s = dq.popleft(); d, lw0 = seen[s]
        if s[0] != 0:                               # loop-family member: psi fixes x_b = 1/(2^b-3), own loop 3p_b^2
            fam = [b for b in range(1, LMAX+1) if s[1] == (1 - F(2)**s[0])*F(1, 2**b - 3)]
            if fam: found = (d, lw0, f"b={fam[0]} family member (k={s[0]}, beta={s[1]})"); break
        for t, lw in succ(s):
            if t not in seen: seen[t] = (d+1, lw0+lw); dq.append(t)
    if found: print(f"Z'=Z+{c}: reaches {found[2]}, BFS depth {found[0]}, weight of that path {math.exp(found[1]):.3e}")
    else: print(f"Z'=Z+{c}: loop not reached within {len(seen)} states")
