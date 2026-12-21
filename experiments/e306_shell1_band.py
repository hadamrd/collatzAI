"""e306: shell-1 lambda band (re-review of overlap_locus 10).  VERIFIED k <= 6; closed form PROVED (paper, Bloch symbol).

Claim: in shell 1 (phase l a unit mod 3) the layer Rayleigh quotient lambda_k = sum_prim W(e(u l/3^k)) |kappa^(u)|^2 /
sum_prim |kappa^(u)|^2, over kappa supported on j != 0 mod 3 (Y a unit => log_4(1+3Y) != 0 mod 3), lies in
    [A2 (1-r)^2 (1+r)/(1-r^3),  A2 (1+r)(1+r^2)/(1-r^3)],  r = theta^2   (1.349 / 0.714 at theta = 1/2),
sharper than the Harnack band [3(1-th)^2/(1+th^2), W(1) = 3 rho0] of l2_geometry 6.2.
Check: generalized eigenvalues of the layer-projected form for k = 3..6, l = 2 (shell 1) and l = 3 (shell 2).
Wrong variant (must fail): support "all j" gives back W(1) (5/3 at 1/2); shell 2 also gives W(1).
Usage: python e306_shell1_band.py
"""
import numpy as np, scipy.linalg as sl
for th in (0.5, 0.51, 0.6):
    A2 = 3*(1-th)/(1+th); r = th*th
    sup_cf = A2*(1+r)*(1+r*r)/(1-r**3); inf_cf = A2*(1-r)**2*(1+r)/(1-r**3)
    for k in (3, 4, 5, 6):
        N = 3**k; u = np.arange(N); prim = u % 3 != 0
        for ell, tag in ((2, 'shell1'), (3, 'shell2')):
            W = A2*(1-r*r)/np.abs(1-r*np.exp(2j*np.pi*u*ell/N))**2
            for supp_name, supp in (('j!=0 mod3', u % 3 != 0), ('all j', np.ones(N, bool))):
                F = np.exp(-2j*np.pi*np.outer(u, u[supp])/N)[prim]       # primitive-frequency image of point masses
                Aw = F.conj().T @ (W[prim, None]*F); B = F.conj().T @ F
                # restrict to range of B (B may be singular)
                ev, V = np.linalg.eigh(B); keep = ev > 1e-9*ev.max(); V = V[:, keep]/np.sqrt(ev[keep])
                e = np.linalg.eigvalsh(V.conj().T @ Aw @ V)
                if k == 6 or supp_name == 'j!=0 mod3':
                    print(f"th={th} k={k} {tag} supp={supp_name:10s}  sup={e.max():.5f} inf={e.min():.5f}   closed form {sup_cf:.5f}/{inf_cf:.5f}   W(1)={A2*(1+r)/(1-r):.5f}")
