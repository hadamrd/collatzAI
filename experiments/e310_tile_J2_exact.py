"""e310 (orders 21, K1): exact joint L^2 of the Collatz-branch IFS on R x Q_3 along cylinders.

IFS (bit form, adelic.md section 4): psi_0(y) = y/2, psi_1(y) = (3y+1)/2 on R x Q_3 (same rational formula at both places),
coin P(0) = theta, P(1) = 1 - theta (theta = 1/2: Tao's law; letters a = runs 0^{a-1}1).  Haar Jacobian of psi_b is 1/2.
Start from g_0 = 1_D / m(D), D = [0, R] x Z_3, and apply the transfer operator P g = sum_b (p_b / (1/2)) g o psi_b^{-1}:
    g_n = P^n g_0 = sum_{|w| = n} p_w 2^n 1_{psi_w D} / m(D),
    J2(n) = ||g_n||^2 = (1/m(D)^2) sum_{u,v} (p_u 2^n)(p_v 2^n) m(psi_u D  cap  psi_v D).
psi_w(y) = r_w y + s_w with r_w = 3^{m_w} 2^{-n} (m_w = number of 1s), s_w = S_w / 2^n, S_w integer (exact).
psi_w D = [s_w, s_w + r_w R] x (s_w + 3^{m_w} Z_3).  For m_u <= m_v the 3-adic parts meet iff s_u = s_v mod 3^{m_u}, and
then the intersection has Haar 3^{-m_v}; the real overlap is an exact interval overlap (integers after scaling by 2^n).
Facts (PROVED, elementary):
  (a) J2(n) is nondecreasing: ||Pg||^2 = (sum_b p_b^2/(1/2)) ||g||^2 + 2 <cross> >= ||g||^2 at theta = 1/2 (the diagonal
      factor sum_b 2 p_b^2 = 1 + (2 theta - 1)^2 is exactly 1 at 1/2 and > 1 otherwise: controls grow trivially).
  (b) psi_W(U) - psi_W(Y') = r_W (U - Y') -> 0 a.s. at both places, so g_n m -> mu in law; if sup_n J2(n) < infinity then mu
      has an L^2 density (weak compactness).  The converse (tile => bounded J2 for this D) is INFERENCE, not proved.
Output: J2(n), its diagonal part (= 1/m(D) * (1+(2th-1)^2)^n), the off-diagonal overlap part, and increments.
Check: n <= 6 brute force over all pairs with Fractions (independent code path).  Wrong variant (must differ): drop the
3-adic condition (real overlaps only).
Usage: python e310_tile_J2_exact.py theta Nmax [R] [--check] [--byj]   (--byj: split by j = difference of ones-counts)
"""
import sys, numpy as np
from fractions import Fraction as Fr

args = [a for a in sys.argv[1:] if not a.startswith('--')]
th = Fr(args[0]); NMAX = int(args[1]); R = int(args[2]) if len(args) > 2 else 4
CHECK = '--check' in sys.argv
assert NMAX <= 23 and R < 8            # S < 3^23 < 2^37 for the int64 composite key


