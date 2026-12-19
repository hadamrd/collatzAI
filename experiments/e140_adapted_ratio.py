"""e140 (queue item 101): A2-adapted ladder comparison in its meaningful regime (theta < 1/2, A2 > 1).
ratio_m(j) = K_m(T_j) / (Q_{v3(j)} * A2^{m - v3(j)}),  m = v3(j)+1..N.  Pre-registered: non-increasing in m for m >= 9.
Also reports ratio of successive K_m(T_j) (empirical growth rate) vs A2.  usage: law.bin N theta"""
import sys, numpy as np
path, N, th = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
A2 = 3*(1-th)/(1+th)
mu = np.fromfile(path, dtype=np.float32); mu = mu/np.float32(np.sum(mu, dtype=np.float64))
lv = {N: mu}
for m in range(N-1, 0, -1): lv[m] = lv[m+1].reshape(3, -1).sum(axis=0)
CH = 1 << 22
def K(m, A, C):
    v = lv[m]; M = len(v); tot = 0.0
    for s0 in range(0, M, CH):
        x = np.arange(s0, min(M, s0 + CH), dtype=np.int64)
        tot += np.dot(v[s0:s0 + len(x)].astype(np.float64), v[(A*x + C) % M].astype(np.float64))
    return M*tot
v3 = lambda j: 0 if j % 3 else 1 + v3(j//3)
Q = {0: 1.0}; Q.update({m: K(m, 1, 0) for m in range(1, N+1)})
print(f"theta={th} A2={A2:.5f}  Q_N/Q_(N-1)={Q[N]/Q[N-1]:.5f}")
js = [int(a) for a in sys.argv[4].split(',')] if len(sys.argv) > 4 else [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 18, 27, 54, 81]
worst = (0, None, None); incr = []
for j in js:
    v = v3(j)
    if v >= N: continue
    r, k = {}, {}
    for m in range(v+1, N+1):
        M3 = 3**m; A = pow(4, j, M3); C = ((pow(4, j, 3*M3) - 1)//3) % M3
        k[m] = K(m, A, C); r[m] = k[m]/(Q[v]*A2**(m-v))
    mx = max(r, key=r.get)
    if r[mx] > worst[0]: worst = (r[mx], j, mx)
    late = [m for m in r if m >= 10 and m-1 in r and m-1 >= 9 and r[m] > r[m-1] + 1e-7]
    if late: incr.append((j, late))
    tail = ' '.join(f"{r[m]:.4f}" for m in sorted(r)[-6:])
    gr = ' '.join(f"{k[m]/k[m-1]:.4f}" for m in sorted(k)[-4:] if m-1 in k)
    print(f"j={j:3d} v={v}: max ratio {r[mx]:.5f} at m={mx}; last ratios {tail}; K growth {gr}", flush=True)
print(f"theta={th}: max ratio {worst[0]:.5f} (j={worst[1]}, m={worst[2]}); increasing at m>=10: {incr if incr else 'none'}")
