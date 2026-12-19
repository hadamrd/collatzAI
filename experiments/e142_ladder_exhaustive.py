"""e142 (item 103 follow-up): EXHAUSTIVE ladder comparison over all j mod 3^m.
At level m, T_j(z) = 4^j z + (4^j-1)/3 mod 3^m depends only on j mod 3^m, and v3(j) is well defined for j != 0 mod 3^m.
So min over ALL integers j>=1 of [Q_{v3(j)} g^{m-v3(j)} - K_m(T_j)] (g = max(A2,1)) is a finite scan of 3^m - 1 residues.
mode float: law.bin N theta MMAX      mode exact (theta=1/2 Fractions): exact MMAX"""
import sys, time
def v3(n):
    k = 0
    while n % 3 == 0: n //= 3; k += 1
    return k
if sys.argv[1] == 'exact':
    from fractions import Fraction as F
    MMAX = int(sys.argv[2]); th = F(1, 2)
    mu = [F(1)]; laws = {0: mu}
    for n in range(1, MMAX+1):                    # e138 recursion (verified there)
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
        assert sum(new) == 1
        mu = new; laws[n] = mu
    def K(m, A, C):
        v = laws[m]; Mm = 3**m
        return Mm*sum(v[x]*v[(A*x + C) % Mm] for x in range(Mm) if v[x])
    Q = {m: K(m, 1, 0) for m in range(MMAX+1)}
    for m in range(1, MMAX+1):
        Mm = 3**m; t0 = time.time(); per_v = {}
        for j in range(1, Mm):
            v = v3(j); A = pow(4, j, Mm); C = ((pow(4, j, 3*Mm) - 1)//3) % Mm
            mg = Q[v] - K(m, A, C)
            if v not in per_v or mg < per_v[v][0]: per_v[v] = (mg, j)
        neg = {v: (float(x[0]), x[1], x[0]) for v, x in per_v.items() if x[0] < 0}
        print(f"EXACT m={m} ({time.time()-t0:.0f}s): min margin per v: " + ' '.join(f"v{v}:{float(per_v[v][0]):+.6f}@j={per_v[v][1]}" for v in sorted(per_v)), flush=True)
        for v, (f, j, x) in neg.items(): print(f"   EXACT VIOLATION m={m} j={j} v3={v}: margin = {x}  (= {f:+.12f})", flush=True)
else:
    import numpy as np
    path, N, th, MMAX = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
    A2 = 3*(1-th)/(1+th); g = max(A2, 1.0)
    mu = np.fromfile(path, dtype=np.float32); mu = mu/np.float32(np.sum(mu, dtype=np.float64))
    lv = {N: mu.astype(np.float64) if N <= MMAX else mu}
    for m in range(N-1, 0, -1): lv[m] = lv[m+1].reshape(3, -1).sum(axis=0)
    for m in range(1, MMAX+1): lv[m] = np.asarray(lv[m], dtype=np.float64)
    def K(m, A, C):
        v = lv[m]; M = len(v); x = np.arange(M, dtype=np.int64)
        return M*np.dot(v, v[(A*x + C) % M])
    Q = {0: 1.0}; Q.update({m: K(m, 1, 0) for m in range(1, MMAX+1)})
    print(f"theta={th} A2={A2:.4f} g={g:.4f}")
    for m in range(1, MMAX+1):
        Mm = 3**m; t0 = time.time(); per_v = {}; nneg = 0; jmin = None
        for j in range(1, Mm):
            v = v3(j); A = pow(4, j, Mm); C = ((pow(4, j, 3*Mm) - 1)//3) % Mm
            mg = Q[v]*g**(m-v) - K(m, A, C)
            if mg < -1e-9:
                nneg += 1
                if jmin is None: jmin = j
            if v not in per_v or mg < per_v[v][0]: per_v[v] = (mg, j)
        print(f"m={m:2d} ({time.time()-t0:.0f}s) #viol={nneg}/{Mm-1} smallest violating j={jmin}: " + ' '.join(f"v{v}:{per_v[v][0]:+.5f}@{per_v[v][1]}" for v in sorted(per_v)), flush=True)