def words(n):
    """arrays over all 2^n words (psi_w = psi_{b1} o ... o psi_{bn}): m (ones), S = s_w 2^n (exact int64, < 3^n),
    res = s_w mod 3^n (exact; multiplication by 1/2 mod 3^n done as halving, no overflow)."""
    M = 3**n
    m = np.zeros(1, np.int64); S = np.zeros(1, np.int64); res = np.zeros(1, np.int64)
    half = lambda x: np.where(x % 2 == 0, x//2, (x + M)//2)          # x * 2^{-1} mod M for 0 <= x < 2M
    for k in range(1, n+1):
        m0, S0, r0 = m, S, half(res)                                   # s = s'/2
        m1, S1, r1 = m + 1, 3*S + 2**(k-1), half((3*res + 1) % M)      # s = (3 s' + 1)/2
        m = np.concatenate([m0, m1]); S = np.concatenate([S0, S1]); res = np.concatenate([r0, r1])
    return m, S, res


def J2_fast(n, th, R, wrong=False):
    m, S, res = words(n)
    p0, p1 = float(th), float(1 - th)
    w = (p0**(n - m)) * (p1**m) * 2.0**n                       # p_w 2^n
    tot = 0.0; diag = 0.0; global BYJ; BYJ = {}
    for m1 in range(n+1):
        i1 = np.nonzero(m == m1)[0]
        for m2 in range(m1, n+1):
            i2 = np.nonzero(m == m2)[0]
            mod = 3**m1
            k1 = res[i1] % mod if not wrong else np.zeros(len(i1), np.int64)
            k2 = res[i2] % mod if not wrong else np.zeros(len(i2), np.int64)
            l1 = 3**m1 * R; l2 = 3**m2 * R                     # interval lengths scaled by 2^n (integers)
            # sort group 2 by (key, S)
            uk, inv = np.unique(np.concatenate([k1, k2]), return_inverse=True)   # dense key ranks (< 2^26)
            r1k, r2k = inv[:len(k1)].astype(np.int64), inv[len(k1):].astype(np.int64)
            o = np.lexsort((S[i2], r2k)); S2i = S[i2][o]; S2 = S2i.astype(np.float64); W2 = w[i2][o]
            comp2 = r2k[o] * 2**37 + S2i                            # int64 composite: rank < 2^26, S < 3^24 < 2^37
            cw = np.concatenate([[0.0], np.cumsum(W2)]); cws = np.concatenate([[0.0], np.cumsum(W2*S2)])
            Ai = S[i1]; A = Ai.astype(np.float64); base = r1k * 2**37
            W1 = w[i1]
            def rng(lo, hi):                                     # indices of group-2 with S in [A+lo, A+hi], same key
                lo_c = np.maximum(Ai + lo, 0)                     # S >= 0 always; clamp keeps the key block
                a = np.searchsorted(comp2, base + lo_c, 'left'); b = np.searchsorted(comp2, base + np.minimum(Ai + hi, 2**37 - 1), 'right')
                return a, b
            lo_mid, hi_mid = min(0, l1 - l2), max(0, l1 - l2)
            s = 0.0
            # region 1: d in [-l2, lo_mid): phi = d + l2 = S_v - A + l2
            a, b = rng(-l2, lo_mid - 1)
            s += (W1*((cws[b]-cws[a]) + (l2 - A)*(cw[b]-cw[a]))).sum()
            # region 2: d in [lo_mid, hi_mid]: phi = min(l1, l2)
            a, b = rng(lo_mid, hi_mid)
            s += (W1*(min(l1, l2)*(cw[b]-cw[a]))).sum()
            # region 3: d in (hi_mid, l1]: phi = l1 - d = l1 + A - S_v
            a, b = rng(hi_mid + 1, l1)
            s += (W1*((l1 + A)*(cw[b]-cw[a]) - (cws[b]-cws[a]))).sum()
            val = s / 2.0**n * 3.0**(-m2)                        # real length back to R units, times 3-adic measure
            mult = 1 if m1 == m2 else 2
            tot += mult*val
            BYJ[m2 - m1] = BYJ.get(m2 - m1, 0.0) + mult*val/float(R)**2
            if m1 == m2 and not wrong:
                diag += (W1**2).sum() * (l1 / 2.0**n) * 3.0**(-m1)   # u = v terms
    mD = float(R)
    return tot/mD**2, diag/mD**2


def J2_brute(n, th, R):
    """independent: all ordered pairs, exact Fractions, 3-adic ball test via valuations of s_u - s_v."""
    ws = []
    for idx in range(2**n):
        bits = [(idx >> (n-1-i)) & 1 for i in range(n)]       # b1..bn
        r, s, p = Fr(1), Fr(0), Fr(1)
        for b in reversed(bits):                               # build psi_{b1} o ... o psi_{bn}: apply inner first
            if b == 0: r, s = r/2, s/2; p *= th
            else: r, s = 3*r/2, (3*s+1)/2; p *= 1-th
        ws.append((r, s, p, bits.count(1)))
    def v3(x):
        if x == 0: return 10**9
        v = 0; num, den = x.numerator, x.denominator
        while num % 3 == 0: num //= 3; v += 1
        while den % 3 == 0: den //= 3; v -= 1
        return v
    tot = Fr(0)
    for ru, su, pu, mu in ws:
        for rv, sv, pv, mv in ws:
            lo, hi = max(su, sv), min(su + ru*R, sv + rv*R)
            if hi <= lo: continue
            if v3(su - sv) < min(mu, mv): continue
            tot += pu*pv*4**n*(hi - lo)*Fr(1, 3**max(mu, mv))
    return float(tot / R**2)


if CHECK:
    for n in range(1, 7):
        jf, _ = J2_fast(n, th, R); jb = J2_brute(n, th, R); jw, _ = J2_fast(n, th, R, wrong=True)
        print(f"[check] n={n} fast={jf:.12f} brute={jb:.12f} |diff|={abs(jf-jb):.1e}   WRONG(no 3-adic)={jw:.6f}")
    sys.exit()

print(f"e310 theta={th} R={R}  (D = [0,R] x Z_3, m(D) = R)")
print(" n    J2(n)        diag       offdiag     dJ2        offdiag/diag")
prev = None
for n in range(0, NMAX+1):
    if n == 0:
        J, d = 1.0/R, 1.0/R
    else:
        J, d = J2_fast(n, th, R)
    print(f"{n:2d}  {J:.8f}  {d:.6f}  {J-d:.8f}  {'' if prev is None else f'{J-prev:+.6f}'}   {(J-d)/d:.5f}", flush=True)
    if '--byj' in sys.argv and n > 0:
        BYJ[0] -= d
        print("      off-diagonal by |j| = |m_v - m_u|: " + " ".join(f"{jj}:{BYJ[jj]:.4f}" for jj in sorted(BYJ) if BYJ[jj] > 1e-6))
    prev = J
