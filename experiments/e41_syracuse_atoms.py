"""Exp 41: exact atoms of Tao's Syracuse law mod 3^n.

Syrac_n = sum_{j=1}^n 3^{j-1} 2^{-(a_1+..+a_j)} mod 3^n,  a_i iid Geom(1/2) on {1,2,..}.
Recursion: Syrac_n = 2^{-a} (1 + 3 Syrac_{n-1}).
In discrete-log coordinates (2 is a primitive root mod 3^n, order P = 2*3^(n-1)),
multiplication by 2^{-a} is a shift, so mu_n = nu * w (cyclic convolution) with
w[-a mod P] = 2^{-a}/(1-2^{-P}).

Tests the claim (El Jaouhari, Zenodo 23377671, unrefereed) that 3^n min_r mu_n(r)
decreases to a limit l > 0.  Cost: O(3^n log) per level; n<=13 by default.
Validated against brute-force enumeration for n<=4.
"""
import sys
import numpy as np
from itertools import product
from fractions import Fraction


def pow_table(M, P):
    """pw[j] = 2^j mod M for j < P (vectorized in blocks)."""
    B = 1 << 12
    head = np.empty(min(B, P), dtype=np.int64)
    x = 1
    for j in range(len(head)):
        head[j] = x
        x = (2 * x) % M
    out = np.empty(P, dtype=np.int64)
    step = pow(2, len(head), M)
    mult = 1
    for s in range(0, P, len(head)):
        e = min(P, s + len(head))
        out[s:e] = (head[: e - s] * mult) % M
        mult = (mult * step) % M
    return out


def atoms(nmax, q=0.5):
    res = []
    mu = None  # mu indexed by dlog mod 3^{n-1}
    pw_prev = None
    for n in range(1, nmax + 1):
        M = 3 ** n
        P = 2 * 3 ** (n - 1)
        pw = pow_table(M, P)
        dlog = np.full(M, -1, dtype=np.int64)
        dlog[pw] = np.arange(P)
        nu = np.zeros(P)
        if n == 1:
            nu[dlog[1]] = 1.0
        else:
            X = (1 + 3 * pw_prev) % M
            np.add.at(nu, dlog[X], mu)
        # letter law P(a) = (1-q) q^(a-1), a >= 1, folded mod P (q = 1/2: Tao's Geom(1/2))
        a = np.arange(1, P + 1, dtype=np.float64)
        w = np.zeros(P)
        w[(-np.arange(1, P + 1)) % P] = (1 - q) * np.power(q, a - 1) / (1 - q ** P)
        mu = np.fft.irfft(np.fft.rfft(nu) * np.fft.rfft(w), n=P)
        pw_prev = pw
        s = 3 ** n
        i = int(np.argmin(mu))
        res.append((n, mu.sum(), s * mu.min(), int(pw[i]), s * mu.max(), mu.min() / (mu.mean())))
        yield n, mu, pw


def brute(n, amax=40):
    M = 3 ** n
    inv2 = pow(2, -1, M)
    d = {}
    # exact up to truncation 2^-amax per coordinate (negligible)
    for a in product(range(1, amax + 1), repeat=n):
        wgt = 2.0 ** (-sum(a))
        if wgt < 1e-14:
            continue
        s, e = 0, 0
        for j, aj in enumerate(a):
            e += aj
            s += pow(3, j) * pow(inv2, e, M)
        d[s % M] = d.get(s % M, 0.0) + wgt
    return d


if __name__ == "__main__":
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 13
    # validation
    for n, mu, pw in atoms(4):
        b = brute(n, amax=48 if n <= 2 else 30)
        err = max(abs(b.get(int(r), 0.0) - m) for r, m in zip(pw, mu))
        print(f"validate n={n}: max|fft-brute| = {err:.2e}")
    print(" n   3^n*min     argmin r   3^n*max   ratio_prev")
    prev = None
    for n, mu, pw in atoms(nmax):
        s = 3 ** n
        mn = s * mu.min()
        r = int(pw[int(np.argmin(mu))])
        rr = "" if prev is None else f"{mn / prev:.5f}"
        print(f"{n:2d}  {mn:.6f}  {r:10d}  {s * mu.max():9.3f}  {rr}")
        prev = mn
