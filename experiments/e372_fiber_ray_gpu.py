"""e372: nearby fiber along fixed directions u at depth j <= 9 (GPU): does R_j(u) grow linearly for u = +-4 (theta = 0.6,
0.75) and u = +-2 (theta = 0.9), while random directions converge?  Follow-up of e371 (same recursion, CuPy).

R_j(u) = 3^j sum_v z_j(v) tau_j(u v),  z_j = law(Z mod 3^j) via (A, Z) -> eps(1 + 3A, d(1 + 3A) + 3Z) over parity-
matched pairs (d = a - a'), tau_j = autocorrelation of law(A mod 3^j).  Control: j <= 7 against e371's CPU values
(printed by e371; also recomputed here on CPU for j <= 5).
Usage: python e372_fiber_ray_gpu.py THETA JMAX u1 u2 ... [--L 30] [--nrand 4]
"""
import sys
import numpy as np
import cupy as cp

args = [a for a in sys.argv[1:] if not a.startswith('--')]
flags = sys.argv[1:]
L = int(flags[flags.index('--L') + 1]) if '--L' in flags else 30
NR = int(flags[flags.index('--nrand') + 1]) if '--nrand' in flags else 4
if '--L' in flags: args.remove(str(L))
if '--nrand' in flags: args.remove(str(NR))
th, JMAX = float(args[0]), int(args[1]); us = [int(x) for x in args[2:]]
pw = np.array([(1 - th) * th ** (a - 1) for a in range(1, L + 1)]); pw /= pw.sum()
pi = sum(pw[x] * pw[y] for x in range(L) for y in range(L) if (x - y) % 2 == 0)


def law_A(j):
    M = 3 ** j; lw = np.zeros(M); lw[0] = 1.0; y = np.arange(M)
    for _ in range(j):
        new = np.zeros(M)
        for a in range(1, L + 1):
            new += np.bincount(((-1) ** a * (1 + 3 * y)) % M, weights=pw[a - 1] * lw, minlength=M)
        lw = new
    return lw


def law_Z_gpu(j):
    M = 3 ** j; W = {}
    for x in range(L):
        for y in range(L):
            if (x - y) % 2: continue
            k = ((x - y) % M, x % 2); W[k] = W.get(k, 0.0) + pw[x] * pw[y] / pi
    lw = cp.zeros(M * M); lw[0] = 1.0
    for step in range(j):
        new = cp.zeros(M * M)
        CH = 3 ** 14
        for c0 in range(0, M * M, CH):
            idx = cp.arange(c0, min(M * M, c0 + CH), dtype=cp.int64); w0 = lw[c0:c0 + CH]
            nz = w0 != 0
            if not bool(nz.any()): continue
            idx = idx[nz]; w0 = w0[nz]; A = idx % M; Z = idx // M; base = 1 + 3 * A
            for (d, xpar), w in W.items():
                e = -1 if xpar == 0 else 1
                tgt = (e * base) % M + M * ((e * (d * base + 3 * Z)) % M)
                new.scatter_add(tgt, w * w0) if hasattr(new, 'scatter_add') else cp.add.at(new, tgt, w * w0)
        lw = new
    return cp.asnumpy(lw.reshape(M, M).sum(1))


rng = np.random.default_rng(372)
rand = [int(u) for u in rng.integers(1, 3 ** 9, NR) if u % 3] 
print(f"theta={th} L={L} directions {us} + random {rand}", flush=True)
vals = {u: [] for u in us + rand}
for j in range(1, JMAX + 1):
    M = 3 ** j; a = law_A(j)
    tau = np.real(np.fft.ifft(np.abs(np.fft.fft(a)) ** 2)); z = law_Z_gpu(j); v = np.nonzero(z > 0)[0]
    for u in vals:
        vals[u].append(M * float(np.dot(z[v], tau[(u * v) % M])))
    print(f"  j={j}: " + "  ".join(f"u={u}: {vals[u][-1]:.6f}" + (f" (+{vals[u][-1] - vals[u][-2]:.6f})" if j > 1 else "")
                                  for u in vals), flush=True)
