"""e324 (patched copy of e267, orders 26 L): adds VF[w] = frozen-spectrum top-w-digit average
  VF_w(m) = sum_{r in (Z/3^w)^*} | sum_{2u = r (3^w)} p_u(m) e(2um/3^k) |^2  (spectrum frozen at m, phase averaged over top w digits),
for w in WS, to test (LS) VF/pi bounds and (T) |V - mean_s VF| / V (l2_geometry 7.8e).  Check: w = k reproduces Phi_1^2 averaged... (see e325).
Original e267 docstring follows.
e267: Layer Equidistribution (CONJ LE) pushed to depth K = 10..13 by a log-coordinate Fourier recursion (GPU).

Claim checked (VERIFIED numerics, not a proof): E_g|lambda_k(g) - Mbar_k| decays geometrically (~0.56/layer, e263/e264
measured k <= 7), g uniform over g = 2 mod 3 mod 3^{k+1}.  Also: E Q_k, per-g max/min lambda, and the exceptional
branch statistics of l2_geometry 6.6 (fraction / max of S_j = sum_{k=2}^{j} log lambda_k).

Method (exact up to float64 rounding).  Units mod 3^k are +-4^j, j in Z/3^{k-1}; write g = -4^m (m = log_4(-g)).
Y = g^{-a}(1+3Y'), so in log coordinates one letter is the shift j -> j - a m with sign (-1)^a, and the geometric sum
over a is the Fourier multiplier (z = e(m xi / N), N = 3^{k-1}, DFT f(j+c) <-> e(c xi/N) F):
    odd a:  (1-th) z / (1 - th^2 z^2)        even a:  (1-th) th z^2 / (1 - th^2 z^2)
applied to kappa_{k-1}^ (kappa_{k-1} = law of log_4(1+3Y) mod 3^k on Z/3^{k-1}).  The map (sign, j) -> log_4(1+3(+-4^j))
mod 3^{k+1} is a fixed injection (independent of g): it builds kappa_k.  Q_k = 3^k sum nu_k^2.
lambda_k = sum_{u, 3∤u} W(e(u l/3^k)) |kappa_k^(u)|^2 / sum_{3∤u} |kappa_k^(u)|^2,  W = A2 (1-r^2)/|1-r z|^2, r = th^2,
l = log_4(g^2) = 2m mod 3^k  (as in e263/e266).  Mbar_k = mp(k) of e263.
Cost ~ 3^{2K} K instead of 3^{3K}: base g runs over g mod 3^K; the 3 lifts mod 3^{K+1} only enter lambda_K.

Check mode (K <= 6): compares Q_k and lambda_k for every g against the independent brute force
(e260.level_laws + e266 lam_k), and a WRONG variant (multiplier with conj z) that must fail.
Usage:  python e267_le_gpu.py theta K [--check] [--cpu] [--out file.npz]   (--out also stores F1, F2 = Phi_1, Phi_2 per base g, for e305)
"""
import sys, time, numpy as np

args = [a for a in sys.argv[1:] if not a.startswith('--')]
flags = [a for a in sys.argv[1:] if a.startswith('--')]
th, K = float(args[0]), int(args[1])
CHECK, USE_CPU = '--check' in flags, '--cpu' in flags
OUT = None
for i, a in enumerate(sys.argv):
    if a == '--out': OUT = sys.argv[i+1]
if USE_CPU:
    xp = np
else:
    try:
        import cupy as xp
    except ImportError:
        xp = np
A2 = 3*(1-th)/(1+th); r = th*th
WS = (1, 2, 3, 4, 5, 6, 7, 8)   # 7, 8 added for orders 28 T-vs-w
ma = lambda k: A2*(1+r**(3**k))/(1-r**(3**k))
mp = lambda k: ma(0) if k == 0 else (3*ma(k)-ma(k-1))/2

def v3(x):
    v = 0
    while x % 3 == 0: x //= 3; v += 1
    return v

# ---- g-independent tables -------------------------------------------------------------------------------------
MT = 3**(K+1)
t0 = time.time()
dl_top = np.full(MT, -1, dtype=np.int64)
# 4^j mod 3^{K+1}, j < 3^K, vectorized by doubling
pw = np.array([1], dtype=np.int64); step = 4
while len(pw) < 3**K:
    pw = np.concatenate([pw, (pw*step) % MT]); step = (step*step) % MT
