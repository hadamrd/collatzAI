"""e130 (queue item 75): spectrum of the cell-averaged pair operator T_j (linear coarse-graining of L).
State psi = al z + be, cells (al mod 3^j unit, be mod 3^j).  (L k)(refinement mod 3^{j+1}) as in e98;
T_j h (cell) = AVERAGE over its 9 refinements of L h  (linear).  For m <= j: T_j^m 1 = K_m exactly
(L h on refinements only sees h through cells mod 3^m when h is 3^{m}-measurable) -- checked below against law data.
Prints the top eigenvalues of T_j and the eigenvalues whose eigenvectors weigh most on the dilation cell 4Z+1.
usage: e130_cell_spectrum.py theta j [law.bin N]   (dense eig: j <= 3)"""
import sys, numpy as np
theta, j = float(sys.argv[1]), int(sys.argv[2])
Mj, Mj1 = 3**j, 3**(j+1); L = 2*3**j
units_j = [a for a in range(Mj) if a % 3]; uidx = {a: i for i, a in enumerate(units_j)}
units_j1 = [a for a in range(Mj1) if a % 3]
P = np.array([(1-theta)*theta**(r-1)/(1-theta**L) for r in range(1, L+1)])
inv2 = pow(2, -1, Mj1)
A = np.repeat(np.array(units_j1), Mj1); B = np.tile(np.arange(Mj1), len(units_j1))
parent = np.vectorize(uidx.get)(A % Mj)*Mj + (B % Mj)
nS = len(units_j)*Mj
T = np.zeros((nS, nS))
for r in range(1, L+1):
    t, e = pow(inv2, r, Mj1), pow(2, r, Mj)
    for r2 in range(1, L+1):
        num = (B - t + A*pow(inv2, r2, Mj1)) % Mj1
        ok = np.nonzero(num % 3 == 0)[0]
        al2 = (A[ok]*pow(2, r - r2, Mj1)) % Mj
        img = np.vectorize(uidx.get)(al2)*Mj + (e*(num[ok]//3)) % Mj
        np.add.at(T, (parent[ok], img), 3*P[r-1]*P[r2-1]/9.0)     # average over 9 refinements
c41 = uidx[4 % Mj]*Mj + 1 % Mj; c10 = uidx[1]*Mj + 0
h = np.ones(nS); Kc = []
for m in range(1, j+3):
    h = T @ h; Kc.append((h[c41], h[c10]))
print(f"theta={theta} j={j}: T_j^m 1 at 4Z+1 / diag (m=1..{j+2}): " + ' '.join(f"{a:.6f}/{b:.6f}" for a, b in Kc))
if len(sys.argv) > 4:
    mu = np.fromfile(sys.argv[3], dtype=np.float32).astype(np.float64); mu /= mu.sum(); N = int(sys.argv[4])
    lv = {}; nu = mu
    for m in range(N, 0, -1): lv[m] = nu; nu = nu.reshape(3, -1).sum(axis=0)
    def K(m, a, c):
        M = 3**m; x = np.arange(M, dtype=np.int64); return M*np.dot(lv[m], lv[m][(a*x + c) % M])
    print("   law  K_m(4Z+1)/Q_m (m=1..): " + ' '.join(f"{K(m,4,1):.6f}/{K(m,1,0):.6f}" for m in range(1, j+3)))
w, V = np.linalg.eig(T)
o = np.argsort(-np.abs(w))
print("top |eig|: " + ', '.join(f"{w[i].real:.5f}" + (f"{w[i].imag:+.4f}i" if abs(w[i].imag) > 1e-9 else '') for i in o[:14]))
# left/right projection of the start vector 1 and readout at 4Z+1: weight of mode i in K_m(4Z+1) = V[c41,i]*(V^{-1} 1)_i
coef = np.linalg.solve(V, np.ones(nS)); wt = V[c41, :]*coef
oo = np.argsort(-np.abs(wt))
print("modes by weight in T^m 1 at 4Z+1: " + ', '.join(f"{w[i].real:.4f}{w[i].imag:+.3f}i (wt {abs(wt[i]):.2e})" for i in oo[:10]))
real_near = sorted([w[i].real for i in range(nS) if abs(w[i].imag) < 1e-9 and 0.8 < w[i].real < 0.99])
print("real eigenvalues in (0.8, 0.99): " + ', '.join(f"{x:.4f}" for x in real_near))

# defectiveness check for the leading non-unit eigenvalue(s)
lam = [w[i] for i in o if abs(abs(w[i]) - 1) > 1e-6][0]
for tol in (1e-6,):
    M_ = T - lam.real*np.eye(nS)
    sv = np.linalg.svd(M_, compute_uv=False); sv2 = np.linalg.svd(M_ @ M_, compute_uv=False)
    print(f"leading sub-unit eig {lam.real:.6f}: algebraic mult ~{sum(abs(w - lam) < 1e-4)}; "
          f"nullity(T-l) ~{sum(sv < 1e-7*sv[0])}, nullity((T-l)^2) ~{sum(sv2 < 1e-7*sv2[0])}; smallest sv {sv[-3:]}")
