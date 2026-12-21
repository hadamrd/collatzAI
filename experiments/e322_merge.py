"""e322: merge with the director's lattice identities (orders 26, M).

On Z[1/3] (theta = 1/2), mu(xi) = E chi_xi(Y), chi_xi = e_R(xi .) e_3(xi .):
 (a) 2 mu(2 xi) = mu(xi) + mu(3 xi)   [stationarity; chi_xi(1) = conj e_2(xi) = 1 on Z[1/3]]
     => mu(2^a 3^b u) = E c_u(b + Bin(a, 1/2)),  c_u(b) = mu(3^b u).
 (b) c_u(b) = (d_u(b) - d_u(b+1))/2,  d_u(b) = mu(3^b u / 2)   [chi_{3^b u/2}(1) = -1].
 (d) resonance r = 2^a 3^{-k}, a = 2k + dm:  mu = (1/2) sum_b d(b) [p_a(b+k) - p_a(b+k-1)]  (exact), and since b = -k
     sits at the centre of Bin(2k,1/2) the first difference vanishes to first order:
     k^{3/2} |mu| -> pi^{-1/2} |S|,  S = sum_b (b - 1/2 - dm/2) d(b).
Sources: c(b), d(b) for b >= 0 from the exact real recursion (e320 style, F(i,j) = phi_R(3^i 2^j));
         c(-n) = mu(3^{-n}), d(-n) = mu(3^{-n}/2), and mu(2^a 3^{-k}) from the e316 exact DP (m = 0, -1, a).
Checks printed: (a) DP vs binomial average; (b) both signs of b; (d) exact sum and asymptotic constant vs e320.
Usage: python e322_merge.py
"""
import math
import numpy as np
import e316_resonant_exact as E


def rows(theta=0.5, dmax=60, EPS=45, keep_i=70):
    L3 = math.log2(3); Imax = int((dmax + EPS) / (-(L3 - 1 / (1 - theta))) * 2.6) + 200
    amax = int(math.log(1e-17) / math.log(theta)) + 2
    jlo = -EPS - int(L3 * Imax) - amax - 5; J = np.arange(jlo, dmax + 1); nJ = len(J)
    p = np.array([(1 - theta) * theta ** (a - 1) for a in range(1, amax + 1)])
    Fn = np.zeros(nJ, complex); Fn[(Imax + 1) * L3 + J < -EPS] = 1; keep = {}
    for i in range(Imax, -1, -1):
        Lm = amax - jlo + 1; Xm = (3 ** i) % (1 << Lm); ph = np.ones(Lm + 1, complex)
        for L in range(1, Lm + 1):
            v = Xm & ((1 << L) - 1); fr = (v >> (L - 53)) / 2.0 ** 53 if L > 53 else v / 2.0 ** L
            ph[L] = complex(math.cos(2 * math.pi * fr), -math.sin(2 * math.pi * fr))
        Fi = np.zeros(nJ, complex)
        for a in range(1, amax + 1):
            s = np.arange(nJ) - a; ok = s >= 0; Lv = np.clip(a - J, 0, None); Fi[ok] += p[a - 1] * ph[Lv[ok]] * Fn[s[ok]]
        Fi[i * L3 + J < -EPS] = 1; Fn = Fi
        if i <= keep_i:
            keep[i] = {int(j): Fi[idx] for idx, j in enumerate(J) if -45 <= j <= dmax}
    return keep


def main():
    th = 0.5
    F = rows()
    phi2 = F[0]  # phi_R(2^j)
    NB = 34
    c = {b: F[b][0] for b in range(0, 70)}
    d = {b: F[b][-1] for b in range(0, 70)}
    for n in range(1, NB + 1):
        c[-n] = E.mu_res(n, 0, th, phi2)
        d[-n] = E.mu_res(n, -1, th, phi2)
    print("(b) check  c(b) - (d(b)-d(b+1))/2 :")
    for b in list(range(-NB, -NB + 4)) + list(range(-6, 6)) + [20, 40]:
        print(f"   b={b:4d}  c={c[b]:.6e}  err={abs(c[b] - (d[b] - d[b+1]) / 2):.1e}  |d(b)|={abs(d[b]):.2e}")
    print("(a) check  mu(2^a 3^-k) [DP] vs E c(-k + Bin(a,1/2)) :")
    for k in (4, 7, 10):
        for a in (0, 1, 3, k, 2 * k, 2 * k + 4):
            dp = E.mu_res(k, a, th, phi2) if a > 0 else c[-k]
            bi = sum(math.comb(a, j) * 2.0 ** -a * c[j - k] for j in range(a + 1))
            print(f"   k={k:2d} a={a:3d}  DP={dp:.6e}  binom={bi:.6e}  err={abs(dp - bi):.1e}")
    print("(d) resonance a = 2k + dm via d(b), and asymptotic constant pi^-1/2 |S|:")
    bs = sorted(b for b in d if b <= 65)
    for dm in (0, 4):
        S = sum((b - 0.5 - dm / 2) * d[b] for b in bs)
        print(f"   dm={dm}: S = {S:.5f}, pi^-1/2|S| = {abs(S)/math.sqrt(math.pi):.4f};  tail |d(-{NB})|={abs(d[-NB]):.1e}")
        for k in (16, 32, 64, 256, 2048):
            a = 2 * k + dm
            pa = lambda x: math.exp(E.lbinom(a, x) - a * math.log(2)) if 0 <= x <= a else 0.0
            ex = 0.5 * sum(d[b] * (pa(b + k) - pa(b + k - 1)) for b in bs if b >= -NB)
            print(f"      k={k:5d}  k^1.5|mu| via d-sum = {k**1.5*abs(ex):.4f}")


if __name__ == "__main__":
    main()
