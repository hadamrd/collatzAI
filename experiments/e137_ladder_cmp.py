"""e137 (queue item 94): stress test of the ladder comparison conjecture  K_m(T_j) <= Q_{v3(j)}  (T_j = 4^j z + (4^j-1)/3).
For each j and each level m = 1..N: margin_m(j) = Q_{v3(j)} - K_m(T_j) (with Q_v the law's own L^2 sums, Q_v = K_v(id)).
Reports the minimum margin per j (and the m where attained), and any violation.  usage: law.bin N theta"""
import sys, numpy as np
path, N, th = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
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
js = sorted(set(list(range(1, 41)) + [c*3**v for v in range(0, 7) for c in (1, 2, 4)]))
worst = (9, None, None); viol = []
for j in js:
    v = v3(j)
    if v > N: continue
    margins = {}
    for m in range(v+1, N+1):                       # m <= v3(j): T_j = id mod 3^m, K_m = Q_m <= Q_v exactly (tight at m = v)
        M3 = 3**m; A = pow(4, j, M3); C = ((pow(4, j, 3*M3) - 1)//3) % M3
        margins[m] = Q[v] - K(m, A, C)
    if not margins: continue
    mm = min(margins, key=margins.get); mn = margins[mm]
    if mn < worst[0]: worst = (mn, j, mm)
    if mn < -1e-6: viol.append((j, mm, round(mn, 6)))
    tail = ' '.join(f"{margins[m]:+.3f}" for m in sorted(margins)[-4:])
    print(f"j={j:4d} v3={v}: min margin over m>v3 {mn:+.5f} at m={mm:2d}; last margins {tail}", flush=True)
print(f"theta={th} N={N}: worst margin {worst[0]:+.5f} at j={worst[1]}, m={worst[2]};  violations: {viol if viol else 'none'}")
