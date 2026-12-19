"""Item 211: structure of the R_k minimizers (x = xbar + 3^k t).
Prints base-3 digits (lowest first) of xbar and t, the number of leading digits shared with
-1 (2222..) and -2 (1222..), and percentile ranks of f_k(xbar) and f_k(t) among units
(0 = thinnest). usage: law.bin N kmax"""
import sys, numpy as np
path, N, kmax = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
mu = np.fromfile(path, dtype=np.float32); mu /= np.float32(np.sum(mu, dtype=np.float64))
lv = {N: mu}; del mu
for k in range(N-1, 0, -1):
    lv[k] = lv[k+1].reshape(3, -1).sum(axis=0)
    if k + 1 > 2*kmax: del lv[k+1]
def digs(v, k): return "".join(str((v // 3**i) % 3) for i in range(k))
def share(v, k, target):
    T = target % 3**k; c = 0
    for i in range(k):
        if (v // 3**i) % 3 == (T // 3**i) % 3: c += 1
        else: break
    return c
def rank(k, y):
    if y % 3 == 0: return float('nan')
    f = lv[k]; u = f[np.arange(3**k) % 3 != 0]
    return float(np.mean(u < f[y]))
print(" k   R_k     xbar digits     t digits        sh(-1) sh(-2)  rank f(xbar)  rank f(t)")
for k in range(1, kmax+1):
    A = lv[2*k].reshape(3**k, 3**k); B = lv[k].astype(np.float64)
    cols = np.arange(3**k) % 3 != 0
    r = (A[:, cols].astype(np.float64)*3**k)/B[cols][None, :]
    i = np.unravel_index(int(np.argmin(r)), r.shape); R = float(r[i])
    t = int(i[0]); xb = int(np.arange(3**k)[cols][i[1]]); del r
    print(f"{k:2d}  {R:.4f}  {digs(xb,k):<14s}  {digs(t,k):<14s}  {share(xb,k,-1):3d}   {share(xb,k,-2):3d}"
          f"    {rank(k,xb):.3f}        {rank(k,t):.3f}", flush=True)

# thin-parent doubling ratio: restrict to parents with f_k(xbar) <= theta (f_k = 3^k nu_k, unit mean 1.5)
print("thin-parent doubling R♭_k(theta) = min over xbar with f_k(xbar) <= theta; then m_2k/m_k")
ths = [1.5, 1.0, 0.75]
print(" k   " + "  ".join(f"th={t:<5}" for t in ths) + "   m_2k/m_k")
for k in range(1, kmax+1):
    A = lv[2*k].reshape(3**k, 3**k); B = lv[k].astype(np.float64)
    fk = 3**k * B
    cols = np.arange(3**k) % 3 != 0
    colmin = A.min(axis=0).astype(np.float64) * 3**k
    out = []
    for th in ths:
        sel = cols & (fk <= th)
        out.append(float((colmin[sel] / B[sel]).min()) if sel.any() else float('nan'))
    v2 = lv[2*k].copy(); v2[0::3] = np.inf; vk = B.copy(); vk[0::3] = np.inf
    mr = (3**(2*k) * float(v2.min())) / (3**k * float(vk.min())); del v2
    print(f"{k:2d}  " + "  ".join(f"{v:.4f}  " for v in out) + f"   {mr:.4f}", flush=True)
