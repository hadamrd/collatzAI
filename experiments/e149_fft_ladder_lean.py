"""e149 (item 111): memory-lean version of e147 (exhaustive ladder scan via one FFT) for m = 15, 16.
Law file is read in plain chunks (no memory map) and coarse-grained while streaming; nu, FFT and autocorrelation in float32/complex64;
log-coordinate indices z_i = (4^i - 1)/3 mod 3^m built in chunks (int32 storage); per-v minima over strided views.
K_m(T_j) = 3^m sum_i nu(i) nu(i+j);  bound Q_v g^(m-v);  Q_v computed from the coarse laws (float64 accumulation).
usage: law.bin N theta m [m2 ...]"""
import sys, time, numpy as np
path, N, th = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]); ms = [int(x) for x in sys.argv[4:]]
A2 = 3*(1-th)/(1+th); g = max(A2, 1.0)
L3 = 3**N; C = 1 << 22; mmax = max(ms)
def read(off, cnt):                               # chunked plain reads (no memory map)
    return np.fromfile(path, dtype=np.float32, count=cnt, offset=4*off)
tot = sum(float(np.sum(read(s, min(C, L3 - s)), dtype=np.float64)) for s in range(0, L3, C))
# coarse-grain straight from the file to level mmax: level-mmax cell x sums entries x + 3^mmax * t, t < 3^(N-mmax)
Mt = 3**mmax; cur = np.zeros(Mt, dtype=np.float64)
for t in range(3**(N - mmax)):
    for s in range(0, Mt, C):
        e = min(Mt, s + C); cur[s:e] += read(t*Mt + s, e - s)
laws = {mmax: (cur/tot).astype(np.float32)}; del cur
for k in range(mmax-1, 0, -1): laws[k] = laws[k+1].reshape(3, -1).sum(axis=0, dtype=np.float64).astype(np.float32)
Q = {}
for k in range(1, mmax+1):
    v = laws[k]; Q[k] = len(v)*sum(float(np.dot(v[s:s+C].astype(np.float64), v[s:s+C].astype(np.float64))) for s in range(0, len(v), C))
for k in list(laws):
    if k not in ms: del laws[k]
lvl = mmax
def autocorr(nu, R=9):
    """c_j = sum_i nu_i nu_{i+j} (cyclic) via a radix-R split: R sub-FFTs of length M/R, so no full-length FFT plan."""
    M = len(nu); L = M//R; k0 = np.arange(L, dtype=np.float64)
    Y = [np.fft.fft(nu[d::R]).astype(np.complex64) for d in range(R)]           # Y_d = FFT_L(x[d::R])
    for d in range(1, R): Y[d] *= np.exp(-2j*np.pi*d*k0/M).astype(np.complex64)  # twiddle e^{-2 pi i d k0/M}
    P = np.empty((R, L), dtype=np.float32)                                       # P[b, k0] = |X_{k0 + L b}|^2
    for b in range(R):
        X = np.zeros(L, dtype=np.complex64)
        for d in range(R): X += np.complex64(np.exp(-2j*np.pi*d*b/R))*Y[d]
        P[b] = X.real**2 + X.imag**2
    del Y, X
    c = np.empty(M, dtype=np.float32)
    for r in range(R):                                                           # c[r::R] = (1/R) Re ifft_L(H_r)
        G = np.zeros(L, dtype=np.complex64)
        for b in range(R): G += np.complex64(np.exp(2j*np.pi*r*b/R))*P[b]
        G *= np.exp(2j*np.pi*r*k0/M).astype(np.complex64)
        c[r::R] = (np.fft.ifft(G).real/R).astype(np.float32)
    return c
Q[0] = 1.0
print(f"theta={th} A2={A2:.4f} g={g:.4f}  Q_m: " + ' '.join(f"{Q[k]:.5f}" for k in range(lvl+1)), flush=True)
for m in ms:
    t0 = time.time(); M = 3**m
    z = np.empty(M, dtype=np.int32); z[0] = 0; f = 1                  # z_{i+f} = 4^f z_i + (4^f - 1)/3 mod 3^m
    while f < M:
        n = min(f, M - f); a = pow(4, f, M); b = ((pow(4, f, 3*M) - 1)//3) % M; C = 1 << 22
        for s in range(0, n, C):
            e = min(n, s + C)
            z[f+s:f+e] = ((z[s:e].astype(np.int64)*a + b) % M).astype(np.int32)
        f += n
    nu = laws[m][z]; del z
    if m != max(ms): del laws[m]
    Kj = autocorr(nu); del nu
    Kj *= np.float32(M)
    assert Kj.dtype == np.float32
    per = []; nviol = 0; jmin = None
    for v in range(0, m):
        step = 3**v; sub = Kj[step::step]                                # j = step*k, k = 1..3^(m-v)-1
        bnd = Q[v]*g**(m-v)
        best = (np.inf, None)
        for r in (0, 1):                                                  # k = 3t+1, 3t+2  <=>  sub index 3t, 3t+1
            view = sub[r::3]
            i = int(np.argmax(view)); mg = bnd - float(view[i])
            if mg < best[0]: best = (mg, step*(3*i + r + 1))
            bad = np.nonzero(view > bnd + 1e-6)[0]
            nviol += len(bad)
            if len(bad):
                jj = step*(3*int(bad[0]) + r + 1)
                jmin = jj if jmin is None else min(jmin, jj)
        per.append(f"v{v}:{best[0]:+.5f}@{best[1]}")
    print(f"m={m} ({time.time()-t0:.0f}s) #viol={nviol}/{M-1} smallest violating j={jmin}: " + ' '.join(per), flush=True)
    del Kj
