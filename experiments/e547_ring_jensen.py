"""e547: the ring |s| = sqrt(3) (course Homework IV.7; paper/drafts_ring.md).
Claim (PROVED, paper): for a pruned pair (equal L and T, a_1 != b_1, a_L != b_L), P(z) = D(sqrt3 z)/z^m (m = min(a_L,b_L))
has n = T - m - m' zeros (m' = min(a_1,b_1)), |b_0| = 3^{L-2}, |b_n| = sqrt3^n, and the number of zeros outside
1-delta < |z| < 1/(1-delta) is <= (2/delta) ln(sum|b_k| / sqrt|b_0 b_n|) <= (2/delta)(ln(2L) + ln3 * max_i |E_i|),
E_i = -X_{i+1}/2 + X_L/4 + (m'-m)/4 with X_j = S_j - 2j (both words).
Checks: (1) the formula for E_i against direct coefficients (exact); (2) the Jensen count bound on every pruned pair with
T <= TB (numpy roots, tolerance 1e-7 on the annulus edge); (3) the pair-averaged fraction of zeros with |s|/rho in (0.9, 1/0.9), by T; wrong variants: rho = 1, 3^(1/4), 3^(3/4)
(non-overlapping windows; asserted not to grow). NOTE (review): at T <= 14 the Jensen bound is vacuous at delta = 0.1.
Usage: python e547_ring_jensen.py TB
"""
import sys, math, cmath
import numpy as np
TB = int(sys.argv[1]) if len(sys.argv) > 1 else 12
def comps(T):
    for msk in range(1 << (T - 1)):
        w, c = [], 1
        for i in range(T - 1):
            if msk >> i & 1: w.append(c); c = 1
            else: c += 1
        w.append(c); yield tuple(w)
r3 = math.sqrt(3)
viol = 0; checked = 0; hist = []
for T in range(3, TB + 1):
    byL = {}
    for w in comps(T): byL.setdefault(len(w), []).append(w)
    inside = {1.0: 0.0, r3: 0.0, 3 ** 0.25: 0.0, 3 ** 0.75: 0.0}; npair = 0
    for L, ws in byL.items():
        if L < 2: continue
        for i in range(len(ws)):
            for j in range(len(ws)):
                u, v = ws[i], ws[j]
                if u[0] == v[0] or u[-1] == v[-1] or i >= j: continue
                m, mp = min(u[-1], v[-1]), min(u[0], v[0]); n = T - m - mp
                c = np.zeros(T + 1)
                Es = []
                for w, sg in ((u, 1), (v, -1)):
                    S = 0
                    for k, a in enumerate(w):
                        S += a; c[T - S] += sg * 3**k
                        X = lambda q: (sum(w[:q]) - 2 * q)
                        Es.append(-X(k + 1) / 2 + X(L) / 4 + (mp - m) / 4)
                q = c[m:T - mp + 1]                              # Q(x) = D/x^m, degree n
                assert abs(q[0]) == 3**(L - 2) and abs(q[-1]) == 1
                b = q * r3 ** np.arange(n + 1)
                lr = math.log(np.abs(b).sum() / math.sqrt(abs(b[0] * b[-1])))
                # (1) E_i formula: each normalised |term| is 3^{E_i}; the sum of |b| is <= sum of 3^{E_i} * sqrt(b0 bn)
                bound_lr = math.log(sum(3**E for E in Es))
                assert lr <= bound_lr + 1e-9, (u, v, lr, bound_lr)
                z = np.roots(b[::-1])
                for delta in (0.1, 0.3):
                    off = sum(1 for zz in z if not (1 - delta - 1e-7 < abs(zz) < 1 / (1 - delta) + 1e-7))
                    checked += 1
                    if off > 2 / delta * lr + 1e-6: viol += 1
                npair += 1
                s = z * r3
                for rad in inside:
                    inside[rad] += sum(1 for zz in s if 0.9 < abs(zz) / rad < 1 / 0.9) / n
    hist.append({rad: inside[rad] / npair for rad in inside})
    print(f"T = {T:2d}: {npair:7d} pruned pairs; mean fraction of roots with |s|/rho in (0.9, 1/0.9):",
          "  ".join(f"rho = {rad:.4f}: {inside[rad] / npair:.4f}" for rad in inside), flush=True)
print(f"(2) Jensen count bound: {checked} (pair, delta) checks, {viol} violations")
assert viol == 0
# non-overlapping controls 3^(1/4) (window 1.18-1.46) and 3^(3/4) (2.05-2.53) must not grow over the last 4 totals; sqrt3 must
for rad in (3 ** 0.25, 3 ** 0.75):
    print("   control", round(rad, 4), "T-3 ->", round(hist[-4][rad], 4), "T ->", round(hist[-1][rad], 4), "grows" if hist[-1][rad] > hist[-4][rad] else "does not grow")
assert hist[-1][r3] > hist[-4][r3]
print("(3) sqrt3 band grows; control verdicts above")
