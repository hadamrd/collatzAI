"""e173 (items 155-156): does the v=0 argmax of Psi converge 3-adically, and how do shells decay along it?  theta = 1/2.
At v=0: Psi(j,m) = (K_m(T_j) - 1 + s_1/2)/S_m, S_m = s_1 = 2/3 here.  K_c(T_j) depends on j mod 3^c, and K_c(T_{-j}) = K_c(T_j).
Prints, per m: top-5 classes (mod +-), top-2 gap, agreement depth with the previous argmax; then S_c(j*) along the final argmax.
usage: law.bin N mmax"""
import sys, numpy as np
path, N, mmax = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
mu = np.fromfile(path, dtype=np.float32); mu = mu/np.float32(np.sum(mu, dtype=np.float64))
lv = {N: mu}
for k in range(N-1, 0, -1): lv[k] = lv[k+1].reshape(3, -1).sum(axis=0)
del mu
for k in range(mmax+1, N+1): del lv[k]
def Kc(c):
    M = 3**c; mod = 3*M; p4 = np.empty(M, dtype=np.int64); p4[0] = 1; f = 1
    while f < M:
        n = min(f, M-f); p4[f:f+n] = (p4[:n]*pow(4, f, mod)) % mod; f += n
    nu = lv[c].astype(np.float64)[(p4 - 1)//3 % M]; del p4
    P = np.abs(np.fft.rfft(nu))**2; del nu
    return M*np.fft.irfft(P, n=M)
K = {0: np.array([1.0])}
for c in range(1, mmax+1): K[c] = Kc(c)
Q = {c: K[c][0] for c in K}; s = {c: Q[c]-Q[c-1] for c in range(1, mmax+1)}
Sm = lambda m: max(s[c] for c in range(1, m+1))
def depth(a, b):
    k = 0
    while k < 40 and (a - b) % 3**(k+1) == 0: k += 1
    return k
prev = None; arg = {}
for m in range(2, mmax+1):
    M = 3**m; j = np.arange(1, M); j = j[j % 3 != 0]; j = j[j <= M - j]   # canonical rep of {j, -j}
    psi = (K[m][j] - 1 + s[1]/2)/Sm(m)
    top = np.argsort(-psi)[:5]; js = [int(x) for x in j[top]]; ps = psi[top]
    arg[m] = js[0]
    dep = '' if prev is None else f" depth(+-)={max(depth(js[0], prev), depth(js[0], -prev))}"
    print(f"m={m:2d} top: " + ' '.join(f"{a}:{b:.5f}" for a, b in zip(js, ps)) +
          f"  gap12={ps[0]-ps[1]:.2e}  top2 agree mod 3^{max(depth(js[0], js[1]), depth(js[0], -js[1]))}{dep}", flush=True)
    prev = js[0]
for m in sorted(arg):
    if m < 8: continue
    js = arg[m]
    Sc = [K[c][js % 3**c] - K[c-1][js % 3**(c-1)] for c in range(2, m+1)]
    print(f"S_c(j*_{m}={js}), c=2..{m}: " + ' '.join(f"{x:+.4f}" for x in Sc))
js = arg[mmax]; Sc = np.array([K[c][js % 3**c] - K[c-1][js % 3**(c-1)] for c in range(2, mmax+1)])
print("tail |S_c| ratios c=8..: " + ' '.join(f"{abs(Sc[i+1]/Sc[i]):.3f}" for i in range(6, len(Sc)-1)))
