"""e129 (queue item 74): Prony estimate of the slow rate in x_m = K_m(4Z+1) and in R_m.
Increments d_m = x_m - x_{m-1} are fitted as a r1^m + b r2^m on sliding windows of 4 consecutive d's
(linear prediction d_{m+2} = s d_{m+1} - p d_m; roots of z^2 - s z + p).  int32 indices to stay under cap.
usage: law.bin N theta [f32]"""
import sys, numpy as np
path, N, th = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
F32 = len(sys.argv) > 4 and sys.argv[4] == "f32"          # float32 storage, float64 accumulation (N = 17 under cap)
mu = np.fromfile(path, dtype=np.float32)
mu = mu/np.float32(np.sum(mu, dtype=np.float64)) if F32 else mu.astype(np.float64)/np.sum(mu, dtype=np.float64)
A2 = 3*(1-th)/(1+th)
lv = {}; nu = mu
for m in range(N, 0, -1): lv[m] = nu; nu = nu.reshape(3, -1).sum(axis=0)
del mu, nu
def K(m, A, C):
    M = 3**m; tot = 0.0; CH = 1 << 22                    # chunked gather keeps peak memory low
    for s0 in range(0, M, CH):
        x = np.arange(s0, min(M, s0 + CH), dtype=np.int64)
        tot += np.dot(lv[m][s0:s0 + len(x)].astype(np.float64), lv[m][(A*x + C) % M].astype(np.float64))
    return M*tot
Q = {m: K(m, 1, 0) for m in range(1, N+1)}
seqs = {'K(4Z+1)': np.array([K(m, 4, 1) for m in range(4, N+1)]),
        'R': np.array([Q[m] - A2*Q[m-1] for m in range(4, N+1)])}
for name, x in seqs.items():
    d = np.diff(x); ms = np.arange(5, N+1)
    print(f"theta={th} {name}: last={x[-1]:.6f}; d_m(m=5..{N}) = " + ' '.join(f"{v:+.2e}" for v in d), flush=True)
    for i in range(len(d)-6, len(d)-3):
        a, b, c, e = d[i:i+4]
        try: s_, mp = np.linalg.solve(np.array([[b, -a], [c, -b]]), np.array([c, e]))
        except np.linalg.LinAlgError: continue
        roots = np.roots([1, -s_, mp])
        print(f"   window m={ms[i]}..{ms[i+3]}: roots " + ', '.join(f"{r:.4f}" if abs(np.imag(r)) < 1e-12 else f"{r.real:.3f}{r.imag:+.3f}i" for r in sorted(roots, key=lambda z: -abs(z))))
    print(f"   one-mode ratios d_m/d_(m-1), last 5: " + ' '.join(f"{v:.4f}" for v in (d[1:]/d[:-1])[-5:]))
