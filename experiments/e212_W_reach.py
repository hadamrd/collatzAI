"""e212 (route W): worst-case one-step growth over the REACHABLE subspace V_{l,j} := T_{j-1}...T_l (level-l space).
The true level-j vector W^_j lies in V_{l,j} for every l < j.  For each j we report
    rho_{l,j} := sup_{v in V_{l,j}} |T_j v|^2 / |v|^2      (= sup E_{j+1}/E_j over trajectories started at level l)
and the true ratio E_{j+1}/E_j, plus the minimum over the subspace.  dim V_{l,j} = 2*3^(l-1) for all j.
usage: python e212_W_reach.py theta l jmax
"""
import sys, os
import numpy as np
from scipy.linalg import eigh
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import e212_W_opnorm as op


def main():
    theta = float(sys.argv[1]); l = int(sys.argv[2]); jmax = int(sys.argv[3])
    A2 = 3 * (1 - theta) / (1 + theta)
    n = 3 ** l
    # orthonormal basis of the level-l space
    X = np.stack([op.proj(np.eye(n)[i], l) for i in range(n)], axis=1)
    U, s, _ = np.linalg.svd(X, full_matrices=False)
    X = U[:, s > 1e-9]
    # true level-1 vector propagated to level l
    pe = theta / (1 + theta); po = 1 / (1 + theta)
    w = np.sqrt(3) * op.proj(np.array([0.0, pe, po]), 1)
    for k in range(1, l):
        w = op.proj(op.T(w, k, theta), k + 1)
    print(f"theta={theta} A2={A2:.5f}  start level l={l}, dim={X.shape[1]}")
    print("  j   rho_{l,j}=sup E_{j+1}/E_j   min        true E_{j+1}/E_j")
    for j in range(l, jmax + 1):
        Y = np.stack([op.proj(op.T(X[:, c], j, theta), j + 1) for c in range(X.shape[1])], axis=1)
        A = X.T @ X; B = Y.T @ Y
        ev = eigh(B, A, eigvals_only=True)
        wn = op.proj(op.T(w, j, theta), j + 1)
        print(f" {j:3d}   {ev[-1]:.6f}               {ev[0]:.6f}   {float(wn @ wn) / float(w @ w):.6f}", flush=True)
        # re-orthonormalise the propagated subspace
        Q, R = np.linalg.qr(Y)
        X = Q
        w = wn


if __name__ == "__main__":
    main()
