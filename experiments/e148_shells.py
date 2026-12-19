"""e148 (item 110): conductor-shell decomposition of K_m(T_j) (all regimes).
nuhat on Z/3^m (log coordinate u = 4^i);  shell c = {k : v3(k) = m - c} (conductor 3^c), mass_c = Q_c - Q_{c-1}.
K_m(T_j) = sum_c S_c(j),  S_c(j) = (1/M) sum_{k in shell c} |nuhat_k|^2 cos(2 pi k j / M) * M ... normalized so sum_{c<=v} S_c = Q_v,
S_{v+1}(j) = -(Q_{v+1}-Q_v)/2 exactly, and S_c(j) depends on j mod 3^c.  usage: law.bin N theta m j1,j2,..."""
import sys, numpy as np
path, N, th, m = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]); js = [int(x) for x in sys.argv[5].split(',')]
mu = np.fromfile(path, dtype=np.float32); mu = mu/np.float32(np.sum(mu, dtype=np.float64))
lv = {N: mu}
for k in range(N-1, 0, -1): lv[k] = lv[k+1].reshape(3, -1).sum(axis=0)
M = 3**m; mod = 3*M
p4 = np.empty(M, dtype=np.int64); p4[0] = 1; f = 1
while f < M:
    n = min(f, M-f); p4[f:f+n] = (p4[:n]*pow(4, f, mod)) % mod; f += n
nu = lv[m].astype(np.float64)[(p4 - 1)//3 % M]
P = np.abs(np.fft.fft(nu))**2                        # K(j) = (1/M) * M * sum_k P_k e^{2 pi i k j/M} / M ... -> K(j) = sum_k P_k cos(.)/M * M/M
k = np.arange(M); vk = np.zeros(M, dtype=np.int64); x = k.copy()
for _ in range(m+1):
    msk = (x % 3 == 0) & (x != 0); vk[msk] += 1; x[msk] //= 3
vk[0] = m; cond = m - vk                              # conductor exponent c
Q = {c: P[cond <= c].sum() for c in range(m+1)}      # with normalization K(j) = sum_k P_k cos(2pi kj/M): K(0) = Q_m
def v3(n):
    r = 0
    while n % 3 == 0: n //= 3; r += 1
    return r
print(f"theta={th} m={m}: Q_c (shell-normalized) = " + ' '.join(f"{Q[c]:.4f}" for c in range(0, m+1, 2)))
for j in js:
    v = v3(j); cosv = np.cos(2*np.pi*k*(j % M)/M)
    S = {c: float(np.sum(P[cond == c]*cosv[cond == c])) for c in range(m+1)}
    assert abs(sum(S[c] for c in range(v+1)) - Q[v]) < 1e-9 and abs(S[v+1] + (Q[v+1]-Q[v])/2) < 1e-9
    deep = {c: S[c] for c in range(v+2, m+1)}
    print(f"j={j:6d} v={v}: K={sum(S.values()):.5f}  Q_v={Q[v]:.5f}  margin={Q[v]-sum(S.values()):+.5f}  threshold (Q_v+1-Q_v)/2={(Q[v+1]-Q[v])/2:.4f}  "
          f"sum deep shells={sum(deep.values()):+.4f}; deep S_c (c=v+2..m): " + ' '.join(f"{deep[c]:+.3f}" for c in deep), flush=True)
