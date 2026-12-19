"""e131 (queue item 78): top eigenvalues of the cell-averaged pair operator T_j via ARPACK on the C matvec (bin/e131_cellop.dll).
Checks: T_j^m 1 at 4Z+1 and diag for m <= j+1 (compare with law values / e130), then eigs(k).  usage: theta j k"""
import sys, ctypes, numpy as np
from scipy.sparse.linalg import LinearOperator, eigs
theta, j, k = float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
lib = ctypes.CDLL(r"C:\Users\majdoub\collatzAI\experiments\bin\e131_cellop.dll")
lib.cell_init.restype = ctypes.c_int64; lib.cell_init.argtypes = [ctypes.c_double, ctypes.c_int]
lib.cell_index.restype = ctypes.c_int64; lib.cell_index.argtypes = [ctypes.c_int64, ctypes.c_int64]
dp = np.ctypeslib.ndpointer(dtype=np.float64, flags='C_CONTIGUOUS')
lib.cell_matvec.restype = None; lib.cell_matvec.argtypes = [dp, dp]
nS = lib.cell_init(theta, j)
nmv = [0]
def mv(x):
    x = np.ascontiguousarray(np.real(x), dtype=np.float64); y = np.empty(nS); lib.cell_matvec(x, y); nmv[0] += 1; return y
c41, c10 = lib.cell_index(4, 1), lib.cell_index(1, 0)
h = np.ones(nS); out = []
for m in range(1, j + 2):
    h = mv(h); out.append(f"{h[c41]:.6f}/{h[c10]:.6f}")
print(f"theta={theta} j={j} nS={nS}: T^m 1 at 4Z+1/diag m=1..{j+1}: " + ' '.join(out), flush=True)
w = eigs(LinearOperator((nS, nS), matvec=mv, dtype=np.float64), k=k, which='LM', return_eigenvectors=False, tol=1e-10, maxiter=5000)
w = w[np.argsort(-np.abs(w))]
print(f"top {k} eigenvalues ({nmv[0]} matvecs): " + ', '.join(f"{z.real:.5f}" + (f"{z.imag:+.4f}i" if abs(z.imag) > 1e-8 else '') for z in w))
