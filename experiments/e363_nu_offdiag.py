"""e363: off-diagonal energy of the blow-up measure nu at -1 (I37/I38), exact (n <= 8) and Monte Carlo (n <= 15).

nu = law(A, B) on Z_3^2, the self-affine measure of the maps  x -> eps_a (3 U_a x + (1, a)),  eps_a = (-1)^a,
U_a = [[1,0],[a,1]] (e355/e357: A = Y_{-1}, B = d/dg Y at -1).  Energy r_n = 3^n sum nu(mod 3^n)^2 (e357).
Exact split: r_n = A2 * r_{n-1} + roff_n, A2 = 3 sum P^2 (same outer letter: the maps are injective mod 3^n),
roff_n = 3^n P((A,B) = (A',B') mod 3^n, a1 != a1').  So the theta = 1/2 threshold of r_n is the diagonal A2;
the new quantity is the off-diagonal rate rho_off = lim roff_{n+1}/roff_n (I38: the shell ratio of the coset
statistic f_{s+j} near -1 tracks it).
Check: exact roff_n (n <= 8, letters <= 40) against MC at n <= 8 (z-scores); then MC to n = NMAX.
Wrong variant (must fail): drop the shear (U_a = identity, B -> eps(1 + 3B)); then roff is not small.
Usage: python e363_nu_offdiag.py THETA NMAX N B
"""
import sys
import numpy as np
import cupy as cp


def exact(th, nmax, L=40):
    pw = np.array([(1 - th) * th ** (a - 1) for a in range(1, L + 1)]); pw /= pw.sum()
    A2 = 3 * (pw ** 2).sum(); lw = np.ones(1); m = 1; rs = []
    for n in range(1, nmax + 1):
        m3 = m * 3; idx = np.arange(m * m); Ap = idx % m; Bp = idx // m; new = np.zeros(m3 * m3)
        for a in range(1, L + 1):
            sg = -1 if a % 2 else 1
            new += np.bincount((sg * (1 + 3 * Ap)) % m3 + m3 * ((sg * (a * (1 + 3 * Ap) + 3 * Bp)) % m3),
                               weights=pw[a - 1] * lw, minlength=m3 * m3)
        lw = new; m = m3; rs.append(3 ** n * (lw ** 2).sum())
    return {n: rs[n - 1] - (A2 * rs[n - 2] if n > 1 else 0) for n in range(1, nmax + 1)}


def mc(th, n, N, shear=True):
    P = 3 ** n; A = cp.zeros(N, dtype=cp.int64); B = cp.zeros(N, dtype=cp.int64)
    for _ in range(n):
        a = cp.minimum(cp.random.geometric(1 - th, size=N), 255).astype(cp.int64); sg = 1 - 2 * (a % 2)
        base = 1 + 3 * A
        B = (sg * ((a if shear else 1) * base + 3 * B)) % P if shear else (sg * (1 + 3 * B)) % P
        A = (sg * base) % P
    k2 = cp.sort((A + P * B) * 256 + a); key = k2 // 256; del A, B

    def pairs(v):
        b = cp.concatenate([cp.zeros(1, dtype=cp.int64), cp.flatnonzero(v[1:] != v[:-1]) + 1,
                            cp.asarray([v.size], dtype=cp.int64)])
        c = cp.diff(b).astype(cp.float64); return float((c * (c - 1) / 2).sum())
    return P * (pairs(key) - pairs(k2)) / (N * (N - 1) / 2)


def mcB(th, n, N, B, shear=True):
    v = np.array([mc(th, n, N, shear) for _ in range(B)]); return v.mean(), v.std(ddof=1) / np.sqrt(B)


def main():
    th = float(sys.argv[1]); NMAX = int(sys.argv[2]); N = int(float(sys.argv[3])); B = int(sys.argv[4])
    A2 = 3 * (1 - th) / (1 + th)
    print(f"theta={th} A2={A2:.6f}", flush=True)
    ex = exact(th, 7)
    zmax = 0.0
    for n in range(3, 8):
        m, se = mcB(th, n, N // 4, B); z = (m - ex[n]) / se; zmax = max(zmax, abs(z))
        print(f"CHECK n={n}: exact roff {ex[n]:.6e}  MC {m:.6e} +- {se:.1e}  z={z:+.2f}", flush=True)
    mw, _ = mcB(th, 7, N // 4, 2, shear=False)
    print(f"CONTROL: max|z| = {zmax:.2f} ({'OK' if zmax < 4 else 'FAIL'}); wrong variant (no shear) roff_7 = {mw:.3e} "
          f"vs {ex[7]:.3e} ({'fails as it must' if abs(mw - ex[7]) > 0.5 * ex[7] else 'DOES NOT FAIL'})", flush=True)
    prev = None
    for n in range(3, NMAX + 1):
        m, se = mcB(th, n, N, B)
        print(f"n={n}: roff = {m:.6e} +- {se:.1e}" + (f"   ratio {m / prev:.4f} +- {np.hypot(se / prev, m * pse / prev ** 2):.4f}"
                                                     if prev else ""), flush=True)
        prev, pse = m, se


main()
