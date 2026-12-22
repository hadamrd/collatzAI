"""e341: structure of the per-g participation limit X_inf(g) = lim pi_k(g)|P_k| (l2_geometry 7.8l review).
Variance of X_K over shell-1 g explained by the low digits m mod 3^d (d = 1..K-1): R2_d = Var(E[X|m mod 3^d]) / Var X.
If R2_d -> 1 fast, X_inf is a 3-adically smooth (low-digit) function of g.  Control: the same for a random-phase-like
quantity, the top-digit-dependent F1_K^2 (Phi_1 at level K), whose low-digit R2 should be small until d ~ K-2 (depends on m mod 3^{K-1}).
Also corr(X_K, Q_K), corr(X_K, log Q_K), corr(X_K, lam_K).  Usage: python e341_Xlimit_structure.py file.npz
"""
import sys
import numpy as np
d = np.load(sys.argv[1]); K = int(d['K']); base = d['base']; PI = d['PI']; Q = d['Q']; F1 = d['F1']; lam = d['lam']
MK = 3 ** K; dl = -np.ones(MK, np.int64); p = 1
for j in range(3 ** (K - 1)):
    dl[p] = j; p = p * 4 % MK
m = dl[(-base) % MK]; sh = (m % 3 != 0); ms = m[sh]
X = PI[sh, K] * 2 * 3 ** (K - 1); Y = F1[sh, K - 1] ** 2  # Phi_1 at level K-1 (stored F1[:, K] is nan)
print(f"e341 theta={float(d['theta'])} K={K} #g={sh.sum()}  Var X = {X.var():.3e}")
print(" d   R2(X | m mod 3^d)   R2(Phi1^2 | m mod 3^d)   [control]")
for dd in range(1, K):
    key = ms % 3 ** dd
    def r2(Z):
        cnt = np.bincount(key, minlength=3 ** dd); s = np.bincount(key, weights=Z, minlength=3 ** dd)
        mu = s / np.maximum(cnt, 1); return (cnt * (mu - Z.mean()) ** 2).sum() / (len(Z) * Z.var())
    print(f" {dd:2d}   {r2(X):.4f}              {r2(Y):.4f}")
for name, Z in [('Q_K', Q[sh, K]), ('log Q_K', np.log(Q[sh, K])), ('lam_{K-1}', lam[sh, K - 1])]:
    print(f" corr(X_K, {name}) = {np.corrcoef(X, Z)[0, 1]:+.4f}")
