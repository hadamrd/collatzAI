"""e190 (item 197): the affine constant c in X = 2^{-a}(3X' + c) is not special for c a 3-adic unit.
Claim (PROVED in notes): mu_c = (x -> c x)_* mu_1.  Check: exact level recursion
   mu_n(x) = sum_a p_a [2^a x = c mod 3] mu_{n-1}((2^a x - c)/3 mod 3^{n-1}),  a <= AMAX,
for c = 1 (validated against the e90 law file) and c = 5, 7, 2; compare mu_c(x) with mu_1(x/c).
usage: law_c1_file N theta"""
import sys, numpy as np
path, N, th = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]); AMAX = 80
def law(c):
    mu = np.array([1.0])
    for n in range(1, N+1):
        M = 3**n; x = np.arange(M); new = np.zeros(M)
        for a in range(1, AMAX+1):
            t = (pow(2, a, 3*M)*x - c) % (3*M)            # 2^a x - c mod 3^{n+1}, exact enough for the /3
            ok = t % 3 == 0
            new[ok] += (1-th)*th**(a-1)*mu[(t[ok]//3) % 3**(n-1)]
        mu = new/new.sum()
    return mu
mu1 = law(1); ref = np.fromfile(path, dtype=np.float32).astype(np.float64); ref /= ref.sum()
print(f"c=1 vs e90 file: max |diff| / max = {np.abs(mu1-ref).max()/ref.max():.2e}")
M = 3**N; x = np.arange(M)
for c in (5, 7, 2, -1):
    muc = law(c % (3*M)); ci = pow(c % M, -1, M)
    pred = mu1[(ci*x) % M]                                 # mu_c(x) = mu_1(x / c)
    print(f"c={c}: max |mu_c(x) - mu_1(x/c)| / max = {np.abs(muc-pred).max()/muc.max():.2e}")
