"""e307: adelic form of the 3-adic Fourier coefficients of the Syracuse variable (PROVED identity, exact check).

Claim: for the partial sum Y_n = sum_{i<n} 3^i 2^{-A_{i+1}} (a rational in Z[1/2], and Y = Y_n mod 3^n in Z_3) and a
frequency x/3^n, the 3-adic character equals a REAL character times a conjugate 2-adic character:
    e_3(x Y / 3^n) = exp(2 pi i r) * exp(-2 pi i {r}_2),     r = x Y_n / 3^n  (product formula; only p = 2, 3 divide
the denominator 2^{A_n} 3^n).  Hence  fhat_n(x) = E[ e_inf(r) * conj e_2(r) ],  i.e. Tao's 3-adic Fourier transform is
an archimedean oscillatory sum twisted by a 2-adic phase that depends only on the low bits (letters).
Check: theta = 1/2, letters truncated at Lmax (exact Fractions, weights renormalized), n <= 4, every x mod 3^n: direct
law of Y mod 3^n vs the adelic formula.  Wrong variant (must fail): drop the 2-adic twist.
Usage: python e307_adelic_fourier.py [Lmax]
"""
import sys, itertools, cmath
from fractions import Fraction as F
Lmax = int(sys.argv[1]) if len(sys.argv) > 1 else 7
th = F(1, 2)
w = [(1-th)*th**(a-1) for a in range(1, Lmax+1)]; Z = sum(w); w = [x/Z for x in w]
for n in range(1, 5):
    M = 3**n
    law = {}; words = []
    for word in itertools.product(range(1, Lmax+1), repeat=n):
        p = F(1); A = 0; Yn = F(0)
        for i, a in enumerate(word):
            p *= w[a-1]; A += a; Yn += F(3**i, 2**A)
        res = (Yn.numerator * pow(Yn.denominator, -1, M)) % M      # Y mod 3^n
        law[res] = law.get(res, 0) + p; words.append((p, Yn))
    err = errw = 0.0
    for x in range(M):
        direct = sum(float(q)*cmath.exp(2j*cmath.pi*res*x/M) for res, q in law.items())
        ad = adw = 0
        for p, Yn in words:
            r = Yn * F(x, M)
            a2 = r.denominator.bit_length()                        # r = N / (2^b 3^c)
            b = 0; d = r.denominator
            while d % 2 == 0: d //= 2; b += 1
            # {r}_2 = (N * (den/2^b)^{-1} mod 2^b) / 2^b
            frac2 = F((r.numerator * pow(d, -1, 2**b)) % 2**b, 2**b) if b else F(0)
            ad += float(p)*cmath.exp(2j*cmath.pi*float(r % 1))*cmath.exp(-2j*cmath.pi*float(frac2))
            adw += float(p)*cmath.exp(2j*cmath.pi*float(r % 1))
        err = max(err, abs(direct-ad)); errw = max(errw, abs(direct-adw))
    print(f"n={n} #words={len(words)}  max|direct - adelic| = {err:.2e}   WRONG (no 2-adic twist) = {errw:.2e}")
