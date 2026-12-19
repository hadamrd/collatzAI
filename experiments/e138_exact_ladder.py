"""e138 (queue item 97): exact-rational certification of the ladder comparison K_m(T_j) <= Q_{v3(j)} at theta = 1/2, m <= MMAX.
Exact law via e90's log-coordinate recursion (2 is a primitive root mod 3^n, T = 2*3^{n-1}):
  nu[M] = mu_{n-1}(x) if 2^M = 1 + 3x (mod 3^n), else 0;   G[L] = sum_{a>=1} p_a nu[L+a mod T]  (law of X in log coords)
  closure: G[T-1] = sum_{a=1..T} p_a nu[(T-1+a) mod T] / (1 - th^T)   (geometric letters, exact);  then
  G[L] = (1-th) nu[L+1] + th G[L+1]   backwards;   mu_n(2^L mod 3^n) = G[L].
Also prints float values of the same quantities for comparison with the float32 pipeline (item 94).
usage: e138_exact_ladder.py MMAX JMAX"""
import sys, time
from fractions import Fraction as F
MMAX, JMAX = int(sys.argv[1]), int(sys.argv[2]); th = F(1, 2)
mu = [F(1)]                                     # law mod 3^0
laws = {0: mu}; t0 = time.time()
for n in range(1, MMAX+1):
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
    print(f"level {n} exact ({time.time()-t0:.0f}s)", flush=True)
def K(m, A, C):
    v = laws[m]; Mm = 3**m
    return Mm*sum(v[x]*v[(A*x + C) % Mm] for x in range(Mm) if v[x])
v3 = lambda j: 0 if j % 3 else 1 + v3(j//3)
Q = {m: K(m, 1, 0) for m in range(0, MMAX+1)}
print("Q exact (float): " + ' '.join(f"{float(Q[m]):.9f}" for m in range(MMAX+1)))
worst = None
for j in range(1, JMAX+1):
    v = v3(j)
    for m in range(v+1, MMAX+1):
        if v > MMAX: continue
        Mm = 3**m; A = pow(4, j, Mm); C = ((pow(4, j, 3*Mm) - 1)//3) % Mm
        marg = Q[v] - K(m, A, C)
        if worst is None or marg < worst[0]: worst = (marg, j, m)
        if marg < 0: print(f"VIOLATION j={j} m={m} margin={marg} ({float(marg):+.9f})")
    if j == 9:
        for m in range(3, MMAX+1):
            Mm = 3**m; A = pow(4, 9, Mm); C = ((pow(4, 9, 3*Mm) - 1)//3) % Mm
            print(f"  j=9 m={m}: exact margin Q2 - K = {float(Q[2] - K(m, A, C)):+.12f}")
print(f"EXACT worst margin over j<={JMAX}, v3(j)<m<={MMAX}: {float(worst[0]):+.12f} at j={worst[1]}, m={worst[2]}  (exact positive: {worst[0] > 0})")
