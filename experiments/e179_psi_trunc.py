"""e179 (item 162): truncated relative ratio Psi_trunc(m, J) = max_{1<=j<=J, v3(j)<=m-2} (K_m(T_j) - Q_v + s_{v+1}/2) / S_m, theta = 1/2,
for J = m+1, 3m, 10m.  FFT (all j) for m <= MFFT; direct dot products for MFFT < m <= mmax (J capped at JD there).
Falsified ('H_Psi,trunc well below 3/2') if any restricted Psi > 1.2.  Also prints the H_trunc margin min (Q_v - K_m(T_j)).
usage: law.bin N MFFT mmax JD"""
import sys, numpy as np
path, N, MFFT, mmax, JD = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
mu = np.fromfile(path, dtype=np.float32); mu = mu/np.float32(np.sum(mu, dtype=np.float64))
lv = {N: mu}
for k in range(N-1, 0, -1): lv[k] = lv[k+1].reshape(3, -1).sum(axis=0)
for k in range(mmax+1, N+1): lv.pop(k, None)
del mu
CH = 1 << 22
def Kfft(c):
    M = 3**c; mod = 3*M; p4 = np.empty(M, dtype=np.int64); p4[0] = 1; f = 1
    while f < M:
        n = min(f, M-f); p4[f:f+n] = (p4[:n]*pow(4, f, mod)) % mod; f += n
    nu = lv[c].astype(np.float64)[(p4 - 1)//3 % M]; del p4
    P = np.abs(np.fft.rfft(nu))**2; del nu
    return M*np.fft.irfft(P, n=M)
def Kdir(m, j):
    Mm = 3**m; A = pow(4, j, Mm); C = ((pow(4, j, 3*Mm) - 1)//3) % Mm; v = lv[m]; tot = 0.0
    for a in range(0, Mm, CH):
        x = np.arange(a, min(a+CH, Mm), dtype=np.int64)
        tot += float(np.dot(v[a:a+len(x)].astype(np.float64), v[(A*x + C) % Mm].astype(np.float64)))
    return Mm*tot
Q = {0: 1.0}
for c in range(1, mmax+1):
    tot = 0.0
    for a in range(0, 3**c, CH): w = lv[c][a:a+CH].astype(np.float64); tot += float(w @ w)
    Q[c] = 3**c*tot
s = {c: Q[c]-Q[c-1] for c in range(1, mmax+1)}
v3 = lambda j: 0 if j % 3 else 1 + v3(j//3)
for m in range(2, mmax+1):
    Sm = max(s[c] for c in range(1, m+1)); Js = [m+1, 3*m, 10*m] if m <= MFFT else [m+1, min(3*m, JD)]
    Jmax = max(Js)
    if m <= MFFT:
        K = Kfft(m); Kj = {j: K[j % 3**m] for j in range(1, Jmax+1)}; del K
    else:
        Kj = {j: Kdir(m, j) for j in range(1, Jmax+1) if v3(j) <= m-2}
    out = []; marg = (9, None)
    for J in Js:
        best = (-9, None)
        for j in range(1, J+1):
            v = v3(j)
            if v > m-2: continue
            ps = (Kj[j] - Q[v] + s[v+1]/2)/Sm
            if ps > best[0]: best = (ps, j)
            if Q[v] - Kj[j] < marg[0]: marg = (Q[v] - Kj[j], j)
        out.append(f"J={J}: Psi={best[0]:.4f} (j={best[1]})")
    print(f"m={m:2d}  " + '  '.join(out) + f"   H_trunc min margin Q_v-K = {marg[0]:+.4f} (j={marg[1]})", flush=True)
