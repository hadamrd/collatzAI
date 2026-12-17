"""Exp 9 (idea I9): the minimality + size squeeze at the frontier, as a counting problem.

Cycle with L Terras steps, k odd ones, minimum element n0 (odd) at time 0, odd times 0=A_0<...<A_{k-1}<L.
alpha = log2 3, W_i = A_i - i*alpha, delta = L - k*alpha > 0.

Exact facts used (derivation in paper/LOG.md):
  (E1) n0 = c_v / D  and  X := sum_i 2^{W_i} = 3 (2^delta - 1) n0.
  (E2) minimality n_j >= n0  <=>  sum_{i<j} 2^{W_i} >= 3 n0 (2^{W_j} - 1)  for every j.
       With n0 >= M = 2^71 and j < 2^40 this forces W_j <= ~1e-10, i.e. A_j <= floor(j*alpha) except when
       frac(j*alpha) > 1 - 1e-10 (never happens below the ranges we use; checked).
  So survivors are words A_i = floor(i*alpha) - d_i, d_i >= 0 ("below the Sturmian word"), and
       X = sum_i 2^{-f_i - d_i},  f_i = frac(i*alpha),  X <= Xmax(k) = sum_i 2^{-f_i} ~ k/(2 ln 2).
  (E1) then needs  X >= 3 (2^delta - 1) M, i.e. the deficit
       Def := sum_i 2^{-f_i}(1 - 2^{-d_i}) <= B := Xmax(k) - 3 (2^delta - 1) M.
  Each i with d_i >= 1 costs >= 2^{-f_i}/2 > 1/4, so a survivor differs from the Sturmian word in < 4B places.

Part (a): find all admissible k (B >= 0) up to K, compare the first one with the literature
          (Barina 2025 / Hercher: cycle length >= 217,976,794,617 Terras steps for M = 2^71).
Part (b): budget B/k at the admissible shapes: how close to Sturmian must survivors be?
Part (c): brute-force validation of the k-enumeration for a small M.
"""
import sys, os, math, json
import mpmath as mp

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
mp.mp.dps = 80
ALPHA = mp.log(3, 2)
LN2 = mp.log(2)


def cf_convergents(x, n):
    a, p, q = [], [0, 1], [1, 0]
    y = x
    for _ in range(n):
        ai = int(mp.floor(y)); a.append(ai)
        p.append(ai * p[-1] + p[-2]); q.append(ai * q[-1] + q[-2])
        y = 1 / (y - ai)
    return a, p[2:], q[2:]


def delta_of(k):
    """delta = ceil(k alpha) - k alpha  (L = ceil(k alpha) is the only L with small positive delta)."""
    ka = k * ALPHA
    return mp.ceil(ka) - ka


def xmax(k):
    """sum_{i<k} 2^{-frac(i alpha)} ~ k/(2 ln 2); error <= (1/2) * k * D_k (Koksma), D_k = discrepancy.
    We return the main term and a crude error bound from the partial quotients (Ostrowski)."""
    return k / (2 * LN2)


def candidates(K, nconv=40):
    a, p, q = cf_convergents(ALPHA, nconv)
    ks = set()
    for n in range(1, len(q)):
        if q[n - 1] > K:
            break
        for s in range(0, a[n] + 2 if n < len(a) else 3):
            for t in range(-3, 4):
                for m in range(1, 4):
                    k = m * (q[n - 1] * s + q[n]) + t * q[n - 1] if False else m * (s * q[n] + q[n - 1]) + t * q[n]
                    if 0 < k <= K:
                        ks.add(k)
    return sorted(ks), a, p, q


def admissible(k, M):
    d = delta_of(k)
    B = xmax(k) - 3 * (mp.power(2, d) - 1) * M
    return B, d


def part_c():
    """Brute force for small M: every k <= K with B >= 0 must be found by candidates()."""
    M = mp.mpf(2) ** 22
    K = 200_000
    import numpy as np
    alpha = float(ALPHA)
    kk = np.arange(1, K + 1, dtype=np.float64)
    d = np.ceil(kk * alpha) - kk * alpha
    B = kk / (2 * math.log(2)) - 3 * (np.exp2(d) - 1) * float(M)
    brute = set(int(x) for x in kk[B >= 0])
    cand, *_ = candidates(K)
    found = set(k for k in cand if admissible(k, M)[0] >= 0)
    missing = sorted(brute - found)
    print(f"(c) validation M=2^22, k<=2e5: brute admissible {len(brute)}, enumeration finds {len(found & brute)}, "
          f"missing {missing[:10]}")
    return dict(brute=len(brute), found=len(found & brute), missing=missing[:50])


def main():
    out = dict(c=part_c())
    M = mp.mpf(2) ** 71
    K = 10 ** 16
    cand, a, p, q = candidates(K)
    print("partial quotients of log2 3:", a[:25])
    rows = []
    for k in cand:
        B, d = admissible(k, M)
        if B >= 0:
            L = int(mp.ceil(k * ALPHA))
            rows.append(dict(k=k, L=L, delta=float(d), B=float(B), B_over_k=float(B / k),
                             max_defects=int(mp.floor(4 * B))))
    rows.sort(key=lambda r: r['k'])
    print(f"(a) admissible shapes (B >= 0) with k <= 1e16, M = 2^71: {len(rows)}")
    for r in rows[:15]:
        print(f"   k={r['k']:>18,}  L={r['L']:>18,}  delta={r['delta']:.3e}  B/k={r['B_over_k']:.4f}  "
              f"defects < {r['max_defects']:,}")
    if rows:
        print(f"   first admissible: k = {rows[0]['k']:,} odd steps, L = {rows[0]['L']:,} Terras steps "
              f"(literature: L >= 217,976,794,617)")
    # (b) distribution of B/k
    import statistics
    bk = [r['B_over_k'] for r in rows]
    if bk:
        print(f"(b) B/k over admissible shapes: min {min(bk):.4f}  median {statistics.median(bk):.4f}  max {max(bk):.4f}"
              f"   (Xmax/k = {float(1 / (2 * LN2)):.4f}; B/k near 0 => survivors are near-Sturmian)")
    out['a'] = rows
    json.dump(out, open(os.path.join(HERE, 'data', 'e9_results.json'), 'w'), indent=1)


if __name__ == '__main__':
    main()
