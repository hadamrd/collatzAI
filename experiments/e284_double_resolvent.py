"""e284: director's item 3 (2026-12-21 (16)): resolvent structure of f_n for g = 2 and comparators.

Setting: f_n = law of Y_g mod 3^n (vector on [0,3^n)), T_n(y) = (g^2(3y+1) mod 3^{n+1})//3, (U h)(y) = h(T_n y),
R_n = (I - th^2 U_n)^{-1}, K = 3(1-th)^2(1+th^2).
(L) Ladder identity (PROVED paper, any g = 2 mod 3; VERIFIED here): f_{n+1}(x) = 0 on x = 0 mod 3,
      f_{n+1}(x) = (1-th) (R_n f_n)(y),        y = (g x mod 3^{n+1} - 1)/3,  x = 2 mod 3   (odd first letter)
      f_{n+1}(x) = th(1-th) (U_n R_n f_n)(y),  y = (x - 1)/3,               x = 1 mod 3   (even first letter)
    so Q_{n+1}/Q_n = K ||R_n f_n||^2/||f_n||^2 (the LEAN resolvent form).  f_n is built here by (L) and checked against the
    independent fold e260.level_laws for n <= 8.
(3a) With r_n := (I - th^2 U_n) f_n, f_n = R_n r_n exactly, so growth_n = K ||R^2 r||^2/||R r||^2 is an identity.
     The non-trivial version is cross-level: is growth_{n+1} = K ||R_n^2 f_n||^2 / ||R_n f_n||^2 (the "double resolvent")?
(3b) ||R^2 r||^2 ||r||^2 >= ||R r||^4 for every r (R normal; Cauchy-Schwarz).  Reported: the ratio (>= 1).
(3c) Spectral measure of f_n (and r_n) for U_g: eigenphases phi in (-1/2, 1/2] from the cycle DFT; mass fraction within
     |phi| < 3^{-j}, and the Poisson average A2 int P_{th^2} dmu / mu(T) (= growth).
Usage: python e284_double_resolvent.py THETA NMAX g [g ...]
"""
import sys, numpy as np
from importlib.machinery import SourceFileLoader
import contextlib, io

def twist(g, n):
    y = np.arange(3**n, dtype=np.int64)
    return (pow(g, 2, 3**(n+1)) * (3*y + 1)) % 3**(n+1) // 3

def resolvent(f, T, q):
    """R f = (I - q U)^{-1} f, U h = h o T, T a permutation whose cycles all have the same length L (cosets)."""
    # cycle length L = order of T: find from the cycle of 0
    L = 1; y = T[0]
    while y != 0: y = T[y]; L += 1
    S = f.copy(); Tm = T.copy(); m = 1          # S = sum_{i<m} q^i U^i f, Tm = T^m
    while m < L:                                 # L is a power of 3 (cycles are cosets in Z/3^n)
        S1 = S[Tm]; Tm2 = Tm[Tm]; S2 = S[Tm2]
        S = S + q**m * S1 + q**(2*m) * S2
        Tm = Tm2[Tm]; m *= 3
    assert m == L
    return S / (1 - q**L), L

def spectral(f, T, L):
    """eigenphases and masses of f for U (cycle DFT). Returns phases phi in (-1/2,1/2], masses |coef|^2 (sum = ||f||^2)."""
    N = len(f); seen = np.zeros(N, bool); phis = []; ws = []
    for s in range(N):
        if seen[s]: continue
        cyc = np.empty(L, dtype=np.int64); y = s
        for i in range(L): cyc[i] = y; seen[y] = True; y = T[y]
        c = np.fft.fft(f[cyc]) / np.sqrt(L)       # U shifts the cycle by +1: eigenvalue e(k/L) for np.fft index k
        k = np.arange(L); phi = k / L; phi[phi > 0.5] -= 1
        phis.append(phi); ws.append(np.abs(c)**2)
    return np.concatenate(phis), np.concatenate(ws)

def laws(g, th, nmax):
    q = th*th; fs = [np.array([1.0])]; Rs = []
    for n in range(nmax):
        f = fs[-1]; T = twist(g, n); Rf, L = resolvent(f, T, q); Rs.append((T, Rf, L))
        M = 3**(n+1); x = np.arange(M, dtype=np.int64); new = np.zeros(M)
        c2 = x % 3 == 2; c1 = x % 3 == 1
        new[c2] = (1-th) * Rf[((g*x[c2]) % M - 1)//3]
        new[c1] = th*(1-th) * Rf[T[(x[c1]-1)//3]]
        fs.append(new)
    return fs, Rs

if __name__ == '__main__':
    th, nmax = float(sys.argv[1]), int(sys.argv[2]); gs = [int(a) for a in sys.argv[3:]]
    q = th*th; K = 3*(1-th)**2*(1+th*th); A2 = 3*(1-th)/(1+th)
    with contextlib.redirect_stdout(io.StringIO()):
        e260 = SourceFileLoader('e260', 'e260_poisson_identity.py').load_module()
    for g in gs:
        fs, Rs = laws(g, th, nmax)
        Lb = e260.level_laws(g, th, min(nmax, 8))
        err = max(np.max(np.abs(fs[n] - np.asarray(Lb[n]))) for n in range(len(Lb)))
        Q = [3**n * np.sum(f**2) for n, f in enumerate(fs)]
        print(f"# g={g} theta={th}: ladder law vs e260 fold (n<=8): max abs err {err:.1e}")
        print(" n   growth=Q+/Q   K|Rf|^2/|f|^2   dbl-res pred(n+1)   growth(n+1)   CS ratio(3b)   "
              "mu_f |phi|<1/9   mu_f |phi|<1/27   mu_r |phi|<1/9   cycle L")
        for n in range(nmax - 1):
            T, Rf, L = Rs[n]; f = fs[n]
            g_n = Q[n+1]/Q[n]; pred = K*np.sum(Rf**2)/np.sum(f**2)
            RRf, _ = resolvent(Rf, T, q)
            dbl = K*np.sum(RRf**2)/np.sum(Rf**2)          # K |R^2 f|^2/|R f|^2 at level n
            r = f - q*f[T]                                 # f = R r
            cs = np.sum(f**2)**0 * (np.sum(RRf**2)*np.sum(f**2)) / np.sum(Rf**2)**2   # with r -> f: |R^2 f|^2|f|^2/|Rf|^4
            phi, w = spectral(f, T, L); phr, wr = spectral(r, T, L)
            fr = lambda ph, ww, a: ww[np.abs(ph) < a].sum()/ww.sum()
            print(f"{n:2d}  {g_n:11.7f}  {pred:12.7f}   {dbl:14.7f}     {Q[n+2]/Q[n+1]:11.7f}   {cs:10.6f}   "
                  f"{fr(phi, w, 1/9):10.5f}   {fr(phi, w, 1/27):10.5f}   {fr(phr, wr, 1/9):10.5f}   {L}")
