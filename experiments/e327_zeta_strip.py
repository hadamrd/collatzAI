"""e327: orders (23) Z2 - strip edge of D(s) = lim_k Z_k(s)/(4/3)^k, Z_k(s) = sum_n T^k(n)^{-s}.

N_k(m) = #T^{-k}(m) satisfies N_k(m) = N_{k-1}(2m) + [m = 2 (3)] N_{k-1}((2m-1)/3), N_0 = 1, so N_k is periodic mod 3^k.
nu_k = N_k/(4/3)^k (mean 1).  D_k(s) = 3^{-ks} sum_{r=1}^{3^k} nu_k(r) zeta(s, r/3^k) (Hurwitz), and the increments
  Delta_k(s) = D_k(s) - D_{k-1}(s) = 3^{-ks} sum_r [nu_k(r) - nu_{k-1}(r mod 3^{k-1})] zeta(s, r/3^k).
Strip edge sigma_0: where the decay rate c(s) = -d log|Delta_k(s)|/dk crosses 0.
Director's prediction: sigma_0 = -delta/log 3, delta = decay rate of the 3-adic fluctuations of nu; we report
delta_2 from ||nu_k - nu_{k-1}||_{L2(Z/3^k)} and delta_1 from the L1 norm.
Checks: zeta(s,a) (Euler-Maclaurin) vs mpmath; Z_k(0) = -(1/2)(4/3)^k (e318) from the table.
Usage: python e327_zeta_strip.py [--kmax 16]
"""
import argparse
import math
import numpy as np

B2 = [1 / 6, -1 / 30, 1 / 42, -1 / 30, 5 / 66, -691 / 2730]


def hurwitz(s, a, N=10):
    """zeta(s, a) for real s != 1 and a in (0, 1], vectorized (Euler-Maclaurin)."""
    out = np.zeros_like(a)
    for n in range(N):
        out += (n + a) ** (-s)
    x = N + a
    out += x ** (1 - s) / (s - 1) + 0.5 * x ** (-s)
    poch = s  # s (s+1) ... (s+2j-2)
    for j, b in enumerate(B2, start=1):
        out += b / math.factorial(2 * j) * poch * x ** (-s - 2 * j + 1)
        poch *= (s + 2 * j - 1) * (s + 2 * j)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--kmax", type=int, default=16)
    ap.add_argument("--grid", default="")
    a = ap.parse_args()
    try:
        import mpmath
        for s, x in ((-0.7, 0.013), (0.3, 0.5), (-0.25, 1.0), (0.9, 0.2)):
            e = abs(hurwitz(s, np.array([x]))[0] - float(mpmath.zeta(s, x)))
            print(f"[check] hurwitz({s},{x}) err {e:.1e}")
    except ImportError:
        print("[check] mpmath missing")
    S = [float(x) for x in a.grid.split(",")] if a.grid else [-1.0, -0.75, -0.6, -0.5, -0.4, -0.3, -0.25, -0.2, -0.1, 0.0, 0.2, 0.5]
    nu = np.ones(1)
    hist = {s: [] for s in S}
    print(" k   ||dnu||_2   ||dnu||_1   Z_k(0)/(4/3)^k  " + "  ".join(f"|D(s={s})|" for s in S))
    for k in range(1, a.kmax + 1):
        Mk = 3 ** k; Mp = 3 ** (k - 1)
        m = np.arange(Mk, dtype=np.int64)
        new = nu[(2 * m) % Mp].copy()
        msk = (m % 3 == 2)
        new[msk] += nu[((2 * m[msk] - 1) // 3) % Mp]
        new *= 0.75
        d = new - nu[m % Mp]
        l2 = math.sqrt((d ** 2).mean()); l1 = np.abs(d).mean()
        acc = {s: 0.0 for s in S}; z0 = 0.0
        CH = 1 << 23
        for c0 in range(1, Mk + 1, CH):  # chunked over r to bound memory
            r = np.arange(c0, min(c0 + CH, Mk + 1), dtype=np.int64)
            nr = new[r % Mk]; dr = d[r % Mk]; aa = r / Mk
            z0 += (nr * (0.5 - aa)).sum()
            for s in S:
                acc[s] += (dr * hurwitz(s, aa)).sum()
            del r, nr, dr, aa
        row = []
        for s in S:
            inc = 3.0 ** (-k * s) * acc[s]
            hist[s].append(abs(inc)); row.append(abs(inc))
        print(f"{k:2d}  {l2:.3e}  {l1:.3e}  {z0:+.6f}   " + "  ".join(f"{x:.2e}" for x in row), flush=True)
        nu = new
    print("decay rate c(s) = -slope of log|Delta_k| over the last 6 k (per k); sigma where c crosses 0:")
    ks = np.arange(1, a.kmax + 1)
    for s in S:
        y = np.log(np.array(hist[s]) + 1e-300)
        sl = np.polyfit(ks[-6:], y[-6:], 1)[0]
        rms = [math.sqrt(np.mean(np.array(hist[s][i:i+3])**2)) / (abs(s) if s else 1) for i in range(len(hist[s]) - 2)]
        print(f"   s={s:+.2f}  c(s)={-sl:+.4f}   windowed RMS |Delta|/|s| (k..k+2): " + " ".join(f"{x:.1e}" for x in rms[-8:]))


if __name__ == "__main__":
    main()
