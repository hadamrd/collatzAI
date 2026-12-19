"""e145 (queue item 109): second-separation decomposition, m = v+2, v >= 1 (clean regime).
For v3(j) = v, mod 3^(v+2): T_j(z) = y + 3^v (t + s(y)),  z = y + 3^v t,  t in Z/9,  s(y) = eps*(1 + 3*(y mod 3)) mod 9,
eps = (4^j - 1)/3^(v+1) mod 9.  With b_t(y) = mu_{v+2}(y + 3^v t) and bhat its DFT on Z/9:
   K_{v+2}(T_j) = Q_v - (Q_{v+1} - Q_v)/2 + C_j,   C_j = 3^v sum_y sum_{k unit mod 9} |bhat_k(y)|^2 cos(2 pi k s(y)/9),
and C_j = 0 whenever |bhat_k(y)|^2 does not depend on y mod 3 (coset sum of cosines vanishes).
Prints the decomposition check and C_j vs the comparison threshold (Q_{v+1}-Q_v)/2.  usage: law.bin N theta VMAX"""
import sys, numpy as np
path, N, th, VMAX = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
mu = np.fromfile(path, dtype=np.float32); mu = mu/np.float32(np.sum(mu, dtype=np.float64))
lv = {N: mu.astype(np.float64)}
for m in range(N-1, 0, -1): lv[m] = lv[m+1].reshape(3, -1).sum(axis=0)
def K(m, A, C):
    v = lv[m]; M = len(v); x = np.arange(M, dtype=np.int64)
    return M*np.dot(v, v[(A*x + C) % M])
Q = {0: 1.0}; Q.update({m: K(m, 1, 0) for m in range(1, VMAX+3)})
units = [k for k in range(9) if k % 3]
for v in range(1, VMAX+1):
    m = v+2; Mm = 3**m; P = 3**v
    b = lv[m].reshape(9, P).T                     # b[y, t] = mu_m(y + 3^v t)
    bh2 = np.abs(np.fft.fft(b, axis=1))**2        # |bhat_k(y)|^2
    y0 = np.arange(P) % 3
    for j in (3**v, 2*3**v, 4*3**v):
        if j % 3**(v+1) == 0: continue
        eps = ((pow(4, j, 3**(v+1)*9) - 1)//3**(v+1)) % 9
        s = (eps*(1 + 3*y0)) % 9
        Cj = P*sum(np.sum(bh2[:, k]*np.cos(2*np.pi*k*s/9)) for k in units)
        A = pow(4, j, Mm); Cc = ((pow(4, j, 3*Mm) - 1)//3) % Mm
        Kd = K(m, A, Cc); pred = Q[v] - (Q[v+1] - Q[v])/2 + Cj
        # control: C with y-averaged spectrum (should vanish)
        bbar = np.stack([bh2[y0 == r].mean(axis=0) for r in (0, 1, 2) if np.any(y0 == r)]).mean(axis=0)
        C0 = P*sum(np.sum(bbar[k]*np.cos(2*np.pi*k*s/9)) for k in units)
        print(f"theta={th} v={v} j={j:5d} eps={eps}: K={Kd:.7f} decomposition err {abs(Kd-pred):.1e}; "
              f"C_j={Cj:+.5f} vs threshold (Q_v+1-Q_v)/2={(Q[v+1]-Q[v])/2:.5f}; margin {Q[v]-Kd:+.5f}; C(y-averaged spectrum)={C0:+.1e}", flush=True)
