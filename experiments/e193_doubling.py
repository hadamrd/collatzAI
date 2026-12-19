"""e193 (item 203): doubling ratio R_k = min_x D_{2k}(x) / D_k(x mod 3^k) over units x mod 3^{2k}
(D_n = 2*3^(n-1) mu_n; ratio = 3^k mu_{2k}(x) / mu_k(x mod 3^k)).  Also m_n = min D_n and the argmin.
usage: law.bin N kmax"""
import sys, numpy as np
path, N, kmax = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
mu = np.fromfile(path, dtype=np.float32); mu /= np.float32(np.sum(mu, dtype=np.float64))
lv = {N: mu}; del mu
for k in range(N-1, 0, -1): lv[k] = lv[k+1].reshape(3, -1).sum(axis=0)
for k in [k for k in lv if k > 2*kmax]: del lv[k]
def mmin(n):
    v = lv[n].copy(); v[0::3] = np.inf; return 2*3**(n-1)*float(v.min())
Rp = None
for k in range(1, kmax+1):
    A = lv[2*k].reshape(3**k, 3**k); B = lv[k].astype(np.float64)
    cols = np.arange(3**k) % 3 != 0
    r = (A[:, cols].astype(np.float64)*3**k)/B[cols][None, :]
    i = np.unravel_index(int(np.argmin(r)), r.shape); R = float(r[i]); x = int(i[0]*3**k + np.arange(3**k)[cols][i[1]])
    del r
    print(f"k={k}: R_k={R:.5f} at x={x}  (m_k={mmin(k):.5f}, m_2k={mmin(2*k):.5f}, m_2k/m_k={mmin(2*k)/mmin(k):.5f})"
          + (f"  R_k/R_(k-1)={R/Rp:.4f}" if Rp else ""), flush=True)
    Rp = R
