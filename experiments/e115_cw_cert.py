"""e115 (queue item 45): Collatz-Wielandt certificate rho_off(1/5) > 3 p1^2 = 1.92.
Restricted matrix M on the BFS set S from the loop 2Z+1 (as e113).  K_m(s) = weighted count of admissible paths
from s (K_0 = 1) >= (M^m 1)(s).  If h >= 0 integer with M h >= lam h componentwise (checked EXACTLY, theta = 1/5
rational) and h(loop) > 0, then K_m(loop) >= lam^m h(loop)/max h, so the loop's growth rate is >= lam.
usage: e115_cw_cert.py LMAX KMAX HMAX CAP lam_num lam_den [theta_num theta_den]  (default theta = 1/5)"""
import sys, numpy as np, scipy.sparse as sp
from fractions import Fraction as F
from collections import deque
LMAX, KMAX, HMAX, CAP, LN, LD = (int(a) for a in sys.argv[1:7])
TN, TD = (int(sys.argv[7]), int(sys.argv[8])) if len(sys.argv) > 8 else (1, 5)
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
th = TN/TD; p = lambda a: (1-th)*th**(a-1)
M = sp.csr_matrix((3*p(E[:, 2])*p(E[:, 3]), (E[:, 0], E[:, 1])), shape=(n, n))
lam = LN/LD
from scipy.sparse.csgraph import connected_components
from scipy.sparse.linalg import eigs
nc, lab = connected_components(M, directed=True, connection='strong')
mask = lab == lab[0]; sub = np.where(mask)[0]
print(f"SCC of loop: {len(sub)} states (of {n}; {nc} SCCs)")
Ms = M[sub][:, sub]
val, vec = eigs(Ms, k=1, which='LR', tol=1e-14, maxiter=100000)
print(f"Perron root of loop SCC: {val[0].real:.9f}")
hs = np.abs(vec[:, 0].real) + 1e-30
for it in range(20000):                     # power iteration inside the SCC (no isolated loops to compete)
    hs2 = Ms @ hs; hs = hs2/hs2.max()
    if it % 5000 == 4999:
        r = (Ms @ hs)/hs; print(f"  it {it+1}: ratio min {r.min():.9f} max {r.max():.9f}")
h = np.zeros(n); h[sub] = hs
Mh = M @ h
pos = (h > 1e-200) & mask
ratio = Mh[pos]/h[pos]
print(f"states {n} edges {len(E)}; float: h(loop)={h[0]:.3e}, support {pos.sum()}, min ratio {ratio.min():.7f}, "
      f"max ratio {ratio.max():.7f}")
# exact check: h_int = floor(h * 2^60) (zero where tiny); weights W = 3*16*5^(16-(b+b')) = w * 5^16 exactly at theta=1/5
hi = [int(x*2**200) if mk else 0 for x, mk in zip(h, mask)]
acc = [0]*n
for (i, j, b, bp) in E.tolist():
    if hi[j]: acc[i] += 3*(TD-TN)**2*TN**(b+bp-2)*TD**(2*LMAX-(b+bp))*hi[j]   # = 3 p_b p_b' * TD^(2 LMAX) exactly
S16 = TD**(2*LMAX); bad = 0
for i in range(n):
    if LD*acc[i] < LN*S16*hi[i]: bad += 1
print(f"exact check M h >= {LN}/{LD} h : violations {bad}; h_int(loop) = {hi[0]} (>0: {hi[0] > 0}); "
      f"3p1^2 = {3*F(TD-TN, TD)**2} < lam: {F(LN, LD) > 3*F(TD-TN, TD)**2}")
