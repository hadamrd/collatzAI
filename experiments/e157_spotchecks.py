"""e157 (item 126): falsification-first spot checks of the PROVED identities of items 103-124, random j/c/k' (seed 157).
 1 Q_v = mean of K_m(T_j) over j in 3^v Z/3^m                         (item 110)
 2 first separation 2 K_{v+1}(T_j) = 3 Q_v - Q_{v+1}, v3(j) = v        (item 105)
 3 shell level-independence P_m(3^(m-c) k') = P_c(k')                  (item 123)
 4 shell sum S_c(j) (level-m shell c) = K_c(T_j) - K_{c-1}(T_j)        (items 118/119)
 5 zero-sum children sum_t S_c(j + t 3^(c-1)) = 0                      (item 119)
 6 overlap formula R_n = sum_{j>=1} w_j K_{n-1}(T_j), R_n = Q_n - A2 Q_{n-1}, w_j = ct theta^(2j)   (item 120 form)
 7 shell identity R_{c+1} - R_c = sum_{shell c} P h_theta(phi)          (items 118/120)
usage: law.bin N theta m"""
import sys, numpy as np
path, N, th, m = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
rng = np.random.default_rng(157)
A2 = 3*(1-th)/(1+th); ct, t2 = 6*(1-th)/(1+th), th*th
mu = np.fromfile(path, dtype=np.float32); mu = mu/np.float32(np.sum(mu, dtype=np.float64))
lv = {N: mu}
for k in range(N-1, 0, -1): lv[k] = lv[k+1].reshape(3, -1).sum(axis=0)
Q = {0: 1.0}
for k in range(1, m+1): v = lv[k].astype(np.float64); Q[k] = len(v)*np.dot(v, v)
def v3(n):
    e = 0
    while n % 3 == 0 and n: n //= 3; e += 1
    return e
K, P = {}, {}
for n in range(1, m+1):
    M = 3**n; mod = 3*M; p4 = np.empty(M, dtype=np.int64); p4[0] = 1; f = 1
    while f < M:
        r = min(f, M-f); p4[f:f+r] = (p4[:r]*pow(4, f, mod)) % mod; f += r
    nu = lv[n].astype(np.float64)[(p4 - 1)//3 % M]
    F = np.fft.fft(nu); P[n] = np.abs(F)**2; P[n] *= Q[n]/P[n].sum()
    K[n] = M*np.fft.ifft(np.abs(F)**2).real          # K[n][j] = 3^n sum_i nu(i) nu(i+j)
K[0] = np.array([1.0]); P[0] = np.array([1.0])
err = {}
def rec(name, e): err[name] = max(err.get(name, 0.0), abs(e))
for _ in range(30):
    n = int(rng.integers(2, m+1)); v = int(rng.integers(0, n))
    rec('1 Q_v subgroup mean', K[n][::3**v].mean() - Q[v])
    if v+1 <= m:
        j = 3**v*int(rng.choice([t for t in range(1, 3**(m-v)) if t % 3]))
        rec('2 first separation', 2*K[v+1][j % 3**(v+1)] - (3*Q[v] - Q[v+1]))
    c = int(rng.integers(1, n+1)); kp = int(rng.choice([t for t in range(1, 3**c) if t % 3]))
    rec('3 shell level-indep', P[n][kp*3**(n-c)] - P[c][kp])
    kk = np.arange(1, 3**c); kk = kk[kk % 3 != 0]; jj = int(rng.integers(0, 3**n))
    S = np.sum(P[n][kk*3**(n-c)]*np.cos(2*np.pi*kk*jj/3**c))
    rec('4 shell = K_c - K_c-1', S - (K[c][jj % 3**c] - K[c-1][jj % 3**(c-1)]))
    if c >= 2:
        sc = lambda x: K[c][x % 3**c] - K[c-1][x % 3**(c-1)]
        rec('5 zero-sum children', sum(sc(jj + t*3**(c-1)) for t in range(3)))
for n in range(2, m+1):                                 # 6: periodic in j mod 3^(n-1): sum_r w_{j+rM} = ct t2^j/(1-t2^M)
    M = 3**(n-1); j = np.arange(M); wj = ct*t2**np.where(j == 0, M, j)/(1 - t2**M)
    rec('6 overlap formula', np.sum(wj*K[n-1]) - (Q[n] - A2*Q[n-1]))
h = lambda ph: ct*np.real(t2*np.exp(1j*ph)/(1 - t2*np.exp(1j*ph)))
for c in range(1, m):
    kk = np.arange(1, 3**c); kk = kk[kk % 3 != 0]
    rho = np.sum(P[m][kk*3**(m-c)]*h(2*np.pi*kk/3**c))
    rec('7 shell identity', rho - ((Q[c+1] - A2*Q[c]) - (Q[c] - A2*Q[c-1])))
print(f"theta={th} m={m} (law {path.split(chr(92))[-1]}), max |error| over random draws (float32 law, float64 arithmetic):")
for k2 in sorted(err): print(f"  {k2:26s} {err[k2]:.2e}")
