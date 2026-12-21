"""e311 (orders 21, K1/K3): exact cylinder overlaps of a small box E under the Collatz-branch IFS on R x Q_3.

E = [a, a+L] x (x + 3^k Z_3), a = A/Q, L = Lq/Q (rationals), x integer.  psi_w(y) = r_w y + s_w, r_w = 3^m 2^{-n}.
psi_w E = [r_w a + s_w, r_w (a+L) + s_w] x (r_w x + s_w + 3^{m+k} Z_3).
Off-diagonal overlap  O_n(E) = (1/m(E)) sum_{u != v} m(psi_u E cap psi_v E)   (so J2_n(E) = (1 + O_n(E))/m(E) at theta = 1/2).
If supp mu = K is a tile (K = psi_0 K u psi_1 K a.e. disjoint) and E is contained in K, the pieces psi_w E are pairwise
disjoint (psi_w K are), so O_n(E) = 0 for every n.  Conversely O_n(E) > 0 at some n shows E is not inside a tile
(PROVED, one line: disjointness of psi_u K, psi_v K is inherited by subsets).  O_n(E) is nondecreasing in n? (not needed.)
Test points: the trivial-cycle point (1, 1) (psi_0 psi_1 (1) = 1, the Collatz cycle 1 -> 2 -> 1), the point (2, 2),
and generic points of the support (sampled, as controls).
Check: n <= 5 brute force with Fractions.
Usage: python e311_box_overlaps.py Nmax [--check]
"""
import sys, numpy as np
from fractions import Fraction as Fr

NMAX = int([a for a in sys.argv[1:] if not a.startswith('--')][0])
assert NMAX <= 20


