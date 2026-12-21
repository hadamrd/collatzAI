"""e286: director's orders (17) item 2: does the layer spectrum |kappa_k^(u)|^2 sit at small ordinary |u| for every g?

kappa_k = law of log_4(1+3Y) on Z/3^k (e267/e283 recursion), S_u = |kappa_k^(u)|^2 for 3 does not divide u (the layer-k
spectrum entering lambda_k = sum_u W(e(u l/3^k)) S_u / sum_u S_u, l = log_4 g^2).  For each g we report:
  (a) mass fraction of S on |u| < 3^{k-j} (u centred in (-3^k/2, 3^k/2]), j = 1..5, against the Haar share;
  (b) the same for the PHASE |u l / 3^k mod 1| < 3^{-j}: what actually meets the Poisson peak;
  (c) lambda_k recomputed from S (check against delta ratios of e283).
Usage: python e286_layer_spectrum.py THETA k g [g ...]
"""
import sys, numpy as np
from importlib.machinery import SourceFileLoader
e283 = SourceFileLoader('e283', 'e283_g2_layers.py').load_module()
xp = e283.xp

def spectrum(g, th, k):
    K = k + 1; pw, dl = e283.tables(K); MT = 3**(K+1)
    m = int(dl[(-g) % MT]); mm = xp.asarray(np.array([m], dtype=np.int64))
    Khat = xp.ones((1, 1), dtype=complex)
    for j in range(1, k+1):
        N = 3**(j-1); Mj = 3**j
        xi = xp.arange(N, dtype=xp.int64)
        z = xp.exp(2j*np.pi*(((mm[:, None] % N)*xi[None, :]) % N)/N)
        den = 1 - th*th*z*z
        nu_p = xp.fft.ifft(Khat*((1-th)*th*z*z/den), axis=1).real
        nu_m = xp.fft.ifft(Khat*((1-th)*z/den), axis=1).real
        p4 = pw[:N] % Mj
        xs = np.concatenate([p4, (Mj - p4) % Mj])
        idx = xp.asarray((dl[1 + 3*xs] % Mj).astype(np.int64))
        kap = xp.zeros((1, Mj)); kap[:, idx] = xp.concatenate([nu_p, nu_m], axis=1)
        Khat = xp.fft.fft(kap, axis=1)
    S = xp.abs(Khat[0])**2
    S = xp.asnumpy(S) if xp is not np else S
    return S, (2*m) % 3**k

if __name__ == '__main__':
    th, k = float(sys.argv[1]), int(sys.argv[2]); gs = [int(a) for a in sys.argv[3:]]
    A2 = 3*(1-th)/(1+th); r = th*th; Mk = 3**k
    u = np.arange(Mk); prim = u % 3 != 0
    uc = np.where(u > Mk//2, u - Mk, u)
    print(f"theta={th} k={k}.  Haar share of |u|<3^(k-j): " + " ".join(f"j{j}:{np.mean(np.abs(uc[prim]) < 3**(k-j)):.4f}" for j in range(1, 6)))
    for g in gs:
        S, l = spectrum(g, th, k); Sp = S[prim]; tot = Sp.sum()
        ph = ((uc[prim] * l) % Mk) / Mk; ph = np.minimum(ph, 1 - ph)
        W = A2*(1-r*r)/np.abs(1 - r*np.exp(2j*np.pi*ph))**2
        lam = (W*Sp).sum()/tot
        a = " ".join(f"{(Sp[np.abs(uc[prim]) < 3**(k-j)].sum()/tot):.4f}" for j in range(1, 6))
        b = " ".join(f"{(Sp[ph < 3.0**(-j)].sum()/tot):.4f}" for j in range(1, 6))
        lc = l if l <= Mk//2 else l - Mk
        print(f"g={g} (l={lc} mod 3^{k}) lambda_k={lam:.8f} | size |u|<3^(k-j), j=1..5: {a} | phase<3^-j: {b}")

def shells(g, th, k):
    """excess decomposition by phase shell j: {3^-(j+1) <= |phi| < 3^-j}: S share / Haar share and the contribution
    sum_shell (W - Wbar)(S/tot - 1/N) to lambda_k - Wbar (sums to it exactly) (Wbar = Haar mean of W over primitive u = Mbar_k)."""
    A2 = 3*(1-th)/(1+th); r = th*th; Mk = 3**k
    u = np.arange(Mk); prim = u % 3 != 0; uc = np.where(u > Mk//2, u - Mk, u)
    S, l = spectrum(g, th, k); Sp = S[prim]; p = Sp/Sp.sum()
    ph = ((uc[prim]*l) % Mk)/Mk; ph = np.minimum(ph, 1-ph)
    W = A2*(1-r*r)/np.abs(1 - r*np.exp(2j*np.pi*ph))**2; Wbar = W.mean()
    jj = np.floor(-np.log(np.maximum(ph, 1e-300))/np.log(3) + 1e-9).astype(int)
    rows = []
    for j in range(0, k):
        s = jj == j
        rows.append((j, p[s].sum()/s.mean(), ((W[s]-Wbar)*(p[s]-1.0/len(p))).sum()))
    return (W*p).sum(), Wbar, rows
