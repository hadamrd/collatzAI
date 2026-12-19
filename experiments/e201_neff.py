"""Item 216: effective number of compatible words N_eff(xbar) = nu_k(xbar)^2 / nu2_k(xbar),
nu2 = same recursion with squared letter weights p_a^2 (exact; e41 FFT in discrete-log coords).
Reports over units: geometric mean of N_eff, min over thin parents (f_k <= th), N_eff at -1 and -1/2,
and the heuristic ((1+q)/(3(1-q)))^k.  usage: q kmax th"""
import sys, numpy as np
from e41_syracuse_atoms import pow_table

def laws(kmax, q, square):
    mu = None; pw_prev = None
    for n in range(1, kmax + 1):
        M = 3 ** n; P = 2 * 3 ** (n - 1)
        pw = pow_table(M, P)
        dlog = np.full(M, -1, dtype=np.int64); dlog[pw] = np.arange(P)
        if n == 1:
            nu = np.zeros(P); nu[dlog[1]] = 1.0
        else:
            nu = np.bincount(dlog[(1 + 3 * pw_prev) % M], weights=mu, minlength=P)
        a = np.arange(1, P + 1, dtype=np.float64)
        w = np.zeros(P)
        if square:
            w[(-np.arange(1, P + 1)) % P] = (1 - q)**2 * np.power(q, 2*(a - 1)) / (1 - q ** (2*P))
        else:
            w[(-np.arange(1, P + 1)) % P] = (1 - q) * np.power(q, a - 1) / (1 - q ** P)
        mu = np.fft.irfft(np.fft.rfft(nu) * np.fft.rfft(w), n=P)
        pw_prev = pw
        full = np.zeros(M); full[pw] = mu
        yield n, full

q = float(sys.argv[1]); kmax = int(sys.argv[2]); th = float(sys.argv[3])
pred = (1 + q) / (3 * (1 - q))
print(f"q={q}  heuristic growth factor (1+q)/(3(1-q)) = {pred:.4f}")
print(" k  geomean N_eff  ratio   min N_eff(thin f<=th)  N_eff(-1)  N_eff(-1/2)  corr(log f, log N)")
prev = None
for (k, f1), (_, f2) in zip(laws(kmax, q, False), laws(kmax, q, True)):
    M = 3 ** k; units = np.arange(M) % 3 != 0
    ne = np.where(units, f1**2 / np.where(f2 > 0, f2, 1), np.nan)
    fk = M * f1
    gm = float(np.exp(np.nanmean(np.log(ne[units]))))
    thin = units & (fk <= th)
    mn = float(ne[thin].min()) if thin.any() else float('nan')
    xm1 = M - 1; xh = (M - 1) // 2
    c = float(np.corrcoef(np.log(fk[units]), np.log(ne[units]))[0, 1]) if k > 1 else float('nan')
    r = "" if prev is None else f"{gm/prev:.4f}"
    print(f"{k:2d}  {gm:12.3f}  {r:6s}  {mn:12.3f}        {ne[xm1]:9.3f}  {ne[xh]:9.3f}   {c:+.3f}", flush=True)
    prev = gm
