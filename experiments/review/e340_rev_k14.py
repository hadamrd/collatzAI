import sys, numpy as np
d = np.load(sys.argv[1]); K = int(d['K']); base = d['base']; PI = d['PI']
MK = 3**K; dl = -np.ones(MK, np.int64); p = 1
for j in range(3**(K-1)):
    dl[p] = j; p = p*4 % MK
m = dl[(-base) % MK]; sh = m % 3 != 0; ms = m[sh]; P = PI[sh]
print(f"theta={float(d['theta'])} K={K} n={sh.sum()}")
print(" k  #distinct-m  sd X_k   iidGauss sd X_k   sd(X_k-X_k-1)  sd R   sd(X_k/X_k-1)/3  meanX  mean R-1/3  maxR  [pointwise max R after averaging over classes mod 3^(k-w): w=1,2,3,5]")
for k in range(4, K+1):
    X = P[:, k]*2*3**(k-1); Xp = P[:, k-1]*2*3**(k-2); R = P[:, k]/P[:, k-1]
    gs = 2/np.sqrt(3**(k-1))
    mx = []
    for w in (1, 2, 3, 5):
        M0 = 3**(k-w)
        if M0 < 3: mx.append(np.nan); continue
        key = ms % M0; cnt = np.bincount(key, minlength=M0)
        a = np.bincount(key, weights=P[:, k], minlength=M0); b = np.bincount(key, weights=P[:, k-1], minlength=M0)
        ok = cnt > 0
        mx.append((a[ok]/b[ok]).max())
    print(f" {k:2d}  {3**(k-1)*2//3:8d}  {X.std():.4f}   {gs:.5f}          {(X-Xp).std():.5f}       {R.std():.5f}  {(X/Xp).std()/3:.5f}        {X.mean():.4f} {R.mean()-1/3:+.5f}  {R.max():.4f}  " + "  ".join(f"{v:.4f}" for v in mx))
# convergence of X_k per g: sd of X_K - X_k
print(" sd(X_K - X_k):", " ".join(f"k={k}:{(P[:,K]*2*3**(K-1)-P[:,k]*2*3**(k-1)).std():.4f}" for k in range(6, K)))
# where is the max-R g: does argmax R_k persist?  how many g have R>0.345 at k=K
R = P[:, K]/P[:, K-1]
print(" frac R_K > 0.34:", (R > 0.34).mean(), " >0.345:", (R > 0.345).mean())
