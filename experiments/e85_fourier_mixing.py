"""Exp 85: does Tao-style fine-scale mixing depend on the entropy phase?  (Reviewer question (f).)
For the theta-law Syrac_theta(Z/3^n) (letters P(a) = (1-theta) theta^(a-1)) compute the finest-scale
characteristic function  M_n = max_{xi : 3 does not divide xi} |E e(xi * X / 3^n)|  via FFT of the law mod 3^n,
plus the 'all-scale' max over xi != 0.  Tao (theta = 1/2, Prop 1.17): M_n = O_A(n^-A).
Compare thin (theta < 0.3909), critical-ish and thick theta.  If thin theta also mixes, fine-scale mixing alone
cannot be what yields El Jaouhari's cylinder floor; entropy must enter through the transport step.
Usage: python e85_fourier_mixing.py NMAX theta1 [theta2 ...]"""
import sys
import math
import numpy as np

NMAX = int(sys.argv[1]); thetas = [float(t) for t in sys.argv[2:]]
for th in thetas:
    A = int(math.ceil(14 / -math.log10(th)))
    P = [(1 - th) * th ** (a - 1) for a in range(1, A + 1)]
    d = None; row = []
    for n in range(1, NMAX + 1):
        M = 3 ** n; new = np.zeros(M); y = np.arange(M, dtype=np.int64)
        for a in range(1, A + 1):
            t = (pow(2, a, 3 * M) * y - 1) % (3 * M); ok = t % 3 == 0
            new[ok] += P[a - 1] * (d[(t[ok] // 3) % (M // 3)] if n > 1 else 1.0)
        d = new
        F = np.abs(np.fft.fft(d / d.sum()))
        xi = np.arange(M)
        fine = float(F[xi % 3 != 0].max()) if n >= 1 else 0.0
        allnz = float(F[1:].max())
        row.append((n, fine, allnz))
    H = -sum(q * math.log(q) for q in P if q > 0)
    phase = "THIN" if H < math.log(3) else "THICK"
    print(f"theta={th:.3f} ({phase}, H={H:.3f}):", "  ".join(f"n={n}:{f:.2e}" for n, f, _ in row), flush=True)
    print(f"      max over all xi!=0:", "  ".join(f"{g:.2e}" for _, _, g in row), flush=True)
