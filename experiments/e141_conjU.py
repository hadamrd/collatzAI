"""e141 (queue item 103): Conjecture U -- u-multiplicative comparison.
For c = 1 mod 3 (c != 1), psi_c(z) = c z + (c-1)/3  (i.e. u -> c u in u = 3z+1); exact distance v = v3(c-1) - 1.
Test K_m(psi_c) <= Q_v * max(A2,1)^(m-v) for m = v+1..MMAX, |c| <= CMAX.  c = 4^j recovers the ladder T_j.
usage: law.bin N theta MMAX CMAX"""
import sys, numpy as np
path, N, th, MMAX, CMAX = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
A2 = 3*(1-th)/(1+th); g = max(A2, 1.0)
mu = np.fromfile(path, dtype=np.float32); mu = mu/np.float32(np.sum(mu, dtype=np.float64))
lv = {N: mu}
for m in range(N-1, 0, -1): lv[m] = lv[m+1].reshape(3, -1).sum(axis=0)
CH = 1 << 22
def K(m, A, C):
    v = lv[m]; M = len(v); tot = 0.0
    for s0 in range(0, M, CH):
        x = np.arange(s0, min(M, s0 + CH), dtype=np.int64)
        tot += np.dot(v[s0:s0 + len(x)].astype(np.float64), v[(A*x + C) % M].astype(np.float64))
    return M*tot
def v3(n):
    n = abs(n); k = 0
    while n % 3 == 0: n //= 3; k += 1
    return k
Q = {0: 1.0}; Q.update({m: K(m, 1, 0) for m in range(1, MMAX+1)})
pow4 = {}
for j in range(1, 200):
    for m in range(1, MMAX+1): pass
res = []
for c in range(-CMAX, CMAX+1):
    if c % 3 != 1 or c == 1: continue
    v = v3(c-1) - 1
    if v + 1 > MMAX: continue
    b = (c-1)//3
    margs = {m: Q[v]*g**(m-v) - K(m, c % 3**m, b % 3**m) for m in range(v+1, MMAX+1)}
    mm = min(margs, key=margs.get)
    # is c a power of 4 mod 3^MMAX? (then psi_c = T_j to this resolution)
    M3 = 3**MMAX; isT = any(pow(4, j, M3) == c % M3 for j in range(1, 2*3**(MMAX-1)+1)) if False else None
    res.append((margs[mm], c, v, mm))
res.sort()
viol = [r for r in res if r[0] < -1e-6]
print(f"theta={th} A2={A2:.4f} MMAX={MMAX} |c|<={CMAX}: {len(res)} states, {len(viol)} violations")
print("worst 12 (margin, c, v, m): " + '; '.join(f"({r[0]:+.4f},{r[1]},{r[2]},{r[3]})" for r in res[:12]))
if viol: print("all violating c:", sorted(r[1] for r in viol))
