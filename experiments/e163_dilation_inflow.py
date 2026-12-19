"""e163 (item 138): split the refined 2Z+1 spectrum V_w (e162) into its exact single-branch self-loop transport and the inflow:
  V_w = p1^2 * D1 V_{w-1} + I_w,   (D1 V)(u0,k) = sum_{y mod 3^L: 1+3y=u0, y=2 (3)} V(2y mod 3^L, 2^{-1} k)
(derivation: branch a=1 on both members; Z'=2Z+1+3^w delta <=> Y'=2Y+1+3^(w-1) 2 delta).  Reports: identity check of the split
via the ratio |I|/|V| (must be < 1 and stable), inflow mass share and rate (mass = |sum_u0 V(u0,0)|, normalized by W's mass ratio),
inflow non-constant share |N I|/|I| and |N I|/|N V|.  usage: law.bin N theta L wmin wmax"""
import sys, numpy as np
sys.argv = sys.argv
exec(open('e162_dilation_spectrum.py').read().split('print(f"theta={th}')[0])     # reuse loaders, Nproj, spectra
p1sq = (1-th)**2; inv2 = pow(2, -1, B)
D1 = np.zeros((nU*B, nU*B))
for u in U0:
    y0 = (u - 1)//3
    for e in range(3):
        y = (y0 + 3**(L-1)*e) % B
        if y % 3 != 2: continue
        uy = (2*y) % B
        for k in range(B): D1[iu[u]*B + k, iu[uy]*B + (inv2*k) % B] += 1.0
print(f"theta={th} L={L}: p1^2 = {p1sq:.4f}, 1-theta^2 = {1-th*th:.4f}")
pv = None
for w in range(wmin, wmax+1):
    Vm, Wm = spectra(w); Wmass = Wm[:, 1:].sum()
    if pv is not None:
        Vp, Wp, Ip_mass = pv
        I = Vm.ravel() - p1sq*(D1 @ Vp.ravel()); I = I.reshape(nU, B)
        mV = abs(Vm[:, 0].sum()); mI = abs(I[:, 0].sum()); mr = Wmass/Wp
        nI, nNI, nNV = np.linalg.norm(I), np.linalg.norm(Nproj(I)), np.linalg.norm(Nproj(Vm))
        rate = (mI/Ip_mass/mr) if Ip_mass else float('nan')
        LV = Nproj((p1sq*(D1 @ Vp.ravel())).reshape(nU, B)); NI = Nproj(I)
        cIL = float(np.vdot(LV.ravel(), NI.ravel()).real/(np.linalg.norm(LV)*np.linalg.norm(NI)))
        cIL_c = complex(np.vdot(LV.ravel(), NI.ravel())/np.vdot(LV.ravel(), LV.ravel()))
        print(f"      slaving: cos(N I_w, N loop V_w-1) = {cIL:+.4f}; best complex scalar N I ≈ c N loopV: c = {cIL_c.real:+.4f}{cIL_c.imag:+.4f}i;"
              f" residual {np.linalg.norm(NI - cIL_c*LV)/np.linalg.norm(NI):.3f}")
        print(f" w={w}: |I|/|V| {nI/np.linalg.norm(Vm):.4f}; inflow mass share {mI/mV:.4f}, mass rate {rate:.4f};"
              f" |N I|/|I| {nNI/nI:.4f}; |N I|/|N V| {nNI/nNV:.4f}", flush=True)
        pv = (Vm, Wmass, mI)
    else:
        pv = (Vm, Wmass, 0.0)