pw = pw[:3**K]
dl_top[pw] = np.arange(3**K)
assert (dl_top[1::3] >= 0).all()
tabs = {}
for k in range(1, K+1):
    N = 3**(k-1); Mk = 3**k
    p4 = pw[:N] % Mk                                  # 4^j mod 3^k
    xs = np.stack([p4, (Mk - p4) % Mk])               # sign +, sign -
    idx = dl_top[1 + 3*xs] % Mk                       # log_4(1+3x) mod 3^{k+1}  in Z/3^k
    assert len(np.unique(idx)) == 2*N
    u = np.arange(Mk); prim = (u % 3 != 0)
    tabs[k] = (xp.asarray(idx.reshape(-1)), xp.asarray(prim))
print(f"[tables] K={K} {time.time()-t0:.1f}s  backend={'cupy' if xp is not np else 'numpy'}", flush=True)

def run_batch(gs, wrong=False):
    """gs: int64 array of g mod 3^K (g = 2 mod 3). Returns Q[B,K+1], lam[B,K] (lam[:,K-1] for lift t=0),
    lamK[B,3] (lifts g + t 3^K)."""
    B = len(gs)
    lifts = np.stack([gs + t*3**K for t in range(3)], 1)            # mod 3^{K+1}
    mL = dl_top[(-lifts) % MT]                                        # m mod 3^K per lift
    m = xp.asarray(mL[:, 0])
    Q = np.zeros((B, K+1)); Q[:, 0] = 1.0
    lam = np.zeros((B, K)); lamK = np.zeros((B, 3)); PI = np.zeros((B, K+1)); F1 = np.zeros((B, K+1)); F2 = np.zeros((B, K+1))
    VF = {w: np.zeros((B, K+1)) for w in WS}
    Khat = xp.ones((B, 1), dtype=complex)                            # FFT of kappa_0 (Z/1)
    for k in range(1, K+1):
        N = 3**(k-1); Mk = 3**k
        xi = xp.arange(N)
        z = xp.exp(2j*np.pi*((m[:, None] % N)*xi[None, :] % N)/N)
        if wrong: z = xp.conj(z)
        den = 1 - th*th*z*z
        nu_p = xp.fft.ifft(Khat*((1-th)*th*z*z/den), axis=1).real    # even a: sign +
        nu_m = xp.fft.ifft(Khat*((1-th)*z/den), axis=1).real          # odd a: sign -
        Q[:, k] = xp.asnumpy(Mk*((nu_p**2).sum(1) + (nu_m**2).sum(1))) if xp is not np else Mk*((nu_p**2).sum(1)+(nu_m**2).sum(1))
        idx, prim = tabs[k]
        kap = xp.zeros((B, Mk))
        kap[:, idx] = xp.concatenate([nu_p, nu_m], axis=1)
        del nu_p, nu_m, z, den
        Khat = xp.fft.fft(kap, axis=1); del kap
        S = (xp.abs(Khat)**2)[:, prim]
        uu = xp.arange(Mk)[prim]
        Ssum = S.sum(1)
        pik = (S**2).sum(1)/Ssum**2          # layer participation pi_k = sum p_u^2 (normalized layer 4-energy)
        PI[:, k] = xp.asnumpy(pik) if xp is not np else pik
        def lam_for(mm):
            ell = (2*mm) % Mk
            zz = xp.exp(2j*np.pi*((ell[:, None]*uu[None, :]) % Mk)/Mk)
            Wv = A2*(1-r*r)/xp.abs(1-r*zz)**2
            out = (Wv*S).sum(1)/Ssum
            return xp.asnumpy(out) if xp is not np else out
        if k < K:
            lam[:, k] = lam_for(m)        # m mod 3^K suffices (k+1 <= K)
            ell1 = (2*m) % Mk
            cplx = xp.exp(2j*np.pi*((ell1[:, None]*uu[None, :]) % Mk)/Mk)*S/Ssum[:, None]
            for w in WS:
                if w > k: continue
                key = (2*uu) % 3**w
                order = xp.argsort(key); ks = key[order]
                cs = xp.cumsum(cplx[:, order], axis=1)
                bnd = xp.nonzero(xp.diff(ks))[0]
                ends = xp.concatenate([bnd, xp.asarray([len(ks)-1])])
                G = cs[:, ends]
                G = xp.concatenate([G[:, :1], G[:, 1:] - G[:, :-1]], axis=1)
                val = (xp.abs(G)**2).sum(1)
                VF[w][:, k] = xp.asnumpy(val) if xp is not np else val
            del cplx
            for c, Fc in ((1, F1), (2, F2)):   # Phi_c = sum_u p_u e(u c l / 3^k)  (lag-c phase sums, mean 0 for k >= 2)
                ell = (2*c*m) % Mk
                ph = xp.cos(2*np.pi*((ell[:, None]*uu[None, :]) % Mk)/Mk)
                v = (ph*S).sum(1)/Ssum
                Fc[:, k] = xp.asnumpy(v) if xp is not np else v
        else:
            for t in range(3):
                lamK[:, t] = lam_for(xp.asarray(mL[:, t]))   # lambda_K lives in lamK
        del S
    return Q, lam, lamK, PI, F1, F2, VF

