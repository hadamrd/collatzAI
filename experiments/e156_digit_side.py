"""e156 (item 125): digit-side form of the rotating stationary profile.
Clean regime (item 109): z = y + 3^v t, t in Z/3^L top block, s(y) = eps (1+3y) mod 3^L depends on u0 = 1+3y mod 3^L.
W_v(u0, k) = sum_{y : 1+3y = u0 mod 3^L} |bhat_k(y)|^2   (k in Z/3^L, DFT of t -> mu_{v+L}(y + 3^v t)), normalized to total 1
over k != 0.  Test stationarity up to relabelling: min over units a (in 1+3Z/3^L) and b (units mod 3^L) of
TV( W_v(a u0, b k), W_{v-1}(u0, k) ).  usage: law.bin N theta L vmin vmax"""
import sys, numpy as np
path, N, th, L, vmin, vmax = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
mu = np.fromfile(path, dtype=np.float32); mu = mu/np.float32(np.sum(mu, dtype=np.float64))
lv = {N: mu}
for k in range(N-1, 0, -1): lv[k] = lv[k+1].reshape(3, -1).sum(axis=0)
B = 3**L
U0 = [u for u in range(B) if u % 3 == 1]                 # low-digit classes u0 = 1+3y mod 3^L
KS = [k for k in range(1, B)]                            # nonzero top-block frequencies
def W(v):
    m = v + L; P = 3**v
    b = lv[m].astype(np.float64).reshape(B, P).T          # b[y, t]
    bh2 = np.abs(np.fft.fft(b, axis=1))**2               # |bhat_k(y)|^2
    u0 = (1 + 3*np.arange(P)) % B
    Wm = np.zeros((B, B))
    for u in U0: Wm[u] = bh2[u0 == u].sum(axis=0)
    Wm[:, 0] = 0; return Wm/Wm.sum()
prev = None
au = U0; bu = [k for k in range(B) if k % 3]
for v in range(vmin, vmax+1):
    Wv = W(v)
    if prev is not None:
        plain = 0.5*np.abs(Wv - prev).sum(); best = (9, None, None)
        r = np.arange(B)
        for a in au:
            for bb in bu:
                X = Wv[(a*r) % B][:, (bb*r) % B]          # X[u0, k] = Wv[a u0, b k]
                tv = 0.5*np.abs(X - prev).sum()
                if tv < best[0]: best = (tv, a, bb)
        rowm = Wv.sum(axis=1, keepdims=True); unif = np.where(np.arange(B) == 0, 0, 1.0)[None, :]*rowm/(B-1)
        tvu = 0.5*np.abs(Wv - unif).sum()
        # invariance of W_v itself under k -> 2k (if W_inf were 2-invariant, plain TV -> 0 too)
        r2 = np.arange(B); inv2 = 0.5*np.abs(Wv[:, (2*r2) % B] - Wv).sum()
        kk = np.arange(B); vk = np.array([L if k == 0 else next(e for e in range(L) if k % 3**(e+1)) for k in kk])
        orb = np.zeros_like(Wv)
        for e in range(L+1):
            msk = vk == e; orb[:, msk] = Wv[:, msk].mean(axis=1, keepdims=True)
        tvo = 0.5*np.abs(Wv - orb).sum()
        print(f"v={v:2d} L={L}: TV(W_v, v3-orbit avg) {tvo:.4f}; TV(W_v, k-uniform) {tvu:.4f}; TV(W_v o (k->2k), W_v) {inv2:.4f}; TV(W_v, W_v-1) plain {plain:.4f}; best relabel TV {best[0]:.4f} at a={best[1]} (u0 -> a u0), b={best[2]} (k -> b k)", flush=True)
    prev = Wv
