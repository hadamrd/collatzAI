"""e172 (item 153): exhaustive scan of the relative shell ratio at theta = 1/2.
Psi(j,m) = (K_m(T_j) - Q_v + s_{v+1}/2) / S_m,  v = v3(j) <= m-2,  s_c = Q_c - Q_{c-1},  S_m = max_{c<=m} s_c.
H_Psi (item 151): sup Psi < 3/2  =>  sup s < infinity.  Pre-registered falsification of 'Psi well below 3/2':
sup Psi > 1.2, or growth in m that extrapolates past 1.5 by m ~ 30.
Streams one level at a time (only K_m is held).  usage: law.bin N theta mmax"""
import sys, numpy as np
path, N, th, mmax = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
mu = np.fromfile(path, dtype=np.float32); mu = mu/np.float32(np.sum(mu, dtype=np.float64))
lv = {N: mu}
for k in range(N-1, 0, -1): lv[k] = lv[k+1].reshape(3, -1).sum(axis=0)
del mu
for k in range(mmax+1, N+1): del lv[k]      # only levels <= mmax are needed (memory)
def Kc(c):
    M = 3**c; mod = 3*M; p4 = np.empty(M, dtype=np.int64); p4[0] = 1; f = 1
    while f < M:
        n = min(f, M-f); p4[f:f+n] = (p4[:n]*pow(4, f, mod)) % mod; f += n
    nu = lv[c].astype(np.float64)[(p4 - 1)//3 % M]; del p4
    Fh = np.fft.rfft(nu); del nu
    P = np.abs(Fh)**2; del Fh
    out = M*np.fft.irfft(P, n=M); del P
    return out
import os
A2 = 3*(1-th)/(1+th); GAD = max(A2, 1.0) if os.environ.get('E172_ADAPT') else 1.0
Q = {0: 1.0}
for c in range(1, mmax+1):
    lvc = lv[c].astype(np.float64); Q[c] = 3**c*float(np.dot(lvc, lvc)); del lvc
s = {c: Q[c]-Q[c-1] for c in range(1, mmax+1)}
print("s_c:", ' '.join(f"{s[c]:.5f}" for c in range(1, mmax+1)))
for m in range(2, mmax+1):
    K = Kc(m); M = 3**m
    assert abs(K[0]-Q[m]) < 1e-6*Q[m], (K[0], Q[m])
    Sm = max(s[c] for c in range(1, m+1))
    best = (-9, None, None); perv = []; exmax = (-9, None, None)
    for v in range(0, m-1):
        jp = np.arange(1, 3**(m-v)); jp = jp[jp % 3 != 0]; j = 3**v*jp
        num = K[j] - Q[v] + s[v+1]/2
        i = int(np.argmax(num)); ps = num[i]/Sm
        perv.append(f"v{v}:{ps:.3f}")
        if ps > best[0]: best = (ps, int(j[i]), v)
        if GAD == 1.0: ex, jx = num[i] - s[v+1]/2, int(j[i])   # = max_j K_m(T_j) - Q_v at this v (same argmax)
        else:                                                    # theta-adapted comparison of item 103 (g = A2 > 1)
            ad = K[j] - Q[v]*GAD**(m-v); ia = int(np.argmax(ad)); ex, jx = float(ad[ia]), int(j[ia])
        if ex > exmax[0]: exmax = (ex, jx, v)
    del K
    print(f"m={m:2d} S_m={Sm:.4f}  sup Psi={best[0]:.4f} at j={best[1]} (v={best[2]})   max excess K-Q_v={exmax[0]:+.5f} (j={exmax[1]}, v={exmax[2]})"
          f"   per-v Psi: " + ' '.join(perv), flush=True)