base = np.array([g for g in range(3**K) if g % 3 == 2], dtype=np.int64)

if CHECK:
    from importlib.machinery import SourceFileLoader
    e260 = SourceFileLoader('e260', 'e260_poisson_identity.py').load_module()
    def lam_bf(law_k, g, k):
        Mk, Nk = 3**(k+1), 3**k
        dl = np.empty(Mk, dtype=np.int64); p = 1
        for j in range(Nk): dl[p] = j; p = (p*4) % Mk
        u = np.array([x for x in range(Nk) if x % 3])
        kap = np.zeros(Nk); np.add.at(kap, dl[(1+3*np.arange(Nk)) % Mk], law_k)
        s = (np.abs(np.fft.fft(kap))**2)[u]
        z = np.exp(2j*np.pi*u*dl[(g*g) % Mk]/Nk)
        return ((A2*(1-r*r)/np.abs(1-r*z)**2)*s).sum()/s.sum()
    for wrong in (False, True):
        Q, lam, lamK, *_ = run_batch(base, wrong=wrong)
        eQ = eL = 0.0
        for i, g in enumerate(base):
            for t in range(3):
                G = int(g + t*3**K)
                laws = e260.level_laws(G, th, K)
                for k in range(1, K+1):
                    eQ = max(eQ, abs(Q[i, k] - 3**k*np.sum(laws[k]**2)))
                    lv = lam[i, k] if k < K else lamK[i, t]
                    eL = max(eL, abs(lv - lam_bf(laws[k], G, k)))
        print(f"[check{' WRONG variant' if wrong else ''}] K={K} theta={th} #g={3*len(base)}  max|dQ|={eQ:.2e}  max|dlambda|={eL:.2e}")
    sys.exit(0)

