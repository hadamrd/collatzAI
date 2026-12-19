"""e206 (attack D): complex-weighted head laws for the contour route.

nu_z(x) = sum_{w in Z_{>=1}^k, O_k(w) = x mod 3^n} z^{|w|} / (r/(1-r))^k,   z = r e^{it}   (at t = 0: the Geom(r) law).
Recursion O_j = phi_a(O_{j-1}) at modulus 3^{n-k+j}, computed exactly in discrete-log coordinates:
units mod 3^m = <2>, u = 3y+1, x = 2^{-a} u  =>  e_x = e_u - a (mod T = 2*3^{m-1}): a circular correlation (FFT).
Letters are summed exactly over residues a mod T (geometric series z^d/(1-z^T)).

Modes:
  validate                       compare with brute force (small n)
  char r n k t1 t2 ...           |nuhat(0)| = D(t)^k, max_{xi!=0}|nuhat|/|nuhat(0)|, max_{xi!=0}|nuhat|, Q(t)/Q(0)
  compare n k l [ngrid]          exact F(n,k,l) vs  Q(r)/P_r(A=l)^2  vs  contour (1/2pi)int Q(t)dt / P^2  vs diag barrier
  qhead theta n                  Q_{k,n}(theta) for k = 1..n, with the diagonal floor 3^n ((1-theta)/(1+theta))^k
  irr theta d K                  along the diagonal n = k + d: Q_{k,n}(theta) and IrrQ_{k,n} = Q_{k,n} - A2 Q_{k-1,n-1}
  renewal n k l                  exact F vs the renewal bound 3^n/N + P_r(A_k=l)^-2 sum_j A2^j IrrQ_{k-j,n-j}(r), r = r0 and 1/2
"""
import sys, math, cmath
import numpy as np

_cache = {}


def dlog_tables(m):
    if m in _cache:
        return _cache[m]
    M = 3 ** m
    T = 2 * 3 ** (m - 1)
    pow2 = np.empty(T, dtype=np.int64)
    x = 1
    for e in range(T):
        pow2[e] = x
        x = (x * 2) % M
    dlog = -np.ones(M, dtype=np.int64)
    dlog[pow2] = np.arange(T)
    _cache[m] = (pow2, dlog)
    return pow2, dlog


def head_law(n, k, z, r):
    """complex vector over Z/3^n: sum_{w: O_k(w)=x} z^{|w|} / (r/(1-r))^k."""
    norm = r / (1 - r)
    nu = np.zeros(3 ** (n - k), dtype=complex)
    nu[0] = 1.0
    for j in range(1, k + 1):
        m = n - k + j
        M = 3 ** m
        T = 2 * 3 ** (m - 1)
        pow2, dlog = dlog_tables(m)
        y = np.arange(3 ** (m - 1), dtype=np.int64)
        eu = dlog[(3 * y + 1) % M]
        pi = np.zeros(T, dtype=complex)
        pi[eu] = nu
        d = np.arange(T)
        zT = z ** T
        W = np.where(d == 0, zT, z ** d) / (1 - zT) / norm      # W[d] = sum_{a = d mod T, a>=1} z^a / norm
        # pi_out[e] = sum_d W[d] pi[(e + d) mod T]   (circular correlation)
        pi_out = np.fft.ifft(np.fft.fft(pi) * np.conj(np.fft.fft(np.conj(W))))
        nu = np.zeros(M, dtype=complex)
        nu[pow2] = pi_out
    return nu