def build(n, k):
    MOD = 3**(n+k)
    half = lambda x: np.where(x % 2 == 0, x//2, (x + MOD)//2)
    m = np.zeros(1, np.int64); S = np.zeros(1, np.int64); res = np.zeros(1, np.int64)
    for j in range(1, n+1):
        m = np.concatenate([m, m+1]); S2 = np.concatenate([S, 3*S + 2**(j-1)])
        res = np.concatenate([half(res), half((3*res + 1) % MOD)]); S = S2
    return m, S, res, MOD


def overlaps(n, A, Lq, Q, x, k):
    """sum over ordered u != v of m(psi_u E cap psi_v E) / m(E); exact integer geometry, float accumulation."""
    if n == 0: return 0.0
    m, S, res, MOD = build(n, k)
    inv2n = 1
    for _ in range(n): inv2n = (inv2n * ((MOD + 1)//2)) % MOD
    # 3-adic centre c_w = r_w x + s_w = 3^m x 2^{-n} + s_w  (mod 3^{n+k})
    p3 = np.array([pow(3, int(mm), MOD) for mm in range(n+1)], dtype=object)
    cx = np.array([(int(p3[mm]) * (x % MOD) % MOD) * inv2n % MOD for mm in range(n+1)], dtype=np.int64)
    c = (cx[m] + res) % MOD
    start = (3**m) * A + S * Q               # real start scaled by 2^n Q (integer)
    tot = 0.0
    for m1 in range(n+1):
        i1 = np.nonzero(m == m1)[0]
        for m2 in range(m1, n+1):
            i2 = np.nonzero(m == m2)[0]
            mod = 3**(m1 + k)
            k1, k2 = c[i1] % mod, c[i2] % mod
            l1, l2 = 3**m1 * Lq, 3**m2 * Lq
            uk, inv = np.unique(np.concatenate([k1, k2]), return_inverse=True)
            r1, r2 = inv[:len(k1)].astype(np.int64), inv[len(k1):].astype(np.int64)
            st1, st2 = start[i1], start[i2]
            off = -min(st1.min(), st2.min()) + l2 + 1
            o = np.lexsort((st2, r2)); s2 = st2[o] + off; s2f = s2.astype(np.float64)
            SH = 2**42
            comp = r2[o] * SH + s2
            cw = np.arange(len(s2) + 1, dtype=np.float64); cws = np.concatenate([[0.0], np.cumsum(s2f)])
            a1 = st1 + off; a1f = a1.astype(np.float64); base = r1 * SH
            def rng(lo, hi):
                a = np.searchsorted(comp, base + np.maximum(a1 + lo, 0), 'left')
                b = np.searchsorted(comp, base + np.minimum(a1 + hi, SH - 1), 'right')
                return a, b
            lo_mid, hi_mid = min(0, l1 - l2), max(0, l1 - l2)
            s = 0.0
            a, b = rng(-l2, lo_mid - 1); s += ((cws[b]-cws[a]) + (l2 - a1f)*(cw[b]-cw[a])).sum()
            a, b = rng(lo_mid, hi_mid); s += (min(l1, l2)*(cw[b]-cw[a])).sum()
            a, b = rng(hi_mid + 1, l1); s += ((l1 + a1f)*(cw[b]-cw[a]) - (cws[b]-cws[a])).sum()
            if m1 == m2: s -= len(i1) * l1          # remove u = v (each overlaps itself fully)
            val = s / (2.0**n * Q) * 3.0**(-(m2 + k))
            tot += val if m1 == m2 else 2*val
    mE = Lq / Q * 3.0**(-k)
    return tot / mE


def brute(n, A, Lq, Q, x, k):
    a, L = Fr(A, Q), Fr(Lq, Q)
    def v3(z):
        if z == 0: return 10**9
        v = 0; p, q = z.numerator, z.denominator
        while p % 3 == 0: p //= 3; v += 1
        while q % 3 == 0: q //= 3; v -= 1
        return v
    ws = []
    for idx in range(2**n):
        r, s = Fr(1), Fr(0)
        for i in reversed(range(n)):
            b = (idx >> i) & 1
            if b == 0: r, s = r/2, s/2
            else: r, s = 3*r/2, (3*s+1)/2
        mm = v3(r)
        ws.append((r*a + s, r*(a+L) + s, r*x + s, mm))
    tot = Fr(0)
    for i, (lu, hu, cu, mu) in enumerate(ws):
        for j, (lv, hv, cv, mv) in enumerate(ws):
            if i == j: continue
            lo, hi = max(lu, lv), min(hu, hv)
            if hi <= lo or v3(cu - cv) < min(mu, mv) + k: continue
            tot += (hi - lo) * Fr(1, 3**(max(mu, mv) + k))
    return float(tot / (L * Fr(1, 3**k)))


if '--check' in sys.argv:
    for (A, Lq, Q, x, k) in ((7, 2, 8, 1, 1), (3, 5, 4, 2, 2), (11, 3, 16, 4, 1)):
        for n in range(1, 6):
            print(f"[check] box a={A}/{Q} L={Lq}/{Q} x={x} k={k} n={n}: fast={overlaps(n, A, Lq, Q, x, k):.12f} brute={brute(n, A, Lq, Q, x, k):.12f}")
    sys.exit()

rng0 = np.random.default_rng(311)
boxes = []
for (pt, x) in (((1, 1), 1), ((2, 2), 2)):
    for k in (1, 2, 3):
        for q in (3, 5, 7):                      # half-width 2^-q
            Q = 2**(q+1); boxes.append((f"({pt[0]},{pt[1]}) k={k} hw=2^-{q}", pt[0]*Q - 2, 4, Q, x, k))
# generic controls: real centre in [0.6, 1.6], 3-adic centre a random unit = 2 mod 3 class, same sizes
for t in range(4):
    cr = 0.6 + rng0.random(); x = int(rng0.integers(0, 3**6)) * 3 + 2
    for k in (2,):
        for q in (3, 5, 7):
            Q = 2**(q+1); A = int(round(cr*Q)) - 2
            boxes.append((f"rand{t} ({A+2}/{Q},{x}) k={k} hw=2^-{q}", A, 4, Q, x, k))
print("e311: off-diagonal overlap O_n(E) (0 = cylinder images of E pairwise disjoint so far)")
print(" box" + " "*36 + "  ".join(f"n={n:2d}" for n in range(2, NMAX+1, 2)) + "   first n with O_n > 0")
for name, A, Lq, Q, x, k in boxes:
    vals = []; first = None
    for n in range(1, NMAX+1):
        o = overlaps(n, A, Lq, Q, x, k)
        if o > 1e-15 and first is None: first = n
        vals.append(o)
    print(f" {name:38s} " + "  ".join(f"{vals[n-1]:.1e}" for n in range(2, NMAX+1, 2)) + f"   {first}", flush=True)
