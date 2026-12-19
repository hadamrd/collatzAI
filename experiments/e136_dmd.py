"""e136 (queue item 86): DMD of shell increments d_m(psi) = K_m(psi) - K_{m-1}(psi) over many affine pair states.
States psi = al z + be, al in {1,2,4,5,7,8}, be in -3..3, excluding the diagonal (1,0).  Levels m = M0..N from one law.
Fit d_{m+1} ~ A d_m (rank-r DMD: project on top-r left singular vectors of the snapshot matrix) and print eigenvalues.
usage: law.bin N theta [M0]"""
import sys, numpy as np
path, N, th = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]); M0 = int(sys.argv[4]) if len(sys.argv) > 4 else 9
mu = np.fromfile(path, dtype=np.float32); mu = mu/np.float32(np.sum(mu, dtype=np.float64))
states = [(a, b) for a in (1, 2, 4, 5, 7, 8) for b in range(-3, 4) if (a, b) != (1, 0)]
CH = 1 << 22
def K(v, A, C):
    M = len(v); tot = 0.0
    for s0 in range(0, M, CH):
        x = np.arange(s0, min(M, s0 + CH), dtype=np.int64)
        tot += np.dot(v[s0:s0 + len(x)].astype(np.float64), v[(A*x + C) % M].astype(np.float64))
    return M*tot
Kv = {}; v = mu
for m in range(N, M0 - 2, -1):
    Kv[m] = np.array([K(v, a, b) for a, b in states]); print(f"level {m} done", flush=True)
    v = v.reshape(3, -1).sum(axis=0)
np.save(r"C:\Users\majdoub\AppData\Local\Temp\claude\s\860366342770\scratchpad\e136_K.npy", np.array([Kv[m] for m in range(M0-1, N+1)]))
ms = list(range(M0, N+1))
Dm = np.array([Kv[m] - Kv[m-1] for m in ms]).T          # states x levels
def dmd(X, Y, r):
    U, S, Vt = np.linalg.svd(X, full_matrices=False); U, S, Vt = U[:, :r], S[:r], Vt[:r]
    At = U.T @ Y @ Vt.T @ np.diag(1/S); return np.linalg.eigvals(At), S
for lo in (0, 2):
    X, Y = Dm[:, lo:-1], Dm[:, lo+1:]
    for r in range(2, X.shape[1] + 1):
        w, S = dmd(X, Y, r); w = w[np.argsort(-np.abs(w))]
        res = np.linalg.norm(Y - (np.linalg.lstsq(X.T, Y.T, rcond=None)[0].T @ X)) / np.linalg.norm(Y) if r == X.shape[1] else float('nan')
        print(f"window m={ms[lo]}..{ms[-1]} rank {r}: eig " + ', '.join(f"{z.real:+.4f}" + (f"{z.imag:+.3f}i" if abs(z.imag) > 1e-6 else '') for z in w) + f"   (sv ratio {S[-1]/S[0]:.1e})")
