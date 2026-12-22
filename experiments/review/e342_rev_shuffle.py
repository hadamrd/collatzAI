import sys, math, numpy as np
d = np.load(sys.argv[1]); K = int(d['K']); base = d['base']; F1 = d['F1']; PI = d['PI']
MK = 3 ** K; dl = -np.ones(MK, np.int64); p = 1
for j in range(3 ** (K - 1)):
    dl[p] = j; p = p * 4 % MK
m = dl[(-base) % MK]; sh = m % 3 != 0; ms = m[sh]
print("bijection check: unique m on shell1", len(np.unique(ms)) == len(ms), len(ms))
def cls(Z, M0):
    key = ms % M0; cnt = np.bincount(key, minlength=M0)
    return np.bincount(key, weights=Z, minlength=M0) / np.maximum(cnt, 1), cnt
rng = np.random.default_rng(1)
print(" k  w  sd(logR_pt)  sd(log rP)  sd(log r)  share  | mean-of-R ratio err | null: shuffled x share, max rC_null, max rC")
for k in range(8, K):
    w = math.ceil(k/2)+2
    if w >= k: continue
    M0 = 3 ** (k-w)
    R = PI[sh,k]/PI[sh,k-1]
    V1,c = cls(F1[sh,k]**2, M0); V0,_ = cls(F1[sh,k-1]**2, M0)
    P1,_ = cls(PI[sh,k], M0); P0,_ = cls(PI[sh,k-1], M0)
    s = c > 0
    r = V1[s]/V0[s]; rP = P1[s]/P0[s]; rC = r/rP
    Rm,_ = cls(R, M0)
    # null: phase energies x = Phi^2/pi shuffled across g independently at each level
    x1 = F1[sh,k]**2/PI[sh,k]; x0 = F1[sh,k-1]**2/PI[sh,k-1]
    V1n,_ = cls(PI[sh,k]*rng.permutation(x1), M0); V0n,_ = cls(PI[sh,k-1]*rng.permutation(x0), M0)
    rn = V1n[s]/V0n[s]; rCn = rn/rP
    sh_n = np.log(rP).var()/np.log(rn).var()
    print(f"{k:2d} {w:2d}  {np.log(R).std():.4f}     {np.log(rP).std():.4f}     {np.log(r).std():.4f}   {np.log(rP).var()/np.log(r).var():.4f} | {np.abs(Rm[s]-rP).max():.1e} | {sh_n:.4f}  {rCn.max():.2f}  {rC.max():.3f}")
    # fixed w=4
    M0 = 3**(k-4); V1,c = cls(F1[sh,k]**2, M0); V0,_ = cls(F1[sh,k-1]**2, M0); P1,_=cls(PI[sh,k],M0); P0,_=cls(PI[sh,k-1],M0); s=c>0
    r=V1[s]/V0[s]; rP=P1[s]/P0[s]
    print(f"      fix4: sd log rP {np.log(rP).std():.4f} sd log r {np.log(r).std():.4f}  max rP {rP.max():.3f} max pointwise R {R.max():.4f}")
