"""e162 (item 137): refined digit spectrum of the dilation pair state z' = 2z+1 (the 2Z+1 state of sigma_status).
V_w(u0,k) = sum_{y mod 3^w, 1+3y = u0 (3^L)} sum_delta G(y,delta) e(k delta/3^L),
G(y,delta) = sum_t mu(y + 3^w t) mu(2(y + 3^w t) + 1 + 3^w delta)       (top block of 2z+1 is 2t + carry(y))
          => V(y,k) = conj(F[k, y']) * exp(-2 pi i k carry/3^L) * F[2k, y],   F = fft_t mu(y + 3^w t),  y' = (2y+1) mod 3^w.
Pre-registered (item 137): the orbit-non-constant L2 part of V_w decays, normalized by W's k!=0 mass ratio, at 1 - theta^2 (+-0.02).
Also prints the rate of |V_w(.,0)| summed (pair mass of 2Z+1 at depth w, normalized the same way) for comparison with the slow mode.
usage: law.bin N theta L wmin wmax"""
import sys, numpy as np
path, N, th, L, wmin, wmax = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
mu = np.fromfile(path, dtype=np.float32); mu = mu/np.float32(np.sum(mu, dtype=np.float64))
lv = {N: mu}
for k in range(N-1, 0, -1): lv[k] = lv[k+1].reshape(3, -1).sum(axis=0)
B = 3**L; U0 = [u for u in range(B) if u % 3 == 1]; iu = {u: i for i, u in enumerate(U0)}; nU = len(U0)
vk = np.array([L if k == 0 else next(e for e in range(L) if k % 3**(e+1)) for k in range(B)])
def Nproj(V):
    out = V.copy()
    for e in range(L+1):
        S = vk == e; out[:, S] -= out[:, S].mean(axis=1, keepdims=True)
    return out
def spectra(w):
    P = 3**w; F = np.fft.fft(lv[w+L].astype(np.float64).reshape(B, P), axis=0)       # [k, y]
    y = np.arange(P); yp = (2*y + 1) % P; car = (2*y + 1)//P; k = np.arange(B)
    V = np.conj(F[:, yp])*np.exp(-2j*np.pi*np.outer(k, car)/B)*F[(2*k) % B, :]
    Wd = np.abs(F)**2; u0 = (1 + 3*y) % B
    Vm = np.zeros((nU, B), complex); Wm = np.zeros((nU, B))
    for u in U0:
        s = u0 == u; Vm[iu[u]] = V[:, s].sum(axis=1); Wm[iu[u]] = Wd[:, s].sum(axis=1)
    return Vm, Wm
print(f"theta={th} L={L}: 1-theta^2 = {1-th*th:.4f}")
pv = None
for w in range(wmin, wmax+1):
    Vm, Wm = spectra(w); nV = np.linalg.norm(Nproj(Vm)); Wmass = Wm[:, 1:].sum(); Vmass = abs(Vm[:, 0].sum())
    if pv is not None:
        mr = Wmass/pv[1]
        print(f" w={w}: |N V| rate {nV/pv[0]/mr:.4f}; 2Z+1 pair-mass rate {Vmass/pv[2]/mr:.4f}; |N V|/|V| {nV/np.linalg.norm(Vm):.4f}", flush=True)
    pv = (nV, Wmass, Vmass)
