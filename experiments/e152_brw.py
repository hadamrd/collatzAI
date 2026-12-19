"""e152 (item 119): is sup_j of the shell sum a branching random walk on the 3-adic tree?
S_c(j) = sum_{k' unit mod 3^c} P^{(c)}_{k'} cos(2 pi k' j / 3^c) depends on j mod 3^c (node at depth c; 3 children per node).
K_m(T_j) = sum_{c<=m} S_c(j).  For the class v3(j) = 0 (units j), deep shells c >= 2:
  s_c   = sd over units j mod 3^c of S_c(j)       (per-shell spread)
  corr  = correlation over j of S_c(j) and S_{c+1}(j)  (cross-shell dependence; BRW independence predicts ~0)
  child = correlation of S_{c+1} between siblings (same j mod 3^c)
BRW (independent Gaussian increments, zero drift) max prediction over depth c0..m: sum_c s_c sqrt(2 ln 3).
Compares with the actual max_j sum_{c=2}^m S_c(j) over units j.  usage: law.bin N theta m"""
import sys, numpy as np
path, N, th, m = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
mu = np.fromfile(path, dtype=np.float32); mu = mu/np.float32(np.sum(mu, dtype=np.float64))
lv = {N: mu}
for k in range(N-1, 0, -1): lv[k] = lv[k+1].reshape(3, -1).sum(axis=0)
M = 3**m; mod = 3*M
p4 = np.empty(M, dtype=np.int64); p4[0] = 1; f = 1
while f < M:
    n = min(f, M-f); p4[f:f+n] = (p4[:n]*pow(4, f, mod)) % mod; f += n
nu = lv[m].astype(np.float64)[(p4 - 1)//3 % M]; del p4
P = np.abs(np.fft.fft(nu))**2; del nu
j = np.arange(M); units = (j % 3 != 0)
total = np.zeros(M); prev = None; sds = []
for c in range(1, m+1):
    kp = np.arange(1, 3**c); kp = kp[kp % 3 != 0]
    wf = np.zeros(3**c); wf[kp] = P[kp*3**(m-c)]
    Sc_small = np.fft.fft(wf).real                       # S_c(j) for j mod 3^c
    Sc = np.tile(Sc_small, 3**(m-c))                     # lift to j mod 3^m
    if c >= 2:
        total += Sc
        u = units[:3**c]; vals = Sc_small[u]; sd = vals.std(); sds.append((c, sd))
        cr = np.corrcoef(prev[units], Sc[units])[0, 1] if prev is not None else float('nan')
        # sibling correlation at depth c: S_c at j and j + 3^(c-1) (same parent mod 3^(c-1))
        sib = np.corrcoef(Sc_small[u], np.roll(Sc_small, -3**(c-1))[u])[0, 1]
        print(f"c={c:2d}: mean {vals.mean():+.5f}  sd {sd:.5f}  max {vals.max():+.4f}  corr(S_c-1,S_c) {cr:+.3f}  sibling corr {sib:+.3f}", flush=True)
    prev = Sc
pred = sum(sd for c, sd in sds)*np.sqrt(2*np.log(3))
act = total[units].max()
# running max along depth (actual) vs BRW prediction prefix
print(f"actual max over units j of sum_(c=2..{m}) S_c(j) = {act:+.4f} at j={int(j[units][np.argmax(total[units])])} "
      f"(excess over Q_0 = {act - 1/3:+.4f}, cf. item 114 delta_0);  independent-BRW prediction sum_c s_c sqrt(2 ln 3) = {pred:+.4f}")
