"""e189 (item 194): rate of the unit-translation shells T(d) = max_{u unit mod 3^d} S_d(z+u)/s_d,
S_d(u) = K_d(u) - K_{d-1}(u mod 3^{d-1}),  K_d(u) = 3^d sum_x mu_d(x) mu_d(x+u)  (circular autocorrelation, natural coords).
usage: law.bin N dmax"""
import sys, numpy as np
path, N, dmax = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
mu = np.fromfile(path, dtype=np.float32); mu /= np.float32(np.sum(mu, dtype=np.float64))
lv = {N: mu}; del mu
for k in range(N-1, 0, -1): lv[k] = lv[k+1].reshape(3, -1).sum(axis=0)
def Kall(d):
    M = 3**d; F = np.fft.rfft(lv[d].astype(np.float64)); return M*np.fft.irfft(np.abs(F)**2, n=M)
prev = Kall(1); Tp = None
for d in range(2, dmax+1):
    Kd = Kall(d); M = 3**d; u = np.arange(M); S = Kd - prev[u % 3**(d-1)]; s_d = S[0]
    un = u[u % 3 != 0]; i = int(np.argmax(S[un])); T = S[un][i]/s_d; um = int(un[i])
    print(f"d={d}: s_d={s_d:.6e} T(d)={T:+.6e} at u={um} (v3(u-1)={next(k for k in range(d+1) if (um-1) % 3**(k+1) or k == d)})"
          + (f"  ratio {T/Tp:.4f}" if Tp else ""), flush=True)
    Tp = T; prev = Kd
