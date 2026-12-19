"""e159 (item 129): shell coarse profile = u0-TWISTED digit-side spectrum, and who sets its decay (D or inflow X).
Clean regime (v = c - d >= d - 1): T_j with j = 3^v j' acts as the translation z -> z + 3^v * u0(z) * j' * eps (mod 3^c),
eps = (4^(3^v) - 1)/3^(v+1) mod 3^d.  Hence the coarse profile of shell c at resolution 3^d should be
   g_c(r) ∝ sum_{u0} W_v(u0, C r u0^{-1})   (r unit mod 3^d) for a unit constant C (C = eps^{-1} up to sign conventions).
(1) duality: best C and TV(twisted W, shell profile from the log-coordinate FFT) -> should be ~float noise;
(2) D-only evolution: TV(unif) of the twisted profile of D^n W_v0 vs the true sequence (difference = inflow X effect).
usage: law.bin N theta d vmin vmax"""
import sys, os, numpy as np
path, N, th, d, vmin, vmax = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
mu = np.fromfile(path, dtype=np.float32); mu = mu/np.float32(np.sum(mu, dtype=np.float64))
lv = {N: mu}
for k in range(N-1, 0, -1): lv[k] = lv[k+1].reshape(3, -1).sum(axis=0)
L = d; B = 3**L; U0 = [u for u in range(B) if u % 3 == 1]; iu = {u: i for i, u in enumerate(U0)}; nU = len(U0)
R = [r for r in range(B) if r % 3]                              # units mod 3^d
def Wfull(v):
    m = v + L; P = 3**v; src = lv[m].reshape(B, P); Wm = np.zeros((nU, B)); CH = 1 << 17
    for p0 in range(0, P, CH):
        bh2 = np.abs(np.fft.fft(src[:, p0:p0+CH].astype(np.float64), axis=0))**2
        u0 = (1 + 3*np.arange(p0, min(P, p0+CH))) % B
        for u in U0: Wm[iu[u]] += bh2[:, u0 == u].sum(axis=1)
    return Wm
def twisted(Wm, C):
    g = np.array([sum(Wm[iu[u], (C*r*pow(u, -1, B)) % B] for u in U0) for r in R]); return g/g.sum()
def shell_profile(c):                                           # e154's g_c^(d) from the level-c log-coordinate FFT
    M = 3**c; mod = 3*M; p4 = np.empty(M, dtype=np.int64); p4[0] = 1; f = 1
    while f < M:
        n = min(f, M-f); p4[f:f+n] = (p4[:n]*pow(4, f, mod)) % mod; f += n
    P = np.abs(np.fft.fft(lv[c].astype(np.float64)[(p4 - 1)//3 % M]))**2
    kp = np.arange(1, M); kp = kp[kp % 3 != 0]
    g = np.bincount(kp % B, weights=P[kp], minlength=B)[R]; return g/g.sum()
# D matrix (same as e158)
ordr = 2*3**(L-1); w = np.array([(1-th)**2*th**(2*(r-1))/(1 - th**(2*ordr)) for r in range(1, ordr+1)]); inv2 = pow(2, -1, B)
D = np.zeros((nU*B, nU*B))
for u in U0:
    y0 = (u - 1)//3
    for e in range(3):
        y = (y0 + 3**(L-1)*e) % B
        for r in range(1, ordr+1):
            if (pow(2, r, 3)*y) % 3 != 1: continue
            uy = (pow(2, r, B)*y) % B; ia = pow(inv2, r, B)
            for k in range(B): D[iu[u]*B + k, iu[uy]*B + (ia*k) % B] += w[r-1]
tvu = lambda g: 0.5*np.abs(g - 1/len(g)).sum()
Ws = {v: Wfull(v) for v in range(vmin, vmax+1)}
print(f"theta={th} d=L={d}")
for v in range(vmin, vmax+1):
    c = v + d
    eps = ((pow(4, 3**v, 3**(v+1+d)) - 1)//3**(v+1)) % B
    if c > 14 or __import__('os').environ.get('E159_NOSHELL'):                                            # memory guard: no level-c FFT; use C = eps^-1 (sign irrelevant by k -> -k)
        Cbest = pow(eps, -1, B); print(f" v={v} c={c}: eps={eps}; duality check skipped (c > 14), C = eps^-1 = {Cbest}"); continue
    gs = shell_profile(c)
    best = min(((0.5*np.abs(twisted(Ws[v], C) - gs).sum(), C) for C in R))
    print(f" v={v} c={c}: eps={eps} eps^-1={pow(eps, -1, B)}; best C={best[1]} TV(twisted W, shell)={best[0]:.2e}; TV(shell,unif)={tvu(gs):.4f}", flush=True)
    Cbest = best[1]
x = Ws[vmin].ravel().copy(); out_true, out_D = [], []
for v in range(vmin, vmax+1):
    eps = ((pow(4, 3**v, 3**(v+1+d)) - 1)//3**(v+1)) % B
    C = pow(eps, -1, B) if True else Cbest
    out_true.append(tvu(twisted(Ws[v], Cbest))); out_D.append(tvu(twisted(x.reshape(nU, B), Cbest)))
    x = D@x
print(" TV(unif) true      : " + ' '.join(f"{t:.4f}" for t in out_true))
print(" TV(unif) D-only    : " + ' '.join(f"{t:.4f}" for t in out_D))
print(" ratios true / D-only per level: " + ' '.join(f"{out_true[i+1]/out_true[i]:.3f}/{out_D[i+1]/out_D[i]:.3f}" for i in range(len(out_true)-1)))
# item 132: linear (L2) analysis of the twisted observable: non-uniform part of the twisted vector of W_v, D W_{v-1}, X_v
def tw_raw(Wm, C):
    return np.array([sum(Wm[iu[u], (C*r*pow(u, -1, B)) % B] for u in U0) for r in R])
nonu = lambda g: np.linalg.norm(g - g.mean())
pr = None
print(" item 132 (L2, twisted, mass-normalized rates): v: |nonu W| rate, |nonu DW|/|nonu W|, |nonu X|/|nonu W|, |nonu X| rate, cos(DW,X)")
for v in range(vmin+1, vmax+1):
    Wv = Ws[v]; DW = (D@Ws[v-1].ravel()).reshape(nU, B); X = Wv - DW
    gW, gD, gX = (tw_raw(x, Cbest) for x in (Wv, DW, X)); mass = gW.sum()
    nW, nD, nX = nonu(gW), nonu(gD), nonu(gX)
    cs = np.dot(gD - gD.mean(), gX - gX.mean())/max(nD*nX, 1e-300)
    if pr is not None:
        print(f"  v={v}: {nW/pr[0]/(mass/pr[2]):.4f}, {nD/nW:.4f}, {nX/nW:.4f}, {nX/pr[1]/(mass/pr[2]):.4f}, {cs:+.3f}", flush=True)
    pr = (nW, nX, mass)
