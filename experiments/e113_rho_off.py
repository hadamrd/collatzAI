"""e113 (queue item 42): lower bound for rho_off.  K_m(s) = weighted count of admissible length-m paths from s
(K_0 = 1), so restricting paths to a finite state set S (BFS from the loop 2Z+1, see e112) gives K_m^S(s) <= K_m(s).
Perron root of the restricted matrix = rigorous-in-exact-arithmetic lower bound on the growth rate of the loop
state's class (float64 power iteration here).  usage: e113_rho_off.py LMAX KMAX HMAX CAP theta..."""
import sys, numpy as np, scipy.sparse as sp
from fractions import Fraction as F
from collections import deque
LMAX, KMAX, HMAX, CAP = (int(a) for a in sys.argv[1:5]); thetas = [float(t) for t in sys.argv[5:]]
def v3n(n):
    if n == 0: return 99
    c = 0
    while n % 3 == 0: n //= 3; c += 1
    return c
src = (-1, F(-1, 2)); idx = {src: 0}; states = [src]; dq = deque([src]); E = []
while dq:
    s = dq.popleft(); i = idx[s]; k, beta = s; alpha = F(2)**k
    for b in range(1, LMAX+1):
        for bp in range(1, LMAX+1):
            br = beta - F(1, 2**b) + alpha*F(1, 2**bp)
            if v3n(br.numerator) < 1: continue
            k2 = k + b - bp; beta2 = F(2**b)*br/3; t = (k2, beta2)
            if abs(k2) > KMAX or max(abs(beta2.numerator), beta2.denominator) > HMAX: continue
            if t not in idx:
                if len(states) >= CAP: continue
                idx[t] = len(states); states.append(t); dq.append(t)
            E.append((i, idx[t], b, bp))
E = np.array(E); n = len(states)
print(f"states {n}, edges {len(E)}, diagonal in set: {(0, F(0)) in idx}")
for th in thetas:
    p = lambda a: (1-th)*th**(a-1)
    w = 3*p(E[:, 2])*p(E[:, 3])
    M = sp.csr_matrix((w, (E[:, 0], E[:, 1])), shape=(n, n))
    K = np.ones(n); hist = []
    for it in range(400):
        K2 = M @ K; r = K2[0]/K[0]; K = K2/np.max(K2); hist.append(r)
    print(f"theta={th}: 3p1^2={3*(1-th)**2:.4f} A2={3*(1-th)/(1+th):.4f}  restricted growth at loop: "
          f"it100 {hist[99]:.5f} it200 {hist[199]:.5f} it400 {hist[399]:.5f}")
