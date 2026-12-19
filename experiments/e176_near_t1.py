"""e176 (item 159 follow-up): the near-T1 lineages.  Direct K_m(T_j) = 3^m sum_x mu_m(x) mu_m(T_j x) for j = 1 and j = 1 + 3^k u
(chunked float64 dot products; no FFT, so m up to N).  theta = 1/2.  Prints K_m(T_j) - K_1 (the v=0 shell sum) and its increments.
usage: law.bin N mmax "j1,j2,..." """
import sys, numpy as np
path, N, mmax = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); js = [int(x) for x in sys.argv[4].split(',')]
mu = np.fromfile(path, dtype=np.float32); mu = mu/np.float32(np.sum(mu, dtype=np.float64))
lv = {N: mu}
for k in range(N-1, 0, -1): lv[k] = lv[k+1].reshape(3, -1).sum(axis=0)
for k in range(mmax+1, N+1): lv.pop(k, None)
del mu
CH = 1 << 22
def K(m, A, C):
    Mm = 3**m; v = lv[m]; tot = 0.0
    for a in range(0, Mm, CH):
        x = np.arange(a, min(a+CH, Mm), dtype=np.int64)
        tot += float(np.dot(v[a:a+len(x)].astype(np.float64), v[(A*x + C) % Mm].astype(np.float64)))
    return Mm*tot
Q1 = K(1, 1, 0); K1 = (3 - Q1)/2
print(f"Q1={Q1:.6f} (5/3), K1={K1:.6f}")
for j in js:
    vals = []
    for m in range(1, mmax+1):
        Mm = 3**m; vals.append(K(m, pow(4, j, Mm), ((pow(4, j, 3*Mm) - 1)//3) % Mm) - K1)
    inc = np.diff(vals)
    print(f"j={j}: sum S (m=1..{mmax}): " + ' '.join(f"{x:.4f}" for x in vals), flush=True)
    print(f"      increments m=2..{mmax}: " + ' '.join(f"{x:+.4f}" for x in inc), flush=True)
