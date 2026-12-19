"""e158 (item 127): exact diagonal transfer operator on the digit-side conditional spectrum.
W_v(u0,k) = sum_{y mod 3^v, 1+3y = u0 (3^L)} |sum_t mu_{v+L}(y + 3^v t) e(-kt/3^L)|^2   (UNnormalized, all k).
Branch decomposition mu = sum_a beta_a, beta_a(z) = p_a mu(y_a(z)) 1[2^a z = 1 (3)], y_a(z) = (2^a z - 1)/3, gives EXACTLY
  W_v = D W_{v-1} + X_v,   (D W)(u0,k) = sum_a p_a^2 sum_{y mod 3^L: 1+3y=u0 (3^L), 2^a y = 1 (3)} W(2^a y mod 3^L, 2^{-a} k mod 3^L)
X_v = cross-branch terms (a != a', same parity).  Checks: (i) the identity by computing diag/cross directly from branch measures,
(ii) spectrum of D on the k-orbit-NON-constant subspace vs the mass ratio, (iii) share of the non-constant part carried by D vs X.
usage: law.bin N theta L vmin vmax [check_v]"""
import sys, numpy as np
path, N, th, L, vmin, vmax = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
chk = int(sys.argv[7]) if len(sys.argv) > 7 else 0
mu = np.fromfile(path, dtype=np.float32); mu = mu/np.float32(np.sum(mu, dtype=np.float64))
lv = {N: mu}
for k in range(N-1, 0, -1): lv[k] = lv[k+1].reshape(3, -1).sum(axis=0, dtype=np.float64).astype(np.float32)
B = 3**L; U0 = [u for u in range(B) if u % 3 == 1]; iu = {u: i for i, u in enumerate(U0)}; nU = len(U0)
ordr = 2*3**(L-1)                                         # order of 2 mod 3^L
w = np.array([(1-th)**2*th**(2*(r-1))/(1 - th**(2*ordr)) for r in range(1, ordr+1)])   # sum_{a = r mod ord} p_a^2
inv2 = pow(2, -1, B)
def Wfull(v, arr=None):
    m = v + L; P = 3**v; src = (lv[m] if arr is None else arr).reshape(B, P)
    Wm = np.zeros((nU, B)); CH = 1 << 17
    for p0 in range(0, P, CH):                             # chunked over y to bound memory
        b = src[:, p0:p0+CH].astype(np.float64)
        bh2 = np.abs(np.fft.fft(b, axis=0))**2             # [k, y]
        u0 = (1 + 3*np.arange(p0, min(P, p0+CH))) % B
        for u in U0: Wm[iu[u]] += bh2[:, u0 == u].sum(axis=1)
    return Wm
# D as a matrix on R^{nU x B}
D = np.zeros((nU*B, nU*B))
for u in U0:
    y0 = (u - 1)//3
    for e in range(3):
        y = (y0 + 3**(L-1)*e) % B
        for r in range(1, ordr+1):
            if (pow(2, r, 3)*y) % 3 != 1: continue
            uy = (pow(2, r, B)*y) % B; ia = pow(inv2, r, B)
            for k in range(B): D[iu[u]*B + k, iu[uy]*B + (ia*k) % B] += w[r-1]
# orbit-constant projector (average over k within each v3 class, per u0)
vk = np.array([L if k == 0 else next(e for e in range(L) if k % 3**(e+1)) for k in range(B)])
Porb = np.zeros((B, B))
for e in range(L+1):
    S = np.where(vk == e)[0]; Porb[np.ix_(S, S)] = 1.0/len(S)
