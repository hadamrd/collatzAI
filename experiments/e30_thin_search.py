"""Exp 30: attack on (MIN).  Search for thin 3-adic roots far beyond the exhaustive range.

Exact single-root evaluation: Z_n(y) = (L^n 1)(y) by layered dynamic programming.  After t steps a node only matters
mod 3^(n-t+1), so layers have at most min(2^t, 3^(n-t)) nodes  (n = 32: under 10^6).
Beam search over class-2 roots (no ties there; the global minimum is p/g times the class-2 minimum one level down).
The result is an UPPER bound on min d_n.  If thin roots decayed faster than g^-n for good, (MIN) would be in trouble.
Usage: e30_thin_search.py lam nmax beam        Bounded: single core, < 100 MB."""
import sys, math, time
import numpy as np
sys.stdout.reconfigure(encoding='utf-8')
A = math.log2(3)


def g(lam): return lam ** -2 + (lam ** (A - 2) + lam ** (A - 1)) / 3


def Zroot(y, n, lam):
    """lam-weighted size of the depth-n backward tree of root y (y = 2 mod 3, given mod 3^(n+1))."""
    nodes = np.array([y % 3 ** (n + 1)], dtype=np.int64); w = np.ones(1)
    p, w2, w8 = lam ** -2, lam ** (A - 2), lam ** (A - 1)
    for t in range(n):
        Mn = 3 ** (n - t)
        c = nodes % 9
        s2 = c == 2; s8 = c == 8
        ch = np.concatenate([(4 * nodes) % Mn, ((4 * nodes[s2] - 2) // 3) % Mn, ((2 * nodes[s8] - 1) // 3) % Mn])
        ww = np.concatenate([p * w, w2 * w[s2], w8 * w[s8]])
        nodes, inv = np.unique(ch, return_inverse=True)
        w = np.bincount(inv, weights=ww, minlength=nodes.size)
    return float(w.sum())


def exact_level(n, lam):
    from e29_lower_tail import step
    d = np.ones(1)
    for k in range(1, n + 1): d = step(d, k, lam)
    return d


def main():
    lam = float(sys.argv[1]); nmax = int(sys.argv[2]); beam = int(sys.argv[3])
    gg = g(lam); n0 = 12
    d = exact_level(n0, lam)
    y = 3 * np.arange(d.size, dtype=np.int64) + 2
    cl2 = np.nonzero(y % 9 == 2)[0]
    order = cl2[np.argsort(d[cl2])[:beam]]
    cur = [(float(d[i]), int(y[i])) for i in order]
    # validation of the single-root evaluator against the exhaustive level
    chk = max(abs(Zroot(yy, n0, lam) / gg ** n0 - dd) for dd, yy in cur[:5])
    print(f"lambda={lam} g={gg:.5f} log g={math.log(gg):.4f}   validator: max |Zroot - exhaustive| on 5 roots = {chk:.2e}")
    print(f" exhaustive: min d_{n0} = {d.min():.5f}   class-2 min = {cur[0][0]:.5f}   (p/g)*class-2 min d_{n0 - 1} is the global min one level up)")
    print("  n   best class-2 d_n   => upper bound on min d_(n+1)   Z-bound=(that)*g^(n+1)   local rate -dln/dn   n^slope   secs")
    prev = cur[0][0]; t0 = time.time(); hist = [(n0, cur[0][0])]
    for n in range(n0 + 1, nmax + 1):
        cand = []
        for _, yy in cur:
            for t in range(3):
                y2 = yy + t * 3 ** n          # yy is known mod 3^n... lift to mod 3^(n+1)
                cand.append((Zroot(y2, n, lam) / gg ** n, y2))
        cand.sort()
        cur = cand[:beam]
        best = cur[0][0]; ub = best * lam ** -2 / gg
        hist.append((n, best))
        k = max(0, len(hist) - 9)
        slope = (math.log(hist[-1][1]) - math.log(hist[k][1])) / (math.log(hist[-1][0]) - math.log(hist[k][0]))
        print(f" {n:>2}   {best:.5f}          {ub:.5f}                     {ub * gg ** (n + 1):.5f}          {math.log(prev / best):+.4f}        {slope:+.3f}   {time.time() - t0:.0f}", flush=True)
        prev = best
    print(" thinnest root found (class 2, mod 3^%d): %d" % (nmax + 1, cur[0][1]))


if __name__ == '__main__':
    main()
