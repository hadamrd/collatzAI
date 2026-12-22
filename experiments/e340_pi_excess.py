"""e340: where does the non-Gaussian participation excess live?  (l2_geometry 7.8, (P) follow-up)

Shell-1 g = -4^m: X_k(g) = pi_k(g)|P_k| (|P_k| = 2*3^{k-1}).  A complex-Gaussian layer spectrum (with the u <-> -u pairing)
gives E X_k -> 2; the data give E X_14 = 2.070 and still rising slowly (e329).  Questions:
 (a) is the excess E X - 2 carried by a heavy tail (top 1 %, 0.1 % of g), and how heavy is it (quantiles)?
 (b) is it carried by the 3-adic balls around the overlap roots (E1, D2, R1b, S2, L5, D4, R5 of e338)?  Excise the balls
     m = root mod 3^d and compare with excising 7 random balls of the same radius (control, 20 draws).
 (c) persistence: correlation of X_k with X_{k-1} over g (inherited, as for the residue energies of 7.8g?).
VERIFIED-type numerics only.  Usage: python e340_pi_excess.py file.npz
"""
import sys
import numpy as np

ROOTS = {'E1': 39441494, 'D2': 13806346, 'R1b': 33180539, 'S2': 28960194, 'L5': 18351455, 'D4': 6592769, 'R5': 25333693}
d = np.load(sys.argv[1]); K = int(d['K']); base = d['base']; PI = d['PI']
MK = 3 ** K; dl = -np.ones(MK, np.int64); p = 1
for j in range(3 ** (K - 1)):
    dl[p] = j; p = p * 4 % MK
m = dl[(-base) % MK]; sh = (m % 3 != 0)
ms = m[sh]
rng = np.random.default_rng(1)
print(f"e340 theta={float(d['theta'])} K={K} shell-1 #g={sh.sum()}")
print(" (a) k   mean X   median   q90     q99     q999    max      share of (mean-2) from top1% / top0.1%   corr(X_k,X_k-1)")
for k in range(4, K + 1):
    X = PI[sh, k] * 2 * 3 ** (k - 1); Xp = PI[sh, k - 1] * 2 * 3 ** (k - 2)
    q = np.quantile(X, [0.5, 0.9, 0.99, 0.999]); s = np.sort(X)[::-1]; n = len(X); exc = X.sum() - 2 * n
    t1 = (s[: n // 100] - 2).sum() / exc if exc > 0 else np.nan
    t01 = (s[: n // 1000] - 2).sum() / exc if exc > 0 else np.nan
    c = np.corrcoef(X, Xp)[0, 1]
    print(f"   {k:2d}  {X.mean():.4f}  {q[0]:.4f}  {q[1]:.4f}  {q[2]:.4f}  {q[3]:.4f}  {X.max():8.3f}   {t1:+.3f} / {t01:+.3f}        {c:+.3f}")
k = K
X = PI[sh, k] * 2 * 3 ** (k - 1)
print(f" (b) k={k}: mean X after excising the 7 root balls m = root mod 3^d vs 7 random balls (20 draws)")
print("   d   frac removed   mean X (roots out)   ball mean X (roots)   random-out mean [min..max]   random ball mean")
for dd in range(2, k):
    M = 3 ** dd
    inr = np.zeros(len(ms), bool)
    for r in ROOTS.values():
        inr |= (ms % M == r % M)
    rmeans, rball = [], []
    for _ in range(20):
        cen = rng.integers(0, M, 7 * 4)
        cen = cen[cen % 3 != 0][:7]
        inx = np.isin(ms % M, cen)
        rmeans.append(X[~inx].mean()); rball.append(X[inx].mean() if inx.any() else np.nan)
    print(f"  {dd:2d}   {inr.mean():.5f}       {X[~inr].mean():.4f}             {X[inr].mean():8.4f}            "
          f"{np.mean(rmeans):.4f} [{np.min(rmeans):.4f}..{np.max(rmeans):.4f}]   {np.nanmean(rball):.4f}")
# where are the top 0.1 %?
top = np.argsort(-X)[: len(X) // 1000]
def agree(a, b, n):
    j = 0
    while j < n and (a // 3 ** j) % 3 == (b // 3 ** j) % 3:
        j += 1
    return j
ag = np.array([max(agree(int(ms[i]), r, k - 1) for r in ROOTS.values()) for i in top])
agr = np.array([max(agree(int(x), r, k - 1) for r in ROOTS.values()) for x in rng.choice(ms, len(top))])
print(f" top 0.1 % of X at k={k} ({len(top)} g): mean #digits shared with nearest root {ag.mean():.2f} "
      f"(random g: {agr.mean():.2f});  share with >= 6 digits: {(ag >= 6).mean():.3f} (random {(agr >= 6).mean():.3f})")
# (d) pointwise (P): per-g ratio R_k = pi_k / pi_{k-1} (the 1/3 law at a single g, no class average)
print(" (d) per-g ratio R_k = pi_k/pi_{k-1}:  k   mean   min    q001   q01    median  q99    q999   max     sd")
for k in range(5, K + 1):
    R = PI[sh, k] / PI[sh, k - 1]
    q = np.quantile(R, [0.001, 0.01, 0.5, 0.99, 0.999])
    print(f"                                     {k:2d}  {R.mean():.4f} {R.min():.4f} {q[0]:.4f} {q[1]:.4f} {q[2]:.4f}  {q[3]:.4f} {q[4]:.4f} {R.max():.4f}  {R.std():.4f}")
# (e) is the stuck max of R_k on the root balls?  max of R_k after excising root balls of radius 3^-6, 3^-8
print(" (e) k   max R (all)   max R (root balls m=root mod 3^6 out)   (mod 3^8 out)   #digits argmax shares w/ nearest root")
for k in range(8, K + 1):
    R = PI[sh, k] / PI[sh, k - 1]; out = []
    for dd in (6, 8):
        inr = np.zeros(len(ms), bool)
        for r in ROOTS.values():
            inr |= (ms % 3 ** dd == r % 3 ** dd)
        out.append(R[~inr].max())
    i = int(np.argmax(R)); a = max(agree(int(ms[i]), r, k - 1) for r in ROOTS.values())
    nm = max(ROOTS, key=lambda n: agree(int(ms[i]), ROOTS[n], k - 1))
    print(f"     {k:2d}  {R.max():.4f}        {out[0]:.4f}                                {out[1]:.4f}          {a} ({nm})")
