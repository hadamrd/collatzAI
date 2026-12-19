"""e147 (items 110/106): ALL ladder overlaps K_m(T_j), j in Z/3^m, from ONE FFT.
u = 3z+1 identifies Z/3^m with the cyclic group 1+3Z/3^(m+1) = <4>, and T_j is u -> 4^j u.  With nu(i) = mu_m((4^i - 1)/3 mod 3^m):
   K_m(T_j) = 3^m sum_i nu(i) nu(i+j)       (autocorrelation on Z/3^m: positive definite, DFT = 3^m |nuhat|^2)
   Q_v      = mean of K_m(T_j) over j in 3^v Z/3^m      (coset sums = coarse law)
so the ladder comparison  K_m(T_j) <= Q_{v3(j)} g^(m-v3(j))  is "autocorrelation at j <= its mean over the subgroup <j>" (g=1).
Reports per m: #violations, smallest violating j, per-v minimum margins; checks Q_v identity.  usage: law.bin N theta MMAX"""
import sys, time, numpy as np
path, N, th, MMAX = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
A2 = 3*(1-th)/(1+th); g = max(A2, 1.0)
mu = np.fromfile(path, dtype=np.float32); mu = mu/np.float32(np.sum(mu, dtype=np.float64))
lv = {N: mu}
for m in range(N-1, 0, -1): lv[m] = lv[m+1].reshape(3, -1).sum(axis=0)
def v3arr(n):
    out = np.zeros(len(n), dtype=np.int64); x = n.copy()
    for _ in range(40):
        msk = (x % 3 == 0) & (x != 0)
        if not msk.any(): break
        out[msk] += 1; x[msk] //= 3
    return out
Qlaw = {0: 1.0}
for m in range(1, MMAX+1):
    v = lv[m].astype(np.float64); Qlaw[m] = len(v)*np.dot(v, v)
print(f"theta={th} A2={A2:.4f} g={g:.4f}")
for m in range(1, MMAX+1):
    t0 = time.time(); M = 3**m; mod = 3*M
    p4 = np.empty(M, dtype=np.int64); p4[0] = 1
    filled = 1                                   # 4^i mod 3^(m+1): block i -> i + filled via * 4^filled
    while filled < M:
        n = min(filled, M - filled)
        p4[filled:filled+n] = (p4[:n]*pow(4, filled, mod)) % mod
        filled += n
    z = (p4 - 1)//3 % M
    nu = lv[m].astype(np.float64)[z]
    F = np.fft.rfft(nu)
    Kj = M*np.fft.irfft(np.abs(F)**2, n=M)       # Kj[j] = K_m(T_j)
    j = np.arange(M, dtype=np.int64); vj = v3arr(j); vj[0] = m
    # check Q_v = subgroup mean
    qerr = max(abs(Kj[::3**v].mean() - Qlaw[v]) for v in range(0, m+1))
    bound = np.array([Qlaw[v]*g**(m-v) for v in range(m+1)])[vj]
    marg = bound - Kj; marg[0] = 0.0
    viol = np.nonzero(marg < -1e-9)[0]
    per = []
    for v in range(0, m):
        sel = np.nonzero(vj == v)[0]
        if len(sel) == 0: continue
        i = sel[np.argmin(marg[sel])]; per.append(f"v{v}:{marg[i]:+.5f}@{i}")
    print(f"m={m:2d} ({time.time()-t0:.1f}s) Q_v-identity err {qerr:.1e}; #viol={len(viol)}/{M-1} "
          f"smallest violating j={viol[0] if len(viol) else None}; min |nuhat|^2 {np.min(np.abs(F)**2):.1e} (>=0 by construction); " + ' '.join(per), flush=True)
