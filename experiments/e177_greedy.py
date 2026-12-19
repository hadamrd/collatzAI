"""e177 (item 159 follow-up): greedy extension of a 3-adic path beyond the FFT range.  theta = 1/2.
Start from j (a residue mod 3^m0); at each level m = m0+1..mmax try the 3 children j + t*3^(m-1) and keep the one with the
largest K_m(T_j) (direct chunked dot products, no FFT).  Greedy gives a LOWER bound on the best descendant of the class.
Prints S_m(path) = K_m - K_{m-1} and the cumulative shell sum K_m - K_1.   usage: law.bin N m0 mmax "j1,j2,..." """
import sys, numpy as np
path, N, m0, mmax = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]); js = [int(x) for x in sys.argv[5].split(',')]
mu = np.fromfile(path, dtype=np.float32); mu = mu/np.float32(np.sum(mu, dtype=np.float64))
lv = {N: mu}
for k in range(N-1, 0, -1): lv[k] = lv[k+1].reshape(3, -1).sum(axis=0)
for k in range(mmax+1, N+1): lv.pop(k, None)
del mu
CH = 1 << 22
def K(m, j):
    Mm = 3**m; A = pow(4, j, Mm); C = ((pow(4, j, 3*Mm) - 1)//3) % Mm; v = lv[m]; tot = 0.0
    for a in range(0, Mm, CH):
        x = np.arange(a, min(a+CH, Mm), dtype=np.int64)
        tot += float(np.dot(v[a:a+len(x)].astype(np.float64), v[(A*x + C) % Mm].astype(np.float64)))
    return Mm*tot
K1 = (3 - K(1, 0))/2
for j in js:
    prev = K(m0, j); out = [f"m0={m0}: K-K1={prev-K1:.5f}"]
    for m in range(m0+1, mmax+1):
        ch = [(K(m, j + t*3**(m-1)), t) for t in range(3)]
        (kb, tb) = max(ch); spread = max(c[0] for c in ch) - min(c[0] for c in ch)
        out.append(f"m={m}: digit {tb} S={kb-prev:+.5f} (sibling spread {spread:.5f}, zero-sum chk {sum(c[0] for c in ch)/3-prev:+.1e}) cum={kb-K1:.5f}")
        j += tb*3**(m-1); prev = kb
    print(f"path start {out[0]}", flush=True)
    for line in out[1:]: print("   " + line, flush=True)
