"""e168 (item 142, rescoped): which resolutions d = c - v carry the clean-regime excess K_m(T_j) - Q_v (v3(j) = v, m <= 2v+1)?
K_m(T_j) = (3Q_v - Q_{v+1})/2 + sum_{c=v+2}^{m} S_c(j),  S_c(j) = K_c(T_j) - K_{c-1}(T_j)  (items 109, 118).
For each (v, m): all j = 3^v j' (3 ∤ j', j' mod 3^(m-v)); report the worst excess, its per-d shell contributions, and over the top-20 j
the mean share of the positive excess carried by each d.  usage: law.bin N theta "v:m,v:m,..." """
import sys, numpy as np
path, N, th = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]); pairs = [tuple(int(x) for x in p.split(':')) for p in sys.argv[4].split(',')]
mu = np.fromfile(path, dtype=np.float32); mu = mu/np.float32(np.sum(mu, dtype=np.float64))
lv = {N: mu}
for k in range(N-1, 0, -1): lv[k] = lv[k+1].reshape(3, -1).sum(axis=0)
mmax = max(m for _, m in pairs)
Q = {0: 1.0}; K = {0: np.array([1.0])}
for c in range(1, mmax+1):
    M = 3**c; mod = 3*M; p4 = np.empty(M, dtype=np.int64); p4[0] = 1; f = 1
    while f < M:
        n = min(f, M-f); p4[f:f+n] = (p4[:n]*pow(4, f, mod)) % mod; f += n
    nu = lv[c].astype(np.float64)[(p4 - 1)//3 % M]; del p4
    Fh = np.fft.rfft(nu); K[c] = M*np.fft.irfft(np.abs(Fh)**2, n=M); del Fh, nu
    Q[c] = K[c][0]
for v, m in pairs:
    jp = np.arange(1, 3**(m-v)); jp = jp[jp % 3 != 0]; j = 3**v*jp
    S = np.array([K[c][j % 3**c] - K[c-1][j % 3**(c-1)] for c in range(v+2, m+1)])   # [d-2, j]
    base = (Q[v] - Q[v+1])/2
    exc = base + S.sum(axis=0)
    chk = np.abs(exc - (K[m][j % 3**m] - Q[v])).max()
    iw = int(np.argmax(exc))
    print(f"v={v} m={m}: identity check {chk:.1e}; #j={len(j)}; #violations={int((exc > 0).sum())}; worst excess {exc[iw]:+.5f} at j={int(j[iw])};"
          f" base (Q_v-Q_v+1)/2 = {base:+.5f}")
    print("   worst-j shell contributions by d: " + ' '.join(f"d{d}:{S[d-2, iw]:+.4f}" for d in range(2, m-v+1)))
    top = np.argsort(-exc)[:20]; Sp = S[:, top]
    print("   top-20 mean S by d:              " + ' '.join(f"d{d}:{Sp[d-2].mean():+.4f}" for d in range(2, m-v+1)))
    print("   all-j  max S by d:               " + ' '.join(f"d{d}:{S[d-2].max():+.6f}" for d in range(2, m-v+1)), flush=True)