Pf = np.kron(np.eye(nU), Porb); Nf = np.eye(nU*B) - Pf
print(f"theta={th} L={L}: D commutes with orbit projector: |DP-PD| = {np.abs(D@Pf - Pf@D).max():.1e}")
ev_all = np.linalg.eigvals(D); ev_c = np.linalg.eigvals(Pf@D@Pf); ev_n = np.linalg.eigvals(Nf@D@Nf)
top = lambda e, n=6: ' '.join(f"{abs(x):.4f}" for x in sorted(e, key=lambda x: -abs(x))[:n])
print(f"  |eig D| top: {top(ev_all)}\n  on orbit-constant: {top(ev_c)}\n  on non-constant:  {top(ev_n)}")
if chk:                                                   # direct branch check at v = chk: diag(beta) == D W_{chk-1}
    v = chk; m = v + L; M = 3**m; z = np.arange(M, dtype=np.int64); prev = lv[m-1].astype(np.float64)
    diag = np.zeros((nU, B)); tot = np.zeros(M)
    for a in range(1, 80):
        pa = (1-th)*th**(a-1); ok = (pow(2, a, 3)*z) % 3 == 1
        ya = ((pow(2, a, 3*M)*z - 1) % (3*M))//3 % 3**(m-1)
        ba = np.where(ok, pa*prev[ya], 0.0); tot += ba; diag += Wfull(v, ba)
    print(f"  check v={v}: stationarity max|sum beta_a - mu| = {np.abs(tot - lv[m]).max():.2e} (mu max {lv[m].max():.2e});"
          f" |diag - D W_(v-1)| / |diag| = {np.abs(diag.ravel() - D@Wfull(v-1).ravel()).max()/np.abs(diag).max():.2e}")
# left eigenvectors of D on the non-constant subspace: amplitudes of the slow modes
lam, Vr = np.linalg.eig(Nf@D@Nf); Vl = np.linalg.inv(Vr)
order = np.argsort(-np.abs(lam)); sel = [i for i in order if abs(lam[i]) > 1e-9][:8]
print("  slow modes (normalized |lam|*3^1, arg/2pi): " + ' '.join(f"{3*abs(lam[i]):.4f}@{np.angle(lam[i])/2/np.pi:+.4f}" for i in sel))
amp_prev = None
prev = None; nx_prev = None; xm_prev = None
for v in range(vmin, vmax+1):
    Wv = Wfull(v).ravel()
    if prev is not None:
        DW = D@prev; X = Wv - DW
        mr = Wv[np.tile(np.arange(B) != 0, nU)].sum()/prev[np.tile(np.arange(B) != 0, nU)].sum()
        n_prev, n_W, n_DW, n_X = (np.linalg.norm(Nf@x) for x in (prev, Wv, DW, X))
        kn = np.tile(np.arange(B) != 0, nU); xm = X[kn].sum()/Wv[kn].sum()
        if nx_prev is not None:
            print(f"      X rates (mass-normalized): |N X| {n_X/nx_prev/mr:.4f}; X mass share {xm/xm_prev:.4f}")
        nx_prev, xm_prev = n_X, xm
        print(f"v={v:2d}: mass ratio(k!=0) {mr:.4f}; |N W_v|/|N W_v-1| = {n_W/n_prev:.4f} (normalized {n_W/n_prev/mr:.4f});"
              f" |N D W_v-1|/|N W_v-1| = {n_DW/n_prev:.4f}; |N X_v|/|N W_v| = {n_X/n_W:.4f}; cos(N DW, N X) = "
              f"{np.dot(Nf@DW, Nf@X)/max(n_DW*n_X, 1e-300):+.3f}; X share of k!=0 mass {X[np.tile(np.arange(B) != 0, nU)].sum()/Wv[np.tile(np.arange(B) != 0, nU)].sum():.4f}", flush=True)
    amp = Vl[sel] @ (Nf@Wv)
    if amp_prev is not None:
        print("      mode amp ratios x3 (|.|, arg/2pi): " + ' '.join(f"{3*abs(amp[i]/amp_prev[i]):.4f}@{np.angle(amp[i]/amp_prev[i])/2/np.pi:+.3f}" for i in range(0, len(sel), 2)))
    amp_prev = amp
    prev = Wv
