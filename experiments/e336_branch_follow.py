"""e336: follow a persistent resonant branch (l2_geometry 7.8h) to depth K by a single-point log-Fourier recursion.

Same recursion as e267 (exact up to float64), for ONE parameter g = -4^m, built digit by digit:
  level k spectrum depends on m mod 3^{k-1}; the phase Phi_k(m) = sum_{3∤u} p_u cos(2pi 2 m u / 3^k) on m mod 3^k.
At each level the three candidate top digits share the spectrum; we take the forced digit (from --seed m mod 3^s)
for k <= s, and afterwards the greedy digit maximizing Phi_k (the persistent lift).  Prints Phi_k, the three lifts,
the local ratio rho = mean(lifts^2)/Phi_{k-1}^2, lambda_k, pi_k*|P_k|.
Check: with --seed = branch A residue (114860 mod 3^11, from e335) the values for k <= 12 must reproduce e324 K = 13
(Phi: 0.2472, 0.2475, 0.2493, 0.2492, 0.2496 at k = 8..12; lambda_12 = 1.1287).
Usage: python e336_branch_follow.py theta K [--seed M --s S]
"""
import sys, time
import numpy as np

th = float(sys.argv[1]); K = int(sys.argv[2])
seed, s = 0, 0
for i, a in enumerate(sys.argv):
    if a == '--seed': seed = int(sys.argv[i + 1])
    if a == '--s': s = int(sys.argv[i + 1])
A2 = 3 * (1 - th) / (1 + th); r = th * th
MT = 3 ** (K + 1)
t0 = time.time()
dl = np.full(MT, -1, dtype=np.int32)
pw = np.array([1], dtype=np.int64); step = 4
while len(pw) < 3 ** K:
    pw = np.concatenate([pw, (pw * step) % MT]); step = (step * step) % MT
pw = pw[:3 ** K]
dl[pw] = np.arange(3 ** K, dtype=np.int32)
print(f"e336 theta={th} K={K} seed={seed} s={s}  table {time.time()-t0:.1f}s", flush=True)

m = 0                      # m mod 3^{k-1} known before level k
Khat = np.ones(1, dtype=complex)
prevPhi = None
print(" k  digit  Phi_k      lifts(t=0,1,2)                 rho     lambda_k   pi|P|")
for k in range(1, K + 1):
    N = 3 ** (k - 1); Mk = 3 ** k
    xi = np.arange(N)
    z = np.exp(2j * np.pi * ((m % N) * xi % N) / N)
    den = 1 - th * th * z * z
    nu_p = np.fft.ifft(Khat * ((1 - th) * th * z * z / den)).real
    nu_m = np.fft.ifft(Khat * ((1 - th) * z / den)).real
    p4 = pw[:N] % Mk
    xs = np.concatenate([p4, (Mk - p4) % Mk])
    idx = dl[1 + 3 * xs].astype(np.int64) % Mk
    kap = np.zeros(Mk); kap[idx] = np.concatenate([nu_p, nu_m])
    del nu_p, nu_m, z, den
    Khat = np.fft.fft(kap); del kap
    u = np.arange(Mk); prim = (u % 3 != 0)
    S = np.abs(Khat[prim]) ** 2; uu = u[prim]; Ssum = S.sum()
    pik = (S ** 2).sum() / Ssum ** 2
    cands = [m + t * N for t in range(3)]                          # m mod 3^k candidates
    lifts = [float((np.cos(2 * np.pi * ((2 * c * uu) % Mk) / Mk) * S).sum() / Ssum) for c in cands]
    if k <= s:
        t_sel = (seed // N) % 3
    else:
        t_sel = int(np.argmax(lifts))
    msel = cands[t_sel]
    zz = np.exp(2j * np.pi * ((2 * msel * uu) % Mk) / Mk)
    lam = float((A2 * (1 - r * r) / np.abs(1 - r * zz) ** 2 * S).sum() / Ssum)
    rho = (np.mean(np.square(lifts)) / prevPhi ** 2) if prevPhi else float('nan')
    print(f" {k:2d}   {t_sel}   {lifts[t_sel]:+.6f}   [{lifts[0]:+.5f} {lifts[1]:+.5f} {lifts[2]:+.5f}]   {rho:.4f}   {lam:.6f}   {pik*2*3**(k-1):.4f}", flush=True)
    prevPhi = lifts[t_sel]; m = msel
print(f" final m mod 3^{K} = {m}   g mod 3^{K+1} = {(-pow(4, m, 3**(K+1))) % 3**(K+1)}   wall {time.time()-t0:.0f}s")
