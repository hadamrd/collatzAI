"""e204 (GC attack B): finest-scale Fourier decay of the Syracuse law mu_theta mod 3^j.

delta_j := max over primitive xi mod 3^j of |chi_j(xi)|, chi_j(xi) = E e(xi Y / 3^j), letters Geom(theta).
Exact Fourier recursion (no law, no FFT):
    chi_j(xi) = sum_a p_a e(eta_a / 3^j) chi_{j-1}(eta_a mod 3^{j-1}),  eta_a = xi 2^{-a} mod 3^j,  chi_0 = 1.
Letters truncated at amax with theta^amax < 1e-11 (error <= j*1e-11, far below every delta reported).
Since 2 is a primitive root mod 3^j, every primitive xi is 2^r (r mod 2*3^(j-1)); we report the argmax r and
the 'archimedean defect' r - j*log2(3) (xi = 2^r with 2^r ~ 3^j is the 'giant triangle' family).
usage: python e204_gcB_fourier.py JMAX theta [theta ...]   |   python e204_gcB_fourier.py --validate
"""
import sys, math
import numpy as np

LOG23 = math.log2(3)


def amax_for(theta):
    return int(math.ceil(11 * math.log(10) / -math.log(theta))) + 1


def chi_all(theta, J, keep=False):
    """yield (j, chi_j as complex64 array over xi mod 3^j)."""
    A = amax_for(theta)
    p = [(1 - theta) * theta ** (a - 1) for a in range(1, A + 1)]
    prev = np.ones(1, dtype=np.complex64)
    for j in range(1, J + 1):
        M = 3 ** j; Mm = M // 3
        inv2 = pow(2, -1, M)
        tab = np.exp(2j * np.pi * np.arange(M, dtype=np.float64) / M).astype(np.complex64)
        eta = np.arange(M, dtype=np.int64)
        acc = np.zeros(M, dtype=np.complex64)
        for a in range(A):
            eta = (eta * inv2) % M
            acc += np.complex64(p[a]) * tab[eta] * prev[eta % Mm]
        del tab, eta
        prev = acc
        yield j, acc


def dlog2_table(j):
    """r -> 2^r mod 3^j for r < 2*3^(j-1); returns inverse map as array idx[xi] = r (or -1)."""
    M = 3 ** j; L = 2 * 3 ** (j - 1)
    idx = -np.ones(M, dtype=np.int64)
    x = 1
    for r in range(L):
        idx[x] = r; x = (2 * x) % M
    return idx


def validate():
    for theta in (0.5, 0.6):
        A = amax_for(theta)
        p = [(1 - theta) * theta ** (a - 1) for a in range(1, A + 1)]
        for j, ch in chi_all(theta, 6):
            M = 3 ** j
            # law by the stationarity recursion mod 3^j, then FFT
            law = np.zeros(M)
            if j == 1:
                prevlaw = np.ones(1)
            for a in range(1, A + 1):
                y = np.arange(M, dtype=np.int64)
                t = (pow(2, a, 3 * M) * y - 1) % (3 * M); ok = t % 3 == 0
                law[ok] += p[a - 1] * prevlaw[(t[ok] // 3) % (M // 3)]
            prevlaw = law
            F = np.fft.ifft(law) * M     # sum_x law(x) e(+xi x/M)
            err = float(np.max(np.abs(F - ch)))
            print(f"validate theta={theta} j={j}: max|chi_rec - chi_fft| = {err:.2e}")


if __name__ == "__main__":
    if sys.argv[1] == "--validate":
        validate(); sys.exit()
    J = int(sys.argv[1])
    for theta in map(float, sys.argv[2:]):
        print(f"theta={theta}  (rho = E a = {1/(1-theta):.4f}; log2 3 / rho = {LOG23*(1-theta):.4f})", flush=True)
        print(" j   delta_j      c_j=-log(d_j/d_{j-1})  -log d_j/log j   argmax r   r - j log2 3   top-5 |chi|")
        prevd = None
        for j, ch in chi_all(theta, J):
            M = 3 ** j
            xi = np.arange(M)
            mag = np.abs(ch).astype(np.float64)
            mag[xi % 3 == 0] = -1
            order = np.argsort(-mag)[:5]
            d = float(mag[order[0]])
            if j <= 13:
                idx = dlog2_table(j); r = int(idx[order[0]]); L = 2 * 3 ** (j - 1)
                # representative of r closest to j log2 3 modulo the order (also allow -xi: r + L/2)
                cands = [r + t * L // 2 for t in range(-4, 5)]
                rr = min(cands, key=lambda c: abs(c - j * LOG23))
                rs = f"{r:9d}  {rr - j*LOG23:+9.2f}"
            else:
                rs = f"{'-':>9s}  {'-':>9s}"
            c = "" if prevd is None else f"{-math.log(d/prevd):.3f}"
            ll = f"{-math.log(d)/math.log(j):.3f}" if j > 1 else ""
            print(f"{j:2d}  {d:.4e}   {c:>8s}              {ll:>7s}     {rs}   " +
                  " ".join(f"{mag[o]:.3e}" for o in order), flush=True)
            prevd = d
