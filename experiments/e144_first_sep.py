"""e144 (queue item 105): first-separation ratio rho_v(theta) = K_{v+1}(T_{3^v}) / (Q_v * max(A2,1)), v = 0..VMAX,
the binding quantity of the (adapted) ladder comparison at every theta (items 92, 94, 101).
Also the exhaustive first-separation sup over ALL j with v3(j) = v (residues mod 3^(v+1)): rho*_v = max_j K_{v+1}(T_j)/(Q_v g)
(cheap: 2*3^v... residues j = 3^v*k, k = 1,2 mod 3, k < 3).  Fits rho_v = rho_inf - c r^v on the last 4 points.
usage: e144_first_sep.py N VMAX law1:theta1 law2:theta2 ..."""
import sys, numpy as np
N, VMAX = int(sys.argv[1]), int(sys.argv[2])
CH = 1 << 19
def v3(n):
    k = 0
    while n % 3 == 0: n //= 3; k += 1
    return k
for arg in sys.argv[3:]:
    path, th = arg.rsplit(':', 1); th = float(th)
    A2 = 3*(1-th)/(1+th); g = max(A2, 1.0)
    mu = np.fromfile(path, dtype=np.float32); mu = mu/np.float32(np.sum(mu, dtype=np.float64))
    lv = {N: mu}
    for m in range(N-1, 0, -1): lv[m] = lv[m+1].reshape(3, -1).sum(axis=0)
    def K(m, A, C):
        v = lv[m]; M = len(v); tot = 0.0
        for s0 in range(0, M, CH):
            x = np.arange(s0, min(M, s0 + CH), dtype=np.int64)
            tot += np.dot(v[s0:s0 + len(x)].astype(np.float64), v[(A*x + C) % M].astype(np.float64))
        return M*tot
    Q = {0: 1.0}; Q.update({m: K(m, 1, 0) for m in range(1, min(N, VMAX+1)+1)})
    rho, rhos = [], []; idmax = 0.0
    for v in range(0, VMAX+1):
        m = v+1
        if m > N: break
        Mm = 3**m; best = 0.0
        # at level v+1, j with v3(j) = v are j = 3^v * k, k in {1, 2} mod 3  -> only 2 residues mod 3^(v+1)
        vals = []
        for k in (1, 2):
            j = 3**v*k; A = pow(4, j, Mm); C = ((pow(4, j, 3*Mm) - 1)//3) % Mm
            vals.append(K(m, A, C)/(Q[v]*g))
        rho.append(vals[0]); rhos.append(max(vals))
        if m in Q:   # exact identity (item 105): K_{v+1}(T_j) = (3 Q_v - Q_{v+1})/2 for v3(j) = v, any law
            idv = (3*Q[v] - Q[m])/2; err = max(abs(x*Q[v]*g - idv) for x in vals)
            idmax = max(idmax, err) if v else err
    r = np.array(rho)
    d = np.diff(r)
    fit = ''
    if len(d) >= 4 and np.all(d[-3:] > 0):
        q = d[-1]/d[-2]; fit = f"increment ratio {q:.3f}; geometric-tail limit {r[-1] + d[-1]*q/(1-q):.4f}" if 0 < q < 1 else f"increment ratio {q:.3f} (not geometric)"
    print(f"theta={th:.4f} A2={A2:.4f}: rho_v (j=3^v) = " + ' '.join(f"{x:.4f}" for x in r) + f"\n    max over both residues: " + ' '.join(f"{x:.4f}" for x in rhos) + f"\n    {fit};  identity K=(3Q_v-Q_(v+1))/2 max abs err {idmax:.2e};  predicted rho_inf = " + (f"{(3-A2)/(2*A2):.4f}" if A2 > 1 else "1"), flush=True)
