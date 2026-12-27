"""e437: true (averaged) rates for the component events of e433/e435/e436 (wall.md 7.22).
For two independent letter sequences, S_k = a_1 + ... + a_{k+1}, d_j(c) = sum_{k<K} 3^k (C(S_k, j) c^(S_k - j) - C(S'_k, j) c^(S'_k - j)).
Measures R_A(K) = 3^K P(d_j = 0 mod 3^K for all j in A), unconditioned and conditioned on a_1 != b_1 (no initial tie), and the
diagonal (identical-prefix) share.  The successive ratios R_A(K+1)/R_A(K) estimate the true per-digit rate, which the window
Bellman lambda_A(W) must dominate.  Control: A = [] gives R = 3^K exactly... (we print A=[0] i.e. j=0: d_0 = sum 3^k (c^S - c^S'),
whose rate is the root-part analogue).  Env NORETIE=1: 'untied' means S_k != S'_k for every k < K (no tie at any depth).
Usage: python e437_true_rates.py THETA C K NMILLIONS [seed]
"""
import sys
import numpy as np
th = float(sys.argv[1]); c = int(sys.argv[2]); K = int(sys.argv[3]); NM = int(sys.argv[4]); seed = int(sys.argv[5]) if len(sys.argv) > 5 else 1
MOD = 3 ** K; rng = np.random.default_rng(seed); EMAX = 4000
cp = np.array([pow(c, e, MOD) for e in range(EMAX)], dtype=np.int64)
def terms(S, j):
    if j == 0: return cp[S]
    if j == 1: return (S % MOD) * cp[S - 1] % MOD
    if j == 2: return ((S * (S - 1) // 2) % MOD) * cp[S - 2] % MOD
sets = {'[0]': [0], '[1]': [1], '[1,2]': [1, 2], '[0,1]': [0, 1]}
cnt = {nm: np.zeros(K + 1) for nm in sets}; cntU = {nm: np.zeros(K + 1) for nm in sets}; NU = 0; N = 0
for batch in range(NM * 5):
    n = 200000
    a = rng.geometric(1 - th, size=(n, K)); b = rng.geometric(1 - th, size=(n, K))
    S = np.cumsum(a, axis=1); Sp = np.cumsum(b, axis=1)
    S = np.minimum(S, EMAX - 1); Sp = np.minimum(Sp, EMAX - 1)
    unt = a[:, 0] != b[:, 0]
    if __import__('os').environ.get('NORETIE') == '1': unt = np.all(S != Sp, axis=1)   # never re-tied through K
    N += n; NU += unt.sum()
    for nm, A in sets.items():
        # depth = number of leading digits of all d_j (j in A) that vanish; compute d mod 3^K then v3
        mind = np.full(n, K)
        for j in A:
            d = np.zeros(n, dtype=np.int64); p3 = 1
            for k in range(K):
                d = (d + p3 * ((terms(S[:, k], j) - terms(Sp[:, k], j)) % MOD)) % MOD; p3 *= 3
            v = np.zeros(n, dtype=np.int64); dd = d.copy(); alive = dd != 0
            vv = np.full(n, K)
            for t in range(K):
                hit = alive & (dd % 3 != 0); vv[hit] = t; alive &= ~hit; dd //= 3
            mind = np.minimum(mind, vv)
        for k in range(K + 1):
            cnt[nm][k] += (mind >= k).sum(); cntU[nm][k] += ((mind >= k) & unt).sum()
print(f"theta={th} c={c} K={K} N={N:.2e} (untied first letter: {NU/N:.3f})")
for nm in sets:
    R = [3 ** k * cnt[nm][k] / N for k in range(K + 1)]; RU = [3 ** k * cntU[nm][k] / NU for k in range(K + 1)]
    rat = [R[k + 1] / R[k] if R[k] > 0 else float('nan') for k in range(K)]
    ratU = [RU[k + 1] / RU[k] if RU[k] > 0 else float('nan') for k in range(K)]
    print(f" {nm:6s} all:     R(k) " + ' '.join(f'{x:.3g}' for x in R) + "\n        ratios  " + ' '.join(f'{x:.3f}' for x in rat))
    print(f"        untied:  R(k) " + ' '.join(f'{x:.3g}' for x in RU) + "\n        ratios  " + ' '.join(f'{x:.3f}' for x in ratU)
          + f"   counts at K: {int(cntU[nm][K])}")
