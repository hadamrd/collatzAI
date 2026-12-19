"""e202: GC kill test (paper/bet1_outline.md section 5, pre-registered).

Head offset O_k(a_1..a_k) = sum_{m<=k} 3^{m-1} 2^{-(a_1+..+a_m)} mod 3^n, letters a_i >= 1, total l.
Recursion: O_k(a_1..a_k) = phi_{a_1}(O_{k-1}(a_2..a_k)), phi_a(y) = 2^{-a}(3y+1), O_0 = 0.
At inner depth j (word length j) the offset is needed mod 3^{n-k+j}.
Exact integer counts c(x) = #{compositions of l into k parts with O_k = x mod 3^n}.
Reports R = sum c^2 / N, R0 = 1 + (N-1)/3^n, E = (R-1) 3^n/(N-1).
usage: python e202_gc_test.py theta nmin nmax   |   python e202_gc_test.py --validate
"""
import sys, math
import numpy as np
from itertools import combinations


def class_counts(n, k, l):
    """c over residues mod 3^n for compositions of l into k parts (int64)."""
    base = n - k
    # level j: dict l' -> array over residues mod 3^(base+j); l' in [j, l-(k-j)]
    # k > n: the innermost j0 = k-n letters are invisible mod 3^n (their terms carry 3^m, m >= n);
    # they only contribute composition multiplicity C(l'-1, j0-1) at modulus 3^0.
    j0 = max(0, k - n)
    if j0 == 0:
        cur = {0: np.zeros(3 ** base, dtype=np.int64)}
        cur[0][0] = 1
    else:
        cur = {lp: np.array([math.comb(lp - 1, j0 - 1)], dtype=np.int64) for lp in range(j0, l - (k - j0) + 1)}
    for j in range(j0 + 1, k + 1):
        M = 3 ** (base + j)
        xs = np.arange(M, dtype=np.int64)
        lo, hi = j, l - (k - j)
        new = {lp: np.zeros(M, dtype=np.int64) for lp in range(lo, hi + 1)}
        amax = hi - (j - 1)
        for a in range(1, amax + 1):
            t = (pow(2, a, M) * xs) % M
            valid = (t % 3) == 1
            child = t // 3
            for lp in range(max(lo, a + (j - 1)), hi + 1):
                src = cur.get(lp - a)
                if src is None:
                    continue
                new[lp][valid] += src[child[valid]]
        cur = new
    return cur[l]


def brute(n, k, l):
    M = 3 ** n
    inv2 = pow(2, -1, M)
    c = {}
    for cuts in combinations(range(1, l), k - 1):
        A = list(cuts) + [l]
        x = sum(pow(3, m) * pow(inv2, A[m], M) for m in range(k)) % M
        c[x] = c.get(x, 0) + 1
    return c


def stats(c, n):
    N = int(c.sum()); assert int(c.max()) ** 2 * 1.0 * len(c) < 9e18; s2 = int(np.dot(c, c))
    R = s2 / N; R0 = 1 + (N - 1) / 3 ** n; E = (R - 1) * 3 ** n / (N - 1)
    return N, R, R0, E


def mode_l(theta, k):
    best, lstar = -1e300, None
    for l in range(k, 6 * k + 30):
        lp = math.lgamma(l) - math.lgamma(k) - math.lgamma(l - k + 1) + (l - k) * math.log(theta)
        if lp > best:
            best, lstar = lp, l
    return lstar


def choose(theta, n, kmax=None):
    """smallest k (<= kmax, default n) with N(k, l*) >= 3^n, l* = mode of the total A_k (negative binomial)."""
    for k in range(1, (kmax or n) + 1):
        best, lstar = -1.0, None
        for l in range(k, 6 * k + 30):
            lp = math.lgamma(l) - math.lgamma(k) - math.lgamma(l - k + 1) + (l - k) * math.log(theta)
            if lp > best:
                best, lstar = lp, l
        if math.comb(lstar - 1, k - 1) >= 3 ** n:
            return k, lstar
    return None, None


if __name__ == "__main__":
    if sys.argv[1] == "--validate":
        for (n, k, l) in [(3, 2, 4), (4, 3, 6), (5, 4, 8), (6, 4, 9), (6, 5, 9), (7, 5, 11), (3, 5, 9), (4, 6, 10), (5, 7, 12)]:
            c = class_counts(n, k, l); b = brute(n, k, l)
            ok = all(c[x] == b.get(x, 0) for x in range(3 ** n)) and c.sum() == math.comb(l - 1, k - 1)
            print(f"validate n={n} k={k} l={l}: N={c.sum()} match={ok}")
        sys.exit()
    theta = float(sys.argv[1]); nmin, nmax = int(sys.argv[2]), int(sys.argv[3])
    mode = sys.argv[4] if len(sys.argv) > 4 else "prereg"   # prereg | kgt (allow k > n) | keqn (k = n, deviation)
    print(f"theta={theta} mode={mode}")
    print(" n   k   l        N        N/3^n      R        R0        E       E ratio")
    prevE = None
    for n in range(nmin, nmax + 1):
        if mode == "keqn":
            k = n; l = mode_l(theta, k)
        else:
            k, l = choose(theta, n, 3 * n if mode == "kgt" else n)
        if k is None:
            print(f"{n:2d}  no k <= n with N >= 3^n"); continue
        c = class_counts(n, k, l)
        N, R, R0, E = stats(c, n)
        r = "" if prevE is None else f"{E / prevE:.3f}"
        print(f"{n:2d}  {k:2d}  {l:3d}  {N:10d}  {N / 3 ** n:7.3f}  {R:8.4f}  {R0:8.4f}  {E:8.4f}  {r}", flush=True)
        prevE = E
        del c