def diag_Q(theta, d, K):
    """[Q_{i,i+d}(theta) for i = 0..K] in one pass (the partial head laws are the shorter heads)."""
    norm = theta / (1 - theta)
    nu = np.zeros(3 ** d, dtype=complex); nu[0] = 1.0
    out = [3 ** d * 1.0]
    z = theta
    for j in range(1, K + 1):
        m = d + j; M = 3 ** m; T = 2 * 3 ** (m - 1)
        pow2, dlog = dlog_tables(m)
        y = np.arange(3 ** (m - 1), dtype=np.int64)
        pi = np.zeros(T, dtype=complex); pi[dlog[(3 * y + 1) % M]] = nu
        dd = np.arange(T); zT = z ** T
        W = np.where(dd == 0, zT, z ** dd) / (1 - zT) / norm
        pi_out = np.fft.ifft(np.fft.fft(pi) * np.conj(np.fft.fft(np.conj(W))))
        nu = np.zeros(M, dtype=complex); nu[pow2] = pi_out
        out.append(M * float(np.sum(np.abs(nu) ** 2)))
    return out


def brute(n, k, z, r, amax=40):
    from itertools import product
    M = 3 ** n
    inv2 = pow(2, -1, M)
    nu = np.zeros(M, dtype=complex)
    norm = (r / (1 - r)) ** k
    for w in product(range(1, amax + 1), repeat=k):
        A = 0; x = 0
        for m_, a in enumerate(w):
            A += a
            x = (x + pow(3, m_) * pow(inv2, A, M)) % M
        nu[x] += z ** sum(w)
    return nu / norm


