"""e186 (item 183): A(c,d) = max_{j' unit} S_c(3^{c-d} j')/s_c via the item-129 twisted duality, with no level-c FFT.
g_c^(d)(r) ∝ sum_cols bh2[(C r u0(col)^{-1}) mod 3^d, col], with bh2 = |FFT over the top d digits of lv[c].reshape(3^d, 3^v)|^2,
u0(col) = (1 + 3 col) mod 3^d, C = eps^{-1}, eps = (4^(3^v) - 1)/3^(v+1) mod 3^d (clean regime v = c - d >= d - 1).
A = max over units j of Re FFT(g)[j] (g is symmetric under r -> -r).  Column-chunked: memory ~ |lv| + O(3^d * CH).
usage: law.bin N "c:dmin:dmax,c:dmin:dmax,..."  (processes c in descending order, freeing levels as it goes)"""
import sys, numpy as np
path, N = sys.argv[1], int(sys.argv[2])
jobs = sorted([tuple(int(x) for x in p.split(':')) for p in sys.argv[3].split(',')], reverse=True)
mu = np.fromfile(path, dtype=np.float32); mu /= np.float32(np.sum(mu, dtype=np.float64))
lv = {N: mu}; del mu
for k in range(N-1, min(c for c, _, _ in jobs) - 1, -1): lv[k] = lv[k+1].reshape(3, -1).sum(axis=0)
CHB = 1 << 22                                                     # complex entries per chunk
for c, dmin, dmax in jobs:
    for d in range(dmin, dmax+1):
        v = c - d
        if v < d - 1: print(f"c={c} d={d}: outside clean regime, skipped"); continue
        B = 3**d; P = 3**v; src = lv[c].reshape(B, P)
        eps = ((pow(4, 3**v, 3**(v+1+d)) - 1)//3**(v+1)) % B; C = pow(eps, -1, B)
        R = np.array([r for r in range(B) if r % 3], dtype=np.int64)
        inv = np.zeros(B, dtype=np.int64)
        for u in range(1, B, 3): inv[u] = pow(u, -1, B)
        g = np.zeros(len(R)); CH = max(1, CHB // B)
        for p0 in range(0, P, CH):
            cols = np.arange(p0, min(P, p0+CH))
            bh2 = np.abs(np.fft.fft(src[:, p0:p0+CH].astype(np.float64), axis=0))**2      # (B, ncols)
            ui = inv[(1 + 3*cols) % B]                                                    # (ncols,)
            idx = (C*R[:, None] % B)*ui[None, :] % B                                       # (|R|, ncols)
            g += np.take_along_axis(bh2, idx, axis=0).sum(axis=1)
        g /= g.sum(); gf = np.zeros(B); gf[R] = g
        ch = np.fft.fft(gf).real; A = ch[R].max(); jb = int(R[np.argmax(ch[R])])
        tv = 0.5*np.abs(g - 1/len(g)).sum()
        print(f"c={c} d={d} v={v}: A={A:.6e} (j'={jb}) TV={tv:.5f}", flush=True)
    if c in lv and c != min(cc for cc, _, _ in jobs): del lv[c]
