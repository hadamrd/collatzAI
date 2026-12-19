"""e154 (item 122): stationary coarse angular profile of conductor shells.
g_c^(d)(r) = sum_{k' unit mod 3^c, k' = r mod 3^d} P^(c)_{k'} / mass_c,  r unit mod 3^d  (uniform = 1/phi(3^d)).
Reports, per d: TV distance of g_c to uniform, TV distance between consecutive shells g_c, g_{c-1}, and the
largest Fourier coefficient of g_c at units-level frequencies (= max over j with v3(j) = c-d.. of S_c(j)/mass_c).
usage: law.bin N theta m [d list, e.g. 2,3,4]"""
import sys, numpy as np
path, N, th, m = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
mu = np.fromfile(path, dtype=np.float32); mu = mu/np.float32(np.sum(mu, dtype=np.float64))
lv = {N: mu}
for k in range(N-1, 0, -1): lv[k] = lv[k+1].reshape(3, -1).sum(axis=0)
M = 3**m; mod = 3*M
p4 = np.empty(M, dtype=np.int64); p4[0] = 1; f = 1
while f < M:
    n = min(f, M-f); p4[f:f+n] = (p4[:n]*pow(4, f, mod)) % mod; f += n
nu = lv[m].astype(np.float64)[(p4 - 1)//3 % M]; del p4
P = np.abs(np.fft.fft(nu))**2; del nu
print(f"theta={th} m={m}")
DS = tuple(int(x) for x in sys.argv[5].split(',')) if len(sys.argv) > 5 else (3, 4, 5)
for d in DS:
    D = 3**d; units = np.arange(D) % 3 != 0; nu_ = units.sum(); prev = None; rows = []
    for c in range(d, m+1):
        kp = np.arange(1, 3**c); kp = kp[kp % 3 != 0]
        w = P[kp*3**(m-c)]
        g = np.bincount(kp % D, weights=w, minlength=D)[units]; g /= g.sum()
        tvu = 0.5*np.abs(g - 1/nu_).sum()
        tvp = 0.5*np.abs(g - prev).sum() if prev is not None else float('nan')
        rot = ''
        if prev is not None:                             # best unit rotation r -> a r mod 3^d
            ru = np.arange(D)[units]; pos = {int(x): i for i, x in enumerate(ru)}
            best = (9, None)
            for a in ru:
                perm = np.array([pos[int(a*x % D)] for x in ru])
                tv = 0.5*np.abs(g - prev[perm]).sum()
                if tv < best[0]: best = (tv, int(a))
            rot = f" rotTV {best[0]:.4f}(a={best[1]})"
        rows.append(f"c={c}: TV(unif) {tvu:.4f} TV(prev) {tvp:.4f}{rot}")
        prev = g
    print(f" d={d} ({nu_} cells): " + ' | '.join(rows[-8:]), flush=True)
    print(f"   d={d} TV(unif) series c={d}..{m}: " + ' '.join(r.split('TV(unif) ')[1].split(' ')[0] for r in rows), flush=True)
    if d == 4:
        top = np.argsort(-prev)[:6]; r = np.arange(D)[units]
        print("   limiting-shell d=4 profile, top cells r:g*phi = " + ' '.join(f"{int(r[i])}:{prev[i]*nu_:.3f}" for i in top) +
              "; bottom " + ' '.join(f"{int(r[i])}:{prev[i]*nu_:.3f}" for i in np.argsort(prev)[:4]))
