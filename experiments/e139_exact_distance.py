"""e139 (queue item 100): exact-distance comparison, translation type.
psi(z) = al z + be has exact 3-adic distance v from the identity (v3((al-1)z+be) = v for every unit z)  iff
  al = 1 + 3^v a', be = 3^v b' with exactly one of a', b' divisible by 3.
  dilation type   (3 | b', 3 not| a'):  e.g. 4z     -- FALSE comparison (K(4z) > Q_1: diagonal h^2-leak, item 92)
  translation type (3 | a', 3 not| b'): e.g. T_j, z + 3^v u  -- Conjecture E': K_m(psi) <= Q_v.
Enumerates translation-type states with al, be mod 3^6 small (|a'|, |b'| bounded), tests at m <= MMAX from one law.
Also tests the dilation type for contrast.  usage: law.bin N MMAX"""
import sys, numpy as np
path, N, MMAX = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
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
Q = {0: 1.0}; Q.update({m: K(m, 1, 0) for m in range(1, MMAX+1)})
res = {'translation': [], 'dilation': []}
for v in (0, 1, 2):
    for ap in range(-9, 10):
        for bp in range(-9, 10):
            if (ap % 3 == 0) == (bp % 3 == 0): continue
            typ = 'translation' if ap % 3 == 0 else 'dilation'
            al, be = 1 + 3**v*ap, 3**v*bp
            if al % 3 == 0: continue
            worst = min(Q[v] - K(m, al % 3**m, be % 3**m) for m in range(v+1, MMAX+1))
            res[typ].append((worst, v, al, be))
for typ, L in res.items():
    L.sort(); viol = [x for x in L if x[0] < -1e-6]
    print(f"{typ}: {len(L)} states, {len(viol)} violations; worst 5 (margin, v, al, be): " + '; '.join(f"({x[0]:+.4f},{x[1]},{x[2]},{x[3]})" for x in L[:5]), flush=True)
