"""e320: exact real characteristic function phi_R at 3^i 2^j and the resonant coefficient mu_hat(r_k, r_k) without MC.

Written by the fresh-agent referee of adelic §12 (2026-12-21), imported verbatim (logic) from the session scratchpad.
phi_R(3^i 2^j) = E exp(-2 pi i 3^i 2^j Y_R) via the exact recursion
  F(i,j) = sum_a p_a exp(-2 pi i {3^i 2^{j-a}}) F(i+1, j-a),  F = 1 when 3^i 2^j < 2^-EPS, F = 0 beyond Imax.
Then mu_hat(2^m/3^k, same) = e316.mu_res(k, m, theta, phi) (exact DP for the 2-adic factor).
Findings it reproduces: C* = sum_{d>=0} phi(2^d) - phi(1/2) = 0 to ~1e-15 at theta = 1/2 (telescoping:
phi(2^d) = E phi(3^{Bin(d,1/2)}), phi(3^s) = phi(3^s/2)/2 - phi(3^{s+1}/2)/2, so C* = -lim phi(3^s/2));
|mu_hat(r_k)| ~ 0.72 k^{-3/2} at theta = 1/2.
Check: phi from this recursion agrees with the e316 MC table to MC error (3 digits).
Usage: python e320_phi_exact.py THETA k1,k2,...
"""
import numpy as np, math, sys
def phi_dyadic(theta, dmax=60, EPS=45, Imax=None, amax=None):
    L3 = math.log2(3)
    drift = L3 - 1/(1-theta)
    if Imax is None: Imax = int((dmax+EPS)/(-drift) * 2.6) + 200
    if amax is None: amax = int(math.log(1e-17)/math.log(theta)) + 2
    jlo = -EPS - int(L3*Imax) - amax - 5
    J = np.arange(jlo, dmax+1)  # j values
    nJ = len(J)
    p = np.array([(1-theta)*theta**(a-1) for a in range(1, amax+1)])
    Fnext = np.zeros(nJ, complex)
    # terminal for row Imax+1
    Fnext[(Imax+1)*L3 + J < -EPS] = 1.0
    Lmax = dmax + 0  # placeholder
    for i in range(Imax, -1, -1):
        X = 3**i
        Fi = np.zeros(nJ, complex)
        small = i*L3 + J < -EPS
        # phase(L) for L = a - j >= 1 ; L up to amax - jlo
        Lm = amax - jlo + 1
        Xm = X % (1 << Lm)
        ph = np.ones(Lm+1, complex)
        for L in range(1, Lm+1):
            v = Xm & ((1 << L) - 1)
            fr = (v >> (L-53)) / 2.0**53 if L > 53 else v / 2.0**L
            ph[L] = complex(math.cos(2*math.pi*fr), -math.sin(2*math.pi*fr))
        for a in range(1, amax+1):
            # Fi[idx] += p_a * phase(a - J) * Fnext[idx - a]
            src = np.arange(nJ) - a
            ok = src >= 0
            Lv = np.clip(a - J, 0, None)
            Fi[ok] += p[a-1] * ph[Lv[ok]] * Fnext[src[ok]]
        Fi[small] = 1.0
        Fnext = Fi
    return {int(j): Fnext[idx] for idx, j in enumerate(J) if j >= -40}, Imax

if __name__ == "__main__":
    import time
    import e316_resonant_exact as E
    th=float(sys.argv[1]); ks=[int(x) for x in sys.argv[2].split(',')]
    phi,_=phi_dyadic(th, dmax=80)
    C = sum(phi[d] for d in range(0,81)) - phi[-1]
    print(f"theta={th}  'C*' formula value = {C:.3e} (|.|={abs(C):.2e})", flush=True)
    Ea=1/(1-th); prev=None
    for k in ks:
        for dm in (0,4):
            m=int(round(k*Ea))+dm; t0=time.time()
            v=E.mu_res(k,m,th,phi)
            s=f"{k:4d} {m:5d} |mu|={abs(v):.4e} sqrt(k)|mu|={math.sqrt(k)*abs(v):.5f} k^1.5|mu|={k**1.5*abs(v):.4f} arg/pi={np.angle(v)/np.pi:+.3f}"
            if dm==0 and prev: s+=f"  local exponent {math.log(prev[1]/abs(v))/math.log(k/prev[0]):.3f}"
            if dm==0: prev=(k,abs(v))
            print(s, f"({time.time()-t0:.0f}s)", flush=True)
