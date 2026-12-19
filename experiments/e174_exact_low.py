"""e174 (item 157): exact-rational certificate of the low-conductor part of Psi at theta = 1/2.
Shells S_c(j) depend only on j mod 3^c (level-independent), so  sum_{c=v+2}^{m} S_c(j) = K_m(T_j) - K_{v+1}(T_j)
and its max over j with v3(j) = v is an exact rational computed from the exact law mod 3^m (e138 recursion).
Prints, for m <= MMAX and v = 0, 1: exact max (float of the rational), argmax class (mod +-), and Psi = that / s_1 (S_m = s_1 = 2/3).
Integer arithmetic over a common denominator.  usage: e174_exact_low.py MMAX"""
import sys, time
from fractions import Fraction as F
from math import lcm
MMAX = int(sys.argv[1]); th = F(1, 2)
mu = [F(1)]; laws = {0: mu}; t0 = time.time()
for n in range(1, MMAX+1):                                  # e138 exact law recursion (unchanged)
    Mn, Mp, T = 3**n, 3**(n-1), 2*3**(n-1)
    pw = [1]*T
    for L in range(1, T): pw[L] = pw[L-1]*2 % Mn
    nu = [F(0)]*T
    for M in range(T):
        u = pw[M]
        if u % 3 == 1: nu[M] = mu[((u - 1)//3) % Mp]
    acc = F(0); pa = 1 - th
    for a in range(1, T+1):
        if nu[(T-1+a) % T]: acc += pa*nu[(T-1+a) % T]
        pa *= th
    G = [F(0)]*T; G[T-1] = acc/(1 - th**T)
    for L in range(T-2, -1, -1): G[L] = (1-th)*nu[L+1] + th*G[L+1]
    new = [F(0)]*Mn
    for L in range(T): new[pw[L]] = G[L]
    assert sum(new) == 1, f"mass at n={n}"
    mu = new; laws[n] = mu
print(f"exact laws to level {MMAX} ({time.time()-t0:.0f}s)", flush=True)
def intlaw(m):
    v = laws[m]; D = 1
    for x in v: D = lcm(D, x.denominator)
    return [x.numerator*(D//x.denominator) for x in v], D
def Kexact(m, A, C, a, D):
    Mm = 3**m
    return F(Mm*sum(a[x]*a[(A*x + C) % Mm] for x in range(Mm) if a[x]), D*D)
Q = {}
for m in range(0, MMAX+1):
    a, D = intlaw(m); Q[m] = Kexact(m, 1, 0, a, D)
s1 = Q[1] - Q[0]; assert s1 == F(2, 3), s1
print("Q exact: " + ' '.join(f"{float(Q[m]):.12f}" for m in range(MMAX+1)))
for m in range(3, MMAX+1):
    a, D = intlaw(m); Mm = 3**m; t1 = time.time()
    for v in (0, 1):
        if v > m-2: continue
        best = None
        for j in range(1, Mm):
            if (j % 3**(v+1) == 0) or (j % 3**v) or j > Mm - j: continue   # v3(j) = v, canonical rep of +-j
            A = pow(4, j, Mm); C = ((pow(4, j, 3*Mm) - 1)//3) % Mm
            k = Kexact(m, A, C, a, D)
            if best is None or k > best[0]: best = (k, j)
        low = best[0] - (3*Q[v] - Q[v+1])/2        # = sum_{c=v+2}^{m} S_c at the argmax
        print(f"m={m} v={v}: max sum_(c={v+2}..{m}) S_c = {float(low):.12f} (exact, denom bits {low.denominator.bit_length()})"
              f"  at j={best[1]}  Psi={float(low/s1):.10f}   ({time.time()-t1:.0f}s)", flush=True)
