"""e185 (item 179): is the identity-neighbourhood d-rate a single-shell property?
For a fixed shell c, the coarse profile G_c^(d)(r) = sum_{k = r mod 3^d, 3∤k} |F_c(k)|^2 (log-coordinate FFT of level c) gives EXACTLY
   S_c(3^v j') = sum_r G_c^(d)(r) cos(2π r j'/3^d),  v = c - d,
so A(c,d) = max_{j' unit} S_c(3^{c-d} j') / s_c.  Score: ratios A(c,d+1)/A(c,d) at fixed c (pre-registered in QUEUE item 179).
Also: cross-check vs K-differences, TV/L2 amplitudes, twisted-duality check (W_{c-d}, C = ±eps^-1).
usage: law.bin N theta "c1,c2" dmin dmax"""
import sys, numpy as np
path, N, th = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
cs = [int(x) for x in sys.argv[4].split(',')]; dmin, dmax = int(sys.argv[5]), int(sys.argv[6])
mu = np.fromfile(path, dtype=np.float32); mu = mu/np.float32(np.sum(mu, dtype=np.float64))
lv = {N: mu}
for k in range(N-1, 0, -1): lv[k] = lv[k+1].reshape(3, -1).sum(axis=0)
def power(c):
    M = 3**c; mod = 3*M; p4 = np.empty(M, dtype=np.int64); p4[0] = 1; f = 1
    while f < M:
        n = min(f, M-f); p4[f:f+n] = (p4[:n]*pow(4, f, mod)) % mod; f += n
    P = np.abs(np.fft.fft(lv[c].astype(np.float64)[(p4 - 1)//3 % M]))**2; return P
def Wfull(v, L):                                   # e159 digit spectrum, vectorized over u0
    B = 3**L; P = 3**v; src = lv[v+L].reshape(B, P).astype(np.float64)
    bh2 = np.abs(np.fft.fft(src, axis=0))**2      # (B, P)
    U0 = np.array([u for u in range(B) if u % 3 == 1]); iu = {int(u): i for i, u in enumerate(U0)}
    col_u = np.array([iu[int(x)] for x in (1 + 3*np.arange(P)) % B])
    Wm = np.zeros((len(U0), B))
    for i in range(len(U0)): Wm[i] = bh2[:, col_u == i].sum(axis=1)
    return Wm, U0
res = {}
for c in cs:
    P = power(c); M = 3**c; kp = np.arange(1, M); kp = kp[kp % 3 != 0]; s_c = P[kp].sum()
    for d in range(dmin, dmax+1):
        v = c - d
        if v < d - 1: print(f"c={c} d={d}: outside clean regime, skipped"); continue
        B = 3**d; R = np.array([r for r in range(B) if r % 3])
        G = np.bincount(kp % B, weights=P[kp], minlength=B)
        ph = 2*np.pi*np.outer(R, np.arange(B))/B             # [j', r]
        Sj = np.cos(ph) @ G                                   # S_c(3^v j') for j' unit
        A = Sj.max()/s_c; jbest = int(R[np.argmax(Sj)])
        g = G[R]/G[R].sum(); tv = 0.5*np.abs(g - 1/len(g)).sum(); l2 = np.linalg.norm(g - g.mean())*np.sqrt(len(g))
        # cross-check vs direct K-difference (K_c(x) = sum_k P(k) e^{2πikx/M}, S_c = K_c - K_{c-1} restricted to primitive k)
        x = (3**v*jbest) % M; Sdir = (P[kp]*np.cos(2*np.pi*kp*x/M)).sum()
        # twisted duality (item 129)
        Wm, U0 = Wfull(v, d); eps = ((pow(4, 3**v, 3**(v+1+d)) - 1)//3**(v+1)) % B; uinv = np.array([pow(int(u), -1, B) for u in U0])
        tvd = []
        for C in (pow(eps, -1, B), (-pow(eps, -1, B)) % B):
            idx = (C*R[:, None]*uinv[None, :]) % B
            tw = Wm[np.arange(len(U0))[None, :], idx].sum(axis=1); tw = tw/tw.sum(); tvd.append(0.5*np.abs(tw - g).sum())
        res[(c, d)] = (A, tv, l2)
        print(f"c={c} d={d} v={v}: s_c={s_c:.6e} A={A:.6e} (j'={jbest}; direct {Sdir/s_c:.6e}) TV={tv:.5f} L2={l2:.5f} duality TV(C=±eps^-1)={tvd[0]:.1e}/{tvd[1]:.1e}", flush=True)
    del P
print("ratios A(c,d+1)/A(c,d), TV, L2:")
rA = []
for c in cs:
    ds = sorted(d for (cc, d) in res if cc == c)
    for d in ds[:-1]:
        a0, a1 = res[(c, d)], res[(c, d+1)]; rA.append(a1[0]/a0[0])
        print(f"  c={c} d{d}->{d+1}: A {a1[0]/a0[0]:.4f}  TV {a1[1]/a0[1]:.4f}  L2 {a1[2]/a0[2]:.4f}")
print(f"SCORE mean A-ratio = {np.mean(rA):.4f}  (range {min(rA):.4f}..{max(rA):.4f})")
