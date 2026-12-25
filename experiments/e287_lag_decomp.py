"""e287: lag decomposition of the layer excess (attack on 'why g = 2').
Exact: W(phi) = A2 sum_d q^|d| e(d phi), q = th^2, so lambda_k - Mbar_k = 2 A2 sum_{d>=1} q^d (Phi_d - Phibar_d),
Phi_d = sum_{3 not| u} p_u cos(2 pi u d l / 3^k) (lag-d autocorrelation of the new layer under U_g; p = layer spectrum),
Phibar_d = Haar value (0 for 3^{k-1} not| d).  Reports Phi_1..Phi_4 by depth and checks the reconstruction of lambda_k.
Usage: python e287_lag_decomp.py THETA kmin kmax g [g ...]
"""
import sys, numpy as np
from importlib.machinery import SourceFileLoader
e = SourceFileLoader('e286', 'e286_layer_spectrum.py').load_module()
th, k0, k1 = float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]); gs = [int(a) for a in sys.argv[4:]]
A2 = 3*(1-th)/(1+th); q = th*th
for g in gs:
    print(f"# g={g} theta={th}:  k  excess(lambda-Mbar)  2A2 q Phi1  | Phi1  Phi2  Phi3  Phi4 | recon err")
    for k in range(k0, k1+1):
        Mk = 3**k; S, l = e.spectrum(g, th, k); u = np.arange(Mk); pr = u % 3 != 0
        p = S[pr]/S[pr].sum(); up = u[pr]
        Phi = [np.sum(p*np.cos(2*np.pi*((up*d*l) % Mk)/Mk)) for d in range(0, 60)]
        Hbar = lambda d: (np.mean(np.cos(2*np.pi*((up*d) % Mk)/Mk)))
        lam = A2*(1 + 2*sum(q**d*Phi[d] for d in range(1, 60)))
        Mb = A2*(1 + 2*sum(q**d*Hbar(d) for d in range(1, 60)))
        ph = ((up*l) % Mk)/Mk; W = A2*(1-q*q)/np.abs(1-q*np.exp(2j*np.pi*ph))**2
        err = abs(lam - (W*p).sum())
        print(f"  {k:2d}  {lam-Mb:+.3e}  {2*A2*q*Phi[1]:+.3e} | " + " ".join(f"{Phi[d]:+.2e}" for d in range(1, 5)) + f" | {err:.1e}")
