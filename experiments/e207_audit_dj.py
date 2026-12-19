"""e207 audit (B1/C6): exact law of Y mod 3^n from mu = sum_a p_a (phi_a)_* mu, phi_a(y) = 2^{-a}(3y+1).
Independent code (does not reuse e204/e205).  Checks:
  C7: d_j = log3 - H(digit j | Y mod 3^j) non-increasing;  KL_n = sum_{j<n} d_j.
  L^p necessary condition: ||f_n||_p^p >= A_p^n  (so f in L^p forces A_p <= 1, i.e. p <= q*).
  delta_j (max primitive Fourier coefficient) for j <= N, for use in e207_audit_B1.
Letters truncated at a <= AMAX and renormalised: the result is the EXACT law of the truncated IFS (same form), so C7
must hold exactly for it as well.  Truncated mass theta^AMAX is printed.
usage: python e207_audit_dj.py N theta [theta ...]
"""
import sys
import numpy as np

AMAX = 80


def laws(theta, N):
    p = np.array([(1 - theta) * theta ** (a - 1) for a in range(1, AMAX + 1)])
    tail = theta ** AMAX
    p = p / p.sum()
    mus = [np.array([1.0])]
    for n in range(1, N + 1):
        M = 3 ** n
        old = mus[-1]
        z = np.arange(3 ** (n - 1), dtype=np.int64)
        base = (3 * z + 1) % M
        inv2 = pow(2, -1, M)
        new = np.zeros(M)
        u = 1
        for a in range(1, AMAX + 1):
            u = (u * inv2) % M
            idx = (base * u) % M  # injective in z for fixed a
            new[idx] += p[a - 1] * old
        mus.append(new)
    return mus, tail


def H(v):
    v = v[v > 0]
    return float(-(v * np.log(v)).sum())


def delta(mu_j, j):
    F = np.fft.fft(mu_j)
    xi = np.arange(3 ** j)
    prim = (xi % 3) != 0
    return float(np.abs(F[prim]).max())


def main():
    N = int(sys.argv[1])
    for th in map(float, sys.argv[2:]):
        mus, tail = laws(th, N)
        Hs = [H(m) for m in mus]
        d = [np.log(3) - (Hs[j + 1] - Hs[j]) for j in range(N)]
        KL = [n * np.log(3) - Hs[n] for n in range(N + 1)]
        # marginal consistency check
        cons = max(float(np.abs(mus[n].reshape(-1, 3 ** (n - 1)).sum(0) - mus[n - 1]).max()) for n in range(1, N + 1))
        mono = all(d[j + 1] <= d[j] + 1e-12 for j in range(N - 1))
        print(f"theta={th} AMAX={AMAX} truncated mass={tail:.2e} marginal-consistency err={cons:.1e}")
        print("  j   d_j          d_j/d_{j-1}   j*d_j     KL_{j+1}")
        for j in range(N):
            r = d[j] / d[j - 1] if j else float('nan')
            print(f"  {j:2d}  {d[j]:.8f}   {r:.4f}       {j*d[j]:.4f}    {KL[j+1]:.6f}")
        print(f"  C7 non-increasing: {mono}")
        # L^p necessary condition
        for pp in (1.2, 1.5, 2.0):
            Ap = 3 ** (pp - 1) * (1 - th) ** pp / (1 - th ** pp)
            nrm = [3 ** (n * (pp - 1)) * float((mus[n] ** pp).sum()) for n in range(N + 1)]
            ok = all(nrm[n] >= Ap ** n * (1 - 1e-9) for n in range(N + 1))
            print(f"  p={pp}: A_p={Ap:.4f}  ||f_N||_p^p={nrm[N]:.4f}  A_p^N={Ap**N:.4f}  lower bound holds: {ok}")
        dl = [delta(mus[j], j) for j in range(1, N + 1)]
        print("  delta_j:", " ".join(f"{x:.3e}" for x in dl))
        sys.stdout.flush()


if __name__ == "__main__":
    main()
