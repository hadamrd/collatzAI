"""e328: Z3 step 1 (orders 23) -- two-variable Collatz series Z_k(s,w) = sum_{n>=1} n^{-w} T^k(n)^{-s},
T(n) = n/2 (n even), (3n+1)/2 (n odd), normalized by b(s)^k, b(s) = (1+3^{-s}) 2^{s-1}.

Exact structure (PROVED, elementary):
  on n = r + 2^k j (1 <= r <= 2^k) the first k parities are those of r, so T^k(n) = t_r + 3^{b_r} j with t_r = T^k(r),
  b_r = #odd steps.  Hence, with z = s + w, alpha = r/2^k, beta = t_r/3^{b_r}  (0 <= beta - alpha < 1/2):
     Z_k(s,w) = sum_r 2^{-kw} 3^{-b_r s} G(alpha, beta),  G = sum_j (j+alpha)^{-w} (j+beta)^{-s}
  and G = sum_{j<J} direct + sum_m binom(-s,m) (beta-alpha)^m zeta_H(z+m, alpha+J)  (|beta-alpha| < alpha+J).
  This continues Z_k meromorphically in z with a single simple pole at z = 1 whose residue is
     sum_r 2^{-kz} 2^{ks} 3^{-b_r s} = b(s)^k   (exactly, on z = 1).
  So R_k(s,z) := Z_k(s, z-s)/b(s)^k - zeta(z) is analytic at z = 1 (finite part on the pole line).
Reported: R_k(s,z) for real z on and off the pole line, s in [-0.5, 1], k <= KMAX, and its increments.
Control: s = 0 gives R_k = 0 exactly (T^k(n)^0 = 1, b(0) = 1).  Independent check: brute-force partial sums
  at z = 3 (k = 3, 5) against the Hurwitz evaluation.  Wrong variant: dropping the m >= 1 correction terms must fail.
Usage: python e328_zeta2var.py KMAX
"""
import sys
import math
import numpy as np
import mpmath as mp

B2 = [1 / 6, -1 / 30, 1 / 42, -1 / 30, 5 / 66, -691 / 2730, 7 / 6, -3617 / 510]


def hurwitz(x, q):
    """zeta(x, q) for real x != 1, q >= 8 (array), Euler-Maclaurin; returns (pole-free part, q^{1-x})."""
    out = q ** (-x) / 2
    poch = x  # x(x+1)...(x+2p-2)
    for p in range(1, 9):
        out = out + B2[p - 1] / math.factorial(2 * p) * poch * q ** (-x - 2 * p + 1)
        poch *= (x + 2 * p - 1) * (x + 2 * p)
    return out  # caller adds q^{1-x}/(x-1)


def tables(k):
    r = np.arange(1, 2 ** k + 1, dtype=np.int64)
    t = r.copy(); b = np.zeros_like(r)
    for _ in range(k):
        odd = (t & 1) == 1
        t = np.where(odd, (3 * t + 1) // 2, t // 2); b += odd
    return r, t, b


def R(k, s, z, J=8, M=14, drop_corr=False):
    """R_k(s,z) = Z_k(s,z-s)/b(s)^k - zeta(z), real z (z = 1 allowed: finite part)."""
    w = z - s
    r, t, b = tables(k)
    al = r / 2.0 ** k; be = t / 3.0 ** b; eps = be - al
    lwt = -k * w * math.log(2) - b * s * math.log(3) - k * math.log((1 + 3.0 ** (-s)) * 2.0 ** (s - 1))
    wt = np.exp(lwt)                                         # weight / b^k
    G = np.zeros_like(al)
    for j in range(J):
        G += (j + al) ** (-w) * (j + be) ** (-s)
    q = al + J
    # m = 0 term: zeta_H(z, q) = q^{1-z}/(z-1) + hz0 ; split the pole
    hz0 = hurwitz(z, q)
    if abs(z - 1) < 1e-14:
        polepart = -np.log(q)                                # (q^{1-z} - 1)/(z-1) at z = 1
        tot_pole = -k * math.log(2)                          # (2^{k(1-z)} - 1)/(z-1) at z = 1
        zreg = float(mp.euler)                               # zeta(z) - 1/(z-1) at z = 1
    else:
        polepart = np.expm1((1 - z) * np.log(q)) / (z - 1)
        tot_pole = math.expm1(k * (1 - z) * math.log(2)) / (z - 1)
        zreg = float(mp.zeta(z) - 1 / (z - 1))
    G += polepart + hz0
    if not drop_corr:
        c = 1.0
        for m in range(1, M + 1):
            c *= (-s - m + 1) / m
            G += c * eps ** m * (q ** (1 - z - m) / (z + m - 1) + hurwitz(z + m, q))
    # sum_r wt * [1/(z-1)] = tot_pole + 1/(z-1); subtract zeta(z) = 1/(z-1) + zreg
    return float((wt * G).sum()) + tot_pole - zreg


def T(n):
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def brute(k, s, w, N):
    tot = 0.0
    for n in range(1, N + 1):
        m = n
        for _ in range(k):
            m = T(m)
        tot += n ** (-w) * m ** (-s)
    return tot


if __name__ == '__main__':
    KMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 18
    bfun = lambda s: (1 + 3.0 ** (-s)) * 2.0 ** (s - 1)
    print("e328 checks:")
    for (k, s, z) in [(3, 0.7, 3.0), (5, -0.4, 3.0), (5, 0.3, 3.5)]:
        N = 200000
        # brute partial sum + tail ~ b^k * N^{1-z}/(z-1) (equidistributed residues)
        bf = brute(k, s, z - s, N) + bfun(s) ** k * N ** (1 - z) / (z - 1)
        ex = (R(k, s, z) + float(mp.zeta(z))) * bfun(s) ** k
        exw = (R(k, s, z, drop_corr=True) + float(mp.zeta(z))) * bfun(s) ** k
        print(f"  k={k} s={s} z={z}: brute {bf:.10f}  hurwitz {ex:.10f}  diff {abs(bf-ex):.1e}   wrong(no m>=1) diff {abs(bf-exw):.1e}")
    print("  control s=0: max|R| =", max(abs(R(k, 0.0, z)) for k in (4, 8) for z in (0.5, 1.0, 1.7)))
    S = [-0.5, -0.3, -0.1, 0.1, 0.3, 0.5, 0.75, 1.0]
    Z = [0.5, 0.75, 0.9, 1.0, 1.1, 1.25, 1.5, 2.0]
    for s in S:
        print(f"\n s = {s}   b(s) = {bfun(s):.5f}")
        print("  k  " + "".join(f"   z={z:<5}" for z in Z))
        prev = None
        for k in range(2, KMAX + 1):
            row = [R(k, s, z) for z in Z]
            print(f" {k:2d}  " + "".join(f" {v:10.4g}" for v in row))
            if prev is not None and k == KMAX:
                print("  dk " + "".join(f" {a-b_:10.2e}" for a, b_ in zip(row, prev)))
            prev = row
        sys.stdout.flush()
