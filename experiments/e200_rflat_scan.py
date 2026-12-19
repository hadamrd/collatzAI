"""Item 215: thin-parent doubling ratio Rflat_k(theta) = min over unit parents with f_k(xbar) <= theta
of min_t f_{2k}(xbar + 3^k t) / f_k(xbar).  f_k = 3^k nu_k.  usage: law.bin N kmax "th1,th2,..." """
import sys, numpy as np
path, N, kmax = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
ths = [float(t) for t in sys.argv[4].split(",")]
mu = np.fromfile(path, dtype=np.float32); mu /= np.float32(np.sum(mu, dtype=np.float64))
lv = {N: mu}; del mu
for k in range(N-1, 0, -1):
    lv[k] = lv[k+1].reshape(3, -1).sum(axis=0)
    if k + 1 > 2*kmax: del lv[k+1]
print(" k  " + " ".join(f"th={t:<6}" for t in ths) + "  (fraction of unit parents thin at each theta)")
for k in range(1, kmax+1):
    A = lv[2*k].reshape(3**k, 3**k); B = lv[k].astype(np.float64)
    fk = 3**k * B; cols = np.arange(3**k) % 3 != 0
    ratio = A.min(axis=0).astype(np.float64) * 3**k / np.where(B > 0, B, 1)
    vals, fr = [], []
    for th in ths:
        sel = cols & (fk <= th)
        vals.append(float(ratio[sel].min()) if sel.any() else float('nan'))
        fr.append(float(sel.sum() / cols.sum()))
    print(f"{k:2d}  " + " ".join(f"{v:.4f}  " for v in vals) + "  " + " ".join(f"{f:.3f}" for f in fr), flush=True)