def lnN(k, l):
    return math.lgamma(l) - math.lgamma(k) - math.lgamma(l - k + 1)


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "validate":
        for (n, k, r, t) in [(3, 2, 0.5, 0.0), (3, 3, 0.4, 0.7), (4, 2, 0.6, -1.1), (4, 3, 0.3, 2.0)]:
            z = r * cmath.exp(1j * t)
            a = head_law(n, k, z, r); b = brute(n, k, z, r, amax=60 if k <= 2 else 30)
            print(f"n={n} k={k} r={r} t={t}: max|diff|={np.abs(a - b).max():.2e}  sum={a.sum():.6f}")
    elif mode == "char":
        r = float(sys.argv[2]); n = int(sys.argv[3]); k = int(sys.argv[4])
        Q0 = None
        print(f"r={r} n={n} k={k}")
        print("    t      D(t)^k     max|nuhat(xi)|/|nuhat(0)|   max|nuhat(xi)|   maxprim/|nuhat0|   Q(t)/Q(0)")
        for t in map(float, sys.argv[5:]):
            z = r * cmath.exp(1j * t)
            nu = head_law(n, k, z, r)
            Q = 3 ** n * float(np.sum(np.abs(nu) ** 2))
            if Q0 is None:
                Q0 = Q if t == 0 else 3 ** n * float(np.sum(np.abs(head_law(n, k, r, r)) ** 2))
            fh = np.fft.fft(nu)
            h0 = abs(fh[0])
            rest = np.abs(fh[1:])
            prim = np.abs(fh[np.arange(3 ** n) % 3 != 0])
            print(f"{t:6.3f}  {h0:10.3e}   {rest.max() / h0:12.4e}            {rest.max():10.3e}     {prim.max() / h0:10.3e}     {Q / Q0:8.4f}")
        print(f"Q(0) = Q_(k,n)(r) = {Q0:.5g};  diagonal floor 3^n((1-r)/(1+r))^k = {3 ** n * ((1 - r) / (1 + r)) ** k:.5g}")
    elif mode == "compare":
        sys.path.insert(0, ".")
        from e202_gc_test import class_counts
        n, k, l = map(int, sys.argv[2:5]); ngrid = int(sys.argv[5]) if len(sys.argv) > 5 else 64
        rho = l / k; r = 1 - 1 / rho
        c = class_counts(n, k, l).astype(np.float64)
        N = math.comb(l - 1, k - 1)
        F = 3 ** n * float(np.dot(c, c)) / N ** 2
        lP = lnN(k, l) + k * math.log(1 - r) + (l - k) * math.log(r)       # log P_r(A_k = l)
        Q0 = 3 ** n * float(np.sum(np.abs(head_law(n, k, r, r)) ** 2))
        ts = 2 * math.pi * np.arange(ngrid) / ngrid
        Qt = [3 ** n * float(np.sum(np.abs(head_law(n, k, r * cmath.exp(1j * t), r)) ** 2)) for t in ts]
        Qint = float(np.mean(Qt))
        diag = 3 ** n * ((1 - r) / (1 + r)) ** k
        print(f"n={n} k={k} l={l} rho={rho:.3f} r={r:.4f}  N/3^n={N / 3 ** n:.3g}  1/P(A=l)={math.exp(-lP):.3f}")
        print(f"  F exact                     = {F:.4f}   (3^n/N = {3 ** n / N:.4f})")
        print(f"  Q(r)/P^2   (trivial bound)  = {Q0 * math.exp(-2 * lP):.4f}   Q(r) = {Q0:.4f}")
        print(f"  contour (1/2pi)int Q / P^2  = {Qint * math.exp(-2 * lP):.4f}   (int Q)/Q(0) = {Qint / Q0:.4f}")
        print(f"  diag barrier 3^n sum P(w)^2/P^2 = {diag * math.exp(-2 * lP):.4f}  (floor of both positivity bounds)")
        Mink = float(np.mean(np.sqrt(Qt))) ** 2
        print(f"  Minkowski [(1/2pi)int Q^(1/2)]^2 / P^2 = {Mink * math.exp(-2 * lP):.4f}   Q(pi)/Q(0) = {Qt[ngrid // 2] / Q0:.4f}")
    elif mode == "irr":
        th = float(sys.argv[2]); d = int(sys.argv[3]); K = int(sys.argv[4])
        A2 = 3 * (1 - th) / (1 + th)
        Qs = diag_Q(th, d, K)
        print(f"theta={th} d=n-k={d} A2={A2:.4f}")
        print("  k   n   Q_{k,n}      IrrQ_{k,n}")
        for i in range(1, K + 1):
            print(f"{i:3d} {i + d:3d}  {Qs[i]:10.5f}   {Qs[i] - A2 * Qs[i - 1]:10.5f}", flush=True)
    elif mode == "renewal":
        sys.path.insert(0, ".")
        from e202_gc_test import class_counts
        n, k, l = map(int, sys.argv[2:5])
        c = class_counts(n, k, l).astype(np.float64)
        N = math.comb(l - 1, k - 1)
        F = 3 ** n * float(np.dot(c, c)) / N ** 2
        print(f"n={n} k={k} l={l} rho={l / k:.3f}  F exact = {F:.4f}  3^n/N = {3 ** n / N:.4f}")
        for r in sorted({1 - k / l, 0.5}):
            A2 = 3 * (1 - r) / (1 + r)
            Qs = diag_Q(r, n - k, k)
            irr = [Qs[i] - A2 * Qs[i - 1] for i in range(1, k + 1)]      # irr[i-1] = IrrQ_{i, i+d}
            S = sum(A2 ** j * irr[k - j - 1] for j in range(k))
            lP = lnN(k, l) + k * math.log(1 - r) + (l - k) * math.log(r)
            print(f"  r={r:.4f} A2={A2:.4f}: renewal bound = {3 ** n / N + S * math.exp(-2 * lP):10.4f}   "
                  f"[sum_j A2^j IrrQ = {S:.4f}, 1/P^2 = {math.exp(-2 * lP):.2f}, max IrrQ = {max(irr):.4f}]")
    elif mode == "qhead":
        th = float(sys.argv[2]); n = int(sys.argv[3])
        print(f"theta={th} n={n}  A2={3 * (1 - th) / (1 + th):.4f}  Renyi kappa_2 = {math.log(3) / math.log((1 + th) / (1 - th)) if th > 0.5 else float('inf'):.4f}")
        print("  k   Q_{k,n}     diag floor   Q - floor")
        for k in range(1, n + 1):
            Q = 3 ** n * float(np.sum(np.abs(head_law(n, k, th, th)) ** 2))
            fl = 3 ** n * ((1 - th) / (1 + th)) ** k
            print(f"{k:3d}  {Q:10.4f}   {fl:10.4f}   {Q - fl:9.4f}", flush=True)
