"""e119 (queue items 50-51): Perron root of the loop's strongly connected component in the BFS-restricted pair
operator, as a function of the state cap.  Restricting can only lower path counts, so each root is a lower bound
on the loop class's growth rate; monotone in the state set.  usage: e119_cap_growth.py CAP HMAXLOG theta..."""
import sys, numpy as np, scipy.sparse as sp
from scipy.sparse.csgraph import connected_components
from fractions import Fraction as F
from collections import deque
CAP, HL = int(sys.argv[1]), int(sys.argv[2]); thetas = [float(t) for t in sys.argv[3:]]
LMAX, KMAX, HMAX = 8, 32, 2**HL
def v3n(n):
    if n == 0: return 99
    c = 0
    while n % 3 == 0: n //= 3; c += 1
    return c
src = (-1, F(-1, 2)); idx = {src: 0}; dq = deque([src]); E = []; nst = 1
while dq:
    s = dq.popleft(); i = idx[s]; k, beta = s; alpha = F(2)**k
    for b in range(1, LMAX+1):
        for bp in range(1, LMAX+1):
            br = beta - F(1, 2**b) + alpha*F(1, 2**bp)
            if v3n(br.numerator) < 1: continue
            k2 = k + b - bp; beta2 = F(2**b)*br/3; t = (k2, beta2)
            if abs(k2) > KMAX or max(abs(beta2.numerator), beta2.denominator) > HMAX: continue
            j = idx.get(t)
            if j is None:
                if nst >= CAP: continue
                j = idx[t] = nst; nst += 1; dq.append(t)
            E.append((i, j, b, bp))
del idx
E = np.array(E, dtype=np.int64); n = nst
G = sp.csr_matrix((np.ones(len(E)), (E[:, 0], E[:, 1])), shape=(n, n))
nc, lab = connected_components(G, directed=True, connection='strong'); sub = np.where(lab == lab[0])[0]
pos = -np.ones(n, dtype=np.int64); pos[sub] = np.arange(len(sub))
keep = (pos[E[:, 0]] >= 0) & (pos[E[:, 1]] >= 0); Es = E[keep]
print(f"cap {CAP} height 2^{HL}: states {n}, edges {len(E)}, loop SCC {len(sub)} states / {len(Es)} edges", flush=True)
for th in thetas:
    p = lambda a: (1-th)*th**(a-1)
    Ms = sp.csr_matrix((3*p(Es[:, 2])*p(Es[:, 3]), (pos[Es[:, 0]], pos[Es[:, 1]])), shape=(len(sub), len(sub)))
    h = np.ones(len(sub))
    for it in range(30000):
        h2 = Ms @ h; h = h2/h2.max()
    r = (Ms @ h)/h
    print(f"  theta={th}: SCC Perron root in [{r.min():.9f}, {r.max():.9f}]  (3p1^2={3*(1-th)**2:.6f}, A2={3*(1-th)/(1+th):.6f})", flush=True)
