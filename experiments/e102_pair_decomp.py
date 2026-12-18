"""e102 (queue item 24): decompose the off-diagonal collision term R_n by letter pairs, for rotation
generator g (phi_a(y) = g^{-a}(3y+1)).  Q_n = A2 Q_{n-1} + R_n,
R_n = 3^n sum_{a != a', 3 | g^{a-a'} - 1} p_a p_a' P(Z = u Z' + (u-1)/3 mod 3^{n-1}),  u = g^{a-a'}.
Reports, per level n, R_n and the contributions grouped by d = a - a' (|d| small) and by (a, a') for
the heaviest pairs, so two generators can be compared.  Law from e90 geomg dump (float32, mod 3^N).
usage: e102_pair_decomp.py law.bin theta N g"""
import sys, numpy as np
path, th, N, g = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
AMAX = 40
mu = np.fromfile(path, dtype=np.float32).astype(np.float64)
p = np.array([(1-th)*th**(a-1) for a in range(1, AMAX+1)])
A2 = 3*np.sum(p**2)
def marg(m): return mu.reshape(-1, 3**m).sum(axis=0)
Q = {m: 3**m*np.sum(marg(m)**2) for m in range(N+1)}
for n in range(2, N+1):
    M = 3**(n-1); nu = marg(n-1); mn = 3**n; x = np.arange(M)
    bydelta = {}; pairs = []
    for i in range(1, AMAX+1):
        for j in range(1, AMAX+1):
            if i == j: continue
            d = i - j
            u = pow(g, d, mn) if d > 0 else pow(pow(g, -1, mn), -d, mn)
            if u % 3 != 1: continue
            c = ((u-1)//3) % M
            val = mn*p[i-1]*p[j-1]*np.sum(nu[(u*x + c) % M]*nu)
            bydelta[d] = bydelta.get(d, 0) + val
            pairs.append((val, i, j))
    R = sum(bydelta.values())
    pairs.sort(reverse=True)
    top = ' '.join(f'({i},{j}):{v:.4f}' for v, i, j in pairs[:5])
    dl = ' '.join(f'd={d:+d}:{bydelta[d]:.4f}' for d in sorted(bydelta, key=lambda k: (abs(k), k))[:6])
    print(f"n={n:2d} Q={Q[n]:.5f} chk={Q[n]-A2*Q[n-1]-R:+.1e} R={R:.5f} | {dl} | top {top}")
