"""Item 213: check m_{2k} >= min(Rflat_k(theta), theta*u(q)) * m_k  (doubling_route par. 11).
Heavy branch check: min over x with f_k(xbar) > theta of f_{2k}(x) >= theta*u*m_k.
f_k = 3^k nu_k.  usage: law.bin N q kmax"""
import sys, numpy as np
path, N, q, kmax = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
u = (q**2 + q**4) / (1 + q**2 + q**4)
mu = np.fromfile(path, dtype=np.float32); mu /= np.float32(np.sum(mu, dtype=np.float64))
lv = {N: mu}; del mu
for k in range(N-1, 0, -1):
    lv[k] = lv[k+1].reshape(3, -1).sum(axis=0)
    if k + 1 > 2*kmax: del lv[k+1]
ths = [0.5, 1.0, 1.5, 3.0, 1/u]
print(f"q={q} u={u:.4f}; theta list {[round(t,3) for t in ths]}")
print(" k   m_2k/m_k | bound/m_k per theta (min(Rflat, theta*u)) | heavy-branch slack min_heavy f2k/(theta*u*m_k)")
for k in range(1, kmax+1):
    A = lv[2*k].reshape(3**k, 3**k); B = lv[k].astype(np.float64)
    fk = 3**k * B; cols = np.arange(3**k) % 3 != 0
    colmin = A.min(axis=0).astype(np.float64) * 3**(2*k)   # min over lifts of f_2k, per parent
    mk = float(fk[cols].min()); m2k = float(colmin[cols].min())
    b, sl = [], []
    for th in ths:
        thin = cols & (fk <= th); heavy = cols & (fk > th)
        Rf = float((colmin[thin] / fk[thin]).min()) if thin.any() else np.inf
        b.append(min(Rf, th*u))
        sl.append(float(colmin[heavy].min()) / (th*u*mk) if heavy.any() else np.inf)
        assert min(Rf, th*u) * mk <= m2k * (1 + 1e-5), (k, th)
        if heavy.any(): assert colmin[heavy].min() >= th*u*mk*(1 - 1e-5), (k, th)
    print(f"{k:2d}  {m2k/mk:.4f}  | " + " ".join(f"{v:.4f}" for v in b) + "  | "
          + " ".join(f"{v:.2f}" for v in sl), flush=True)
print("all asserts passed")
