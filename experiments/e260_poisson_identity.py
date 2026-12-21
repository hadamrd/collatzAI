"""e260: L2 geometry of mu_g -- Poisson-kernel identity (all g, all theta).

Claim (PROVED on paper, checked here):
  Q_n(g) = sum_{xi mod N} W(z_xi) |kappa_hat(xi)|^2 ,  N = 3^(n-1),
  kappa = law of the discrete log (base 4) of 1+3Y mod 3^n,
  z_xi  = e(xi * ell / N),  4^ell = g^2 mod 3^n,
  W(z)  = 3(1-th)/(1+th) * (1-th^4)/|1-th^2 z|^2   (Poisson kernel, radius th^2).
Corollaries: Haar mean of W = A2 = 3(1-th)/(1+th); W(1) = 3 rho0, rho0=(1+th^2)/(1+th)^2.
Wrong variant (must fail): Poisson radius th instead of th^2.
Also reports the share of spectral mass at resonant frequencies (z = 1).
Usage: python e260_poisson_identity.py g theta nmax
"""
import sys
import numpy as np

def level_laws(g, th, nmax):
    nu = np.array([1.0])
    out = [nu]
    for n in range(1, nmax + 1):
        M = 3 ** n
        T = 2 * 3 ** (n - 1)
        ginv = pow(g, -1, M)
        y = np.arange(3 ** (n - 1))
        base = (1 + 3 * y) % M
        new = np.zeros(M)
        w = (1 - th) * th ** np.arange(T) / (1 - th ** T)
        gp = ginv  # g^{-r}, r = 1..T
        for r in range(1, T + 1):
            x = (gp * base) % M
            np.add.at(new, x, w[r - 1] * nu)
            gp = (gp * ginv) % M
        nu = new
        out.append(nu)
    return out

def check(g, th, nmax):
    laws = level_laws(g, th, nmax)
    A2 = 3 * (1 - th) / (1 + th)
    rho0 = (1 + th * th) / (1 + th) ** 2
    print(f"g={g} theta={th} A2={A2:.6f} 3rho0={3*rho0:.6f} shell={v3(g+1)}")
    for n in range(2, nmax + 1):
        M, N = 3 ** n, 3 ** (n - 1)
        Q = M * np.sum(laws[n] ** 2)
        # discrete log base 4 on 1+3Z mod 3^n
        dlog = np.empty(M, dtype=np.int64)
        p = 1
        for k in range(N):
            dlog[p] = k
            p = (p * 4) % M
        y = np.arange(N)
        K = dlog[(1 + 3 * y) % M]
        kappa = np.zeros(N)
        np.add.at(kappa, K, laws[n - 1])
        kh = np.fft.fft(kappa)
        spec = np.abs(kh) ** 2          # sum = Q_{n-1}
        ell = dlog[(g * g) % M]
        xi = np.arange(N)
        z = np.exp(2j * np.pi * xi * ell / N)
        def Wr(rad):
            return A2 * (1 - rad ** 2) / np.abs(1 - rad * z) ** 2
        rhs = np.sum(Wr(th ** 2) * spec)
        bad = np.sum(Wr(th) * spec)
        res = (xi * ell) % N == 0
        Qm = spec.sum()
        print(f" n={n:2d} Q={Q:.10f} rhs={rhs:.10f} err={abs(Q-rhs):.1e}"
              f" wrong={bad:.6f} HaarMeanW={Wr(th**2).mean():.6f}"
              f" <W>={rhs/Qm:.4f} resShare={spec[res].sum()/Qm:.4f}")

def v3(x):
    v = 0
    while x % 3 == 0:
        x //= 3; v += 1
    return v

if __name__ == "__main__":
    g, th, nmax = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3])
    check(g, th, nmax)
