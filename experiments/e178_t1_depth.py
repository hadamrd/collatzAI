"""e178 (items 161, 164): near-T1 plateaus vs separation depth k, theta = 1/2.
For k in KLIST and t in {1,2}: start at j = 1 + t*3^k (separated from 1 exactly at level k+1), extend greedily (best of 3 children,
direct dot products) up to mmax.  Prints S_c along the path and kappa_c = S_c / s_c (s_c = Q_c - Q_{c-1}); keeps the better t.
Greedy = lower bound on the best descendant of the class.   usage: law.bin N mmax "k1,k2,..." """
import sys, numpy as np
path, N, mmax = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); ks = [int(x) for x in sys.argv[4].split(',')]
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
Q = {0: 1.0}
for c in range(1, mmax+1):
    tot = 0.0
    for a in range(0, 3**c, CH): w = lv[c][a:a+CH].astype(np.float64); tot += float(w @ w)
    Q[c] = 3**c*tot
s = {c: Q[c]-Q[c-1] for c in range(1, mmax+1)}; K1 = (3*Q[0]-Q[1])/2
for k in ks:
    best = None
    for t in (1, 2):
        j = 1 + t*3**k; prev = K(k+1, j); Ks = [(k+1, prev - K(k, 1))]
        for m in range(k+2, mmax+1):
            ch = [(K(m, j + u*3**(m-1)), u) for u in range(3)]; kb, ub = max(ch)
            Ks.append((m, kb - prev)); j += ub*3**(m-1); prev = kb
        if best is None or prev > best[0]: best = (prev, t, Ks)
    prev, t, Ks = best
    print(f"k={k} (t={t}): cum K-K1 at m={mmax}: {prev-K1:.5f}", flush=True)
    print("   S_c:     " + ' '.join(f"c{c}:{x:+.4f}" for c, x in Ks), flush=True)
    print("   kappa_c: " + ' '.join(f"c{c}:{x/s[c]:+.3f}" for c, x in Ks), flush=True)
