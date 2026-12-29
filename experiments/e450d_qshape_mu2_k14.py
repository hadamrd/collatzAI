"""e450d: fixed-shape Q'_k at L = 2k (mu = 2), k = 5..14, in-place DP. Tests linear vs exponential growth (duality.md section 2 addendum). Output: increments 0.055 -> 0.0624, ratios 1.032 -> 1.028."""
import numpy as np, sys
def Qshape(L, k):
    M = 3 ** k; r = np.arange(M, dtype=np.int64); N = np.zeros((k + 1, M)); N[1, 1] = 1.0
    for j in range(1, L):
        perm = (3 * r + pow(2, j, M)) % M
        for i in range(min(j, k - 1), 0, -1):      # in place, descending i so N[i] is still old
            np.add.at(N[i + 1], perm, N[i])
    P = N[k] / N[k].sum(); return M * (P ** 2).sum() * 2 / 3
prev = None
for k in range(5, 15):
    q = Qshape(2 * k, k); print(k, round(q, 5), '' if prev is None else f'inc {q - prev:.5f} ratio {q / prev:.5f}', flush=True); prev = q