# ---- production run ---------------------------------------------------------------------------------------------
Bsz = max(1, min(len(base), int(4e7 // 3**K)))
Qs, Ls, LKs, PIs, F1s, F2s = [], [], [], [], [], []
VFs = {w: [] for w in WS}
t0 = time.time()
for b0 in range(0, len(base), Bsz):
    Q, lam, lamK, PI, F1, F2, VFb = run_batch(base[b0:b0+Bsz])
    [VFs[w].append(VFb[w]) for w in WS]
    Qs.append(Q); Ls.append(lam); LKs.append(lamK); PIs.append(PI); F1s.append(F1); F2s.append(F2)
    if (b0 // Bsz) % 20 == 0:
        print(f"  batch {b0//Bsz+1}/{-(-len(base)//Bsz)}  {time.time()-t0:.0f}s", flush=True)
Q = np.concatenate(Qs); lam = np.concatenate(Ls); lamK = np.concatenate(LKs); PI = np.concatenate(PIs); F1 = np.concatenate(F1s); F2 = np.concatenate(F2s)
VFa = {f'VF{w}': np.concatenate(VFs[w]) for w in WS}
print(f"theta={th} K={K} #g={3*len(base)} (mod 3^{K+1})  A2={A2:.6f}  wall={time.time()-t0:.0f}s")
print(" k   Mbar_k    E[lam_k]   E|lam-Mbar|  ratio   sd        min lam  max lam   E Q_k")
prev = None
for k in range(1, K+1):
    vals = lam[:, k] if k < K else lamK.reshape(-1)
    d = np.abs(vals - mp(k)).mean()
    rat = f"{d/prev:.3f}" if prev else "  -  "
    EQ = Q[:, k].mean()
    print(f"{k:2d}  {mp(k):.6f}  {vals.mean():.6f}  {d:.3e}   {rat}  {vals.std():.3e}  {vals.min():.4f}   {vals.max():.4f}   {EQ:.5f}")
    prev = d
# exceptional branch statistics: S_j = sum_{k=2}^{j} log lambda_k, over branches g mod 3^{j+1}
full = np.concatenate([np.repeat(lam[:, :K][:, None, :], 3, 1), lamK[:, :, None]], 2).reshape(-1, K+1)  # cols 0..K
S = np.cumsum(np.log(full[:, 2:]), 1)     # S[:, j-2] = sum_{k=2}^{j}
print(" j   frac(S_j>=0)  ratio   max S_j    (branches g mod 3^{j+1})")
pf = None
for j in range(2, K+1):
    f = (S[:, j-2] >= 0).mean()
    print(f"{j:2d}  {f:.5f}      {f/pf if pf else 0:.3f}   {S[:, j-2].max():+.4f}")
    pf = f
print(" k   E sqrt(pi_k)   E|lam-Mbar|/E sqrt(pi_k)   E pi_k * |P_k|    (L4 / participation test; |P_k| = 2*3^(k-1))")
gauss = lambda k: np.sqrt(2/np.pi)*A2*np.sqrt(2*r*r/(1-r*r))   # Gaussian-spectrum prediction of the ratio
print(f"     Gaussian-spectrum prediction of the ratio: {gauss(0):.4f};  Gaussian 4th moment gives E pi_k |P_k| -> 2")
for k in range(1, K+1):
    vals = lam[:, k] if k < K else lamK.reshape(-1)
    pk = PI[:, k] if k < K else np.repeat(PI[:, k], 3)
    sp = np.sqrt(pk).mean(); d = np.abs(vals-mp(k)).mean()
    print(f"{k:2d}  {sp:.4e}     {d/sp:.4f}                    {pk.mean()*2*3**(k-1):.4f}")
sh1 = (base % 9 != 8)          # shell 1: v3(g+1) = 1 (no folding of the phases)
print(" shell 1 only:  k   E Phi1^2/E pi   E Phi2^2/E pi   corr   E|lam-Mbar|/E sqrt(pi)   kurtosis(Phi1)")
for k in range(2, K):
    Ep = PI[sh1, k].mean(); f1 = F1[sh1, k]; f2 = F2[sh1, k]
    rat = np.abs(lam[sh1, k]-mp(k)).mean()/np.sqrt(PI[sh1, k]).mean()
    print(f"              {k:2d}  {(f1**2).mean()/Ep:.4f}          {(f2**2).mean()/Ep:.4f}       {np.corrcoef(f1, f2)[0, 1]:+.3f}   {rat:.4f}                   {(f1**4).mean()/(f1**2).mean()**2:.2f}")
print(" k   E Phi1^2/E pi   E Phi2^2/E pi   corr(Phi1,Phi2)   E Phi1   (independent-phase model: 1, 1, 0, 0)")
for k in range(2, K):
    Ep = PI[:, k].mean()
    print(f"{k:2d}  {(F1[:, k]**2).mean()/Ep:.4f}          {(F2[:, k]**2).mean()/Ep:.4f}          {np.corrcoef(F1[:, k], F2[:, k])[0, 1]:+.4f}           {F1[:, k].mean():+.2e}")
if OUT:
    np.savez_compressed(OUT, theta=th, K=K, base=base, Q=Q, lam=lam, lamK=lamK, PI=PI, F1=F1, F2=F2, **VFa)   # F1/F2 (Phi_1, Phi_2) added 2026-12-21 for e305
    print("saved", OUT)
