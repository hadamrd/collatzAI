"""e450b: fixed-shape collision mass Q'_k (normalized to admissible residues) at mean letter mu = 1.8, 2, 2.25, 2.5, k = 5..12 (duality.md section 2)."""
import math, numpy as np
def Qshape(L, k):
    M = 3 ** k; r = np.arange(M); N = np.zeros((k + 1, M)); N[1, 1 % M] = 1.0
    for j in range(1, L):
        perm = (3 * r + pow(2, j, M)) % M; Mx = N.copy()
        for i in range(1, k): np.add.at(Mx[i + 1], perm, N[i])
        N = Mx
    P = N[k] / N[k].sum(); return M * (P ** 2).sum() * 2 / 3     # normalized to the 2*3^(k-1) admissible residues
for mu in (1.8, 2.0, 2.25, 2.5):
    row = []
    for k in range(5, 13):
        L = round(mu * k); row.append(Qshape(L, k))
    d = [round(row[i + 1] - row[i], 3) for i in range(len(row) - 1)]; rat = [round(row[i + 1] / row[i], 3) for i in range(len(row) - 1)]
    print(f"mu={mu}: A2(mu)={3 / (2 * mu - 1):.3f}  Q'_k (k=5..12) = {[round(q, 3) for q in row]}\n      increments {d}\n      ratios {rat}", flush=True)
