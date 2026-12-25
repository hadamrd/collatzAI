"""e400c: matrix-free Lanczos for Lambda_m(k,r) (e400b) at larger k; no stored matrices.
G_k v (xi) = sum_j w_j e(s/3^k) v(s mod 3^(k-1)), s = xi g^-j mod 3^k, xi over units mod 3^k; adjoint by bincount.
Check: reproduces e400b at k = 9, 10. C kernel e400c_matvec.c (build line inside; E400C_SO=path); E400C_PY=1 uses the numpy matvec.
Usage: python e400c_lambda_free.py THETA m k r [r ...]
"""
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from e400_block_bound import Rm, consts
from scipy.sparse.linalg import LinearOperator, eigsh
import ctypes
LIB = ctypes.CDLL(os.environ.get("E400C_SO", os.path.join(os.path.dirname(os.path.abspath(__file__)), "e400c_matvec.so")))
LIB.matvec.argtypes = [ctypes.c_longlong, ctypes.c_int, ctypes.c_int, ctypes.c_double, ctypes.c_int, ctypes.c_void_p, ctypes.c_void_p]
PY = os.environ.get('E400C_PY') == '1'
t, m, k = float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]); J = int(os.environ.get("E400C_J", 40))
w = (1-t)*t**np.arange(J)
def unitidx(i):
    n = 3**i; idx = -np.ones(n, np.int64); u = np.arange(n); u = u[u % 3 != 0]; idx[u] = np.arange(len(u)); return u, idx
U = {i: unitidx(i) for i in range(k-m, k+1)}
def fwd(g, i, v):
    N = 3**i; u, _ = U[i]; _, idx = U[i-1]; gi = pow(g % N, -1, N); s = u.copy(); out = np.zeros(len(u), complex)
    for j in range(J):
        s = s*gi % N; out += w[j]*np.exp(2j*np.pi*s/N)*v[idx[s % (N//3)]]
    return out
def adj(g, i, y):
    N = 3**i; u, _ = U[i]; _, idx = U[i-1]; gi = pow(g % N, -1, N); s = u.copy(); nn = 2*3**(i-2); out = np.zeros(nn, complex)
    for j in range(J):
        s = s*gi % N; z = w[j]*np.exp(-2j*np.pi*s/N)*y; c = idx[s % (N//3)]
        out += np.bincount(c, z.real, nn) + 1j*np.bincount(c, z.imag, nn)
    return out
for r in map(int, sys.argv[4:]):
    r %= 3**(k-m); lifts = [r+s*3**(k-m) for s in range(3**m)]; n = 2*3**(k-m-1)
    def mv(x):
        x = np.ascontiguousarray(x.ravel(), complex); y = np.zeros(n, complex)
        if not PY: LIB.matvec(r, m, k, t, J, x.ctypes.data, y.ctypes.data); return y
        for g in lifts:
            z = x
            for i in range(k-m+1, k+1): z = fwd(g, i, z)
            for i in range(k, k-m, -1): z = adj(g, i, z)
            y += z
        return y/3**m
    lam = eigsh(LinearOperator((n, n), matvec=mv, dtype=complex), k=1, which='LA', tol=1e-7, ncv=16)[0][0]
    A2, M6 = consts(t); R = Rm(r, m, t)[0]; c0 = M6*A2**(m-1)
    print(f"t={t} m={m} k={k} r={r}: Lambda={lam:.6f} c={lam/c0:.5f} R={R:.6f} gap={R-lam:.5f}", flush=True)
