"""e150 (item 112): fixed-j deep-shell tail.  Shell contributions are level-independent (coarse-graining z mod 3^(m-1) is
i mod 3^(m-1) in the log coordinate u = 4^i), so S_m(j) = K_m(T_j) - K_{m-1}(T_j): the deep-shell sum IS the m-increment.
For fixed j: is sum_m S_m(j) convergent (geometric tail) or log-divergent (S_m ~ 1/m)?  Also a_m(j) = S_m(j)/R_m, where
R_m = Q_m - A2 Q_{m-1}... (here the raw shell mass Q_m - Q_{m-1}), the mean cosine on shell m (0 for a uniform shell spectrum).
usage: law.bin N theta MMAX j1,j2,..."""
import sys, numpy as np
path, N, th, MMAX = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]); js = [int(x) for x in sys.argv[5].split(',')]
L3 = 3**N; C = 1 << 22
def read(off, cnt): return np.fromfile(path, dtype=np.float32, count=cnt, offset=4*off)
tot = sum(float(np.sum(read(s, min(C, L3 - s)), dtype=np.float64)) for s in range(0, L3, C))
Mt = 3**MMAX; cur = np.zeros(Mt, dtype=np.float64)
for t in range(3**(N - MMAX)):
    for s in range(0, Mt, C):
        e = min(Mt, s + C); cur[s:e] += read(t*Mt + s, e - s)
lv = {MMAX: (cur/tot).astype(np.float32)}; del cur
for k in range(MMAX-1, 0, -1): lv[k] = lv[k+1].reshape(3, -1).sum(axis=0, dtype=np.float64).astype(np.float32)
def K(m, A, Cc):
    v = lv[m]; M = len(v); t = 0.0
    for s in range(0, M, C):
        x = np.arange(s, min(M, s + C), dtype=np.int64)
        t += float(np.dot(v[s:s+len(x)].astype(np.float64), v[(A*x + Cc) % M].astype(np.float64)))
    return M*t
Q = {0: 1.0}; Q.update({m: K(m, 1, 0) for m in range(1, MMAX+1)})
print(f"theta={th}: shell masses Q_m - Q_(m-1): " + ' '.join(f"{Q[m]-Q[m-1]:.4f}" for m in range(1, MMAX+1)))
for j in js:
    Km = {0: 1.0}
    for m in range(1, MMAX+1):
        Mm = 3**m; Km[m] = K(m, pow(4, j, Mm), ((pow(4, j, 3*Mm) - 1)//3) % Mm)
    S = {m: Km[m] - Km[m-1] for m in range(1, MMAX+1)}
    a = {m: S[m]/(Q[m] - Q[m-1]) for m in range(1, MMAX+1)}
    tail = [m for m in range(MMAX-5, MMAX+1)]
    rat = ' '.join(f"{S[m]/S[m-1]:.3f}" if abs(S[m-1]) > 1e-9 else 'nan' for m in tail[1:])
    mS = ' '.join(f"{m*S[m]:+.4f}" for m in tail)
    print(f"j={j:3d}: K_m = " + ' '.join(f"{Km[m]:.5f}" for m in range(MMAX-6, MMAX+1)) +
          f"\n      S_m (m={tail[0]}..{MMAX}) = " + ' '.join(f"{S[m]:+.5f}" for m in tail) +
          f"\n      mean cos a_m = " + ' '.join(f"{a[m]:+.4f}" for m in tail) + f";  S_m/S_(m-1) = {rat};  m*S_m = {mS}", flush=True)
