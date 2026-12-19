"""e121 (queue item 60): test same-level halving identities K_m(chi) = theta K_m(chi o h) (h(z) = z/2), valid when
chi(z) = alpha z + beta has alpha/2 + beta = 0 mod 3, plus inversion K(chi) = K(chi^-1).  Ratio LHS/RHS should = theta.
usage: law.bin N theta"""
import sys, numpy as np
path, N, th = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
mu = np.fromfile(path, dtype=np.float32).astype(np.float64); mu /= mu.sum()
lv = {}; nu = mu
for m in range(N, N-5, -1): lv[m] = nu; nu = nu.reshape(3, -1).sum(axis=0)
def K(m, A, C):
    M = 3**m; x = np.arange(M, dtype=np.int64); return M*np.dot(lv[m], lv[m][(A*x + C) % M])
tests = [("8Z+5 / 4Z+5", (8, 5), (4, 5)), ("2Z+2 / Z+2", (2, 2), (1, 2)), ("4Z-2 / 2Z-2", (4, -2), (2, -2)),
         ("2Z-1 / Z+1", (2, -1), (1, 1)), ("Z+1 / 2Z-2", (1, 1), (2, -2)), ("16Z+1 / 8Z+1", (16, 1), (8, 1)),
         ("CONTROL 16Z+5 / 8Z+5", (16, 5), (8, 5))]
print(f"theta={th}")
for name, l, r in tests:
    print(f"  {name:22s}: " + ' '.join(f"{K(m, *l)/K(m, *r):.6f}" for m in range(N-4, N+1)))
