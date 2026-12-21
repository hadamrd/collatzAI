"""e323: LE2 growing window in Fourier form (orders 26, L).

Phi_k depends on m mod 3^k (g = -4^m). Let Phihat_k(eta) = 3^{-k} sum_m Phi_k(m) e(-eta m/3^k).  For a class m0 mod 3^{k-w}:
  V_{w,k}(m0) = E_{s mod 3^w} Phi_k(m0 + s 3^{k-w})^2 = sum_{r mod 3^w} | sum_{eta = r (3^w)} Phihat_k(eta) e(eta m0/3^k) |^2
(exact; the average over the subgroup 3^{k-w}Z/3^kZ is a complete character sum). Check: vs direct averages (e313), err < 1e-12.
Diagnostic: m-spectral mass of Phi_k by 3-adic valuation of eta, and the share carried by eta = 0 mod 3^w
(frequencies the top-w-digit average cannot dephase):  M_w(k) = sum_{3^w | eta} |Phihat|^2 / sum |Phihat|^2.
For an i.i.d. random function M_w = 3^{-w}.  LE2-W needs the per-class version of this to contract level to level.
Usage: python e323_le2_mspectrum.py data/e305_th0.5_K12.npz
"""
import sys
import numpy as np

d = np.load(sys.argv[1]); K = int(d['K']); base = d['base']; F1 = d['F1']
MK = 3 ** K; dl = -np.ones(MK, np.int64); p = 1
for j in range(3 ** (K - 1)):
    dl[p] = j; p = p * 4 % MK
m_all = dl[(-base) % MK]
print(f"e323 theta={float(d['theta'])} K={K}")
for k in range(4, K):
    Mk = 3 ** k
    mk = m_all % Mk
    phi = np.full(Mk, np.nan)
    phi[mk] = F1[:, k]
    # consistency: Phi_k is a function of m mod 3^k
    spread = np.abs(F1[:, k] - phi[mk]).max()
    ok = ~np.isnan(phi)
    if not ok.all():
        print(f"k={k}: only {ok.sum()} of {Mk} residues m mod 3^k present; skip"); continue
    sh = (np.arange(Mk) % 3 != 0)
    f = np.where(sh, phi, 0.0)  # shell-1 restriction (m != 0 mod 3)
    F = np.fft.fft(f) / Mk  # Fhat(eta) = 3^-k sum_m f(m) e(-eta m / 3^k)  (numpy: exp(-2 pi i eta m / N))
    tot = (np.abs(F) ** 2).sum()
    v = np.zeros(Mk, int)
    eta = np.arange(1, Mk)
    vv = np.zeros(Mk - 1, int); t = eta.copy()
    while True:
        msk = (t % 3 == 0)
        if not msk.any(): break
        vv[msk] += 1; t[msk] //= 3
    mass_v = [(np.abs(F[0]) ** 2) / tot] + [((np.abs(F[1:]) ** 2)[vv == j]).sum() / tot for j in range(k)]
    line = f"k={k:2d} spread={spread:.0e}  mass by v3(eta): " + " ".join(f"{x:.3f}" for x in mass_v[1:6]) + f"  eta=0:{mass_v[0]:.3f}"
    # Parseval check for w = 3 and the 'undephasable' share M_w
    for w in (2, 3, 4):
        if w >= k: continue
        M0 = 3 ** (k - w)
        Vdir = np.bincount(np.arange(Mk) % M0, weights=f ** 2, minlength=M0) / 3 ** w
        # Fourier form
        Vf = np.zeros(M0)
        m0 = np.arange(M0)
        for r in range(3 ** w):
            idx = np.arange(r, Mk, 3 ** w)
            S = (F[idx][None, :] * np.exp(2j * np.pi * np.outer(m0, idx) / Mk)).sum(1) if Mk <= 3 ** 9 else None
            if S is None: break
            Vf += np.abs(S) ** 2
        err = np.abs(Vf - Vdir).max() if Mk <= 3 ** 9 else float('nan')
        Mw = ((np.abs(F) ** 2)[np.arange(0, Mk, 3 ** w)]).sum() / tot
        line += f" | w={w}: Parseval err {err:.0e}, M_w={Mw:.4f} (iid {3.0**-w:.4f})"
    print(line, flush=True)
