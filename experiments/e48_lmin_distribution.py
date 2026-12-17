"""Exp 48: full distribution of Lmin_n(x) over units x mod 3^n (memory-light rewrite of e45.lmin_levels).

BRW heuristic (Lagarias-Weiss branching process): for ONE root, Lmin_n ~ eta* n + (3/(2 theta)) ln n + O(1),
eta* = 1.641794 (C(eta n, n) = 3^n), theta = 0.9393.  Question: does the MAX over roots also have rate eta*
(doubly-exponential upper tail => max = eta* n + O(log n)), or a larger rate?
Prints mean, quantiles, max, #argmax, and finite slopes.
"""
import sys
import numpy as np

def pow_table32(M, P):
    out = np.empty(P, dtype=np.int64)
    out[0] = 1
    B = 1
    while B < P:                      # doubling: out[B:2B] = out[:B] * 2^B mod M
        m = min(B, P - B)
        out[B:B + m] = (out[:m] * pow(2, B, M)) % M
        B += m
    return out

def lmin_levels(nmax):
    g_prev = pw_prev = None
    for n in range(1, nmax + 1):
        M, P = 3 ** n, 2 * 3 ** (n - 1)
        pw = pow_table32(M, P)
        dlog = np.full(M, -1, dtype=np.int32); dlog[pw] = np.arange(P, dtype=np.int32)
        g = np.full(P, 10_000, dtype=np.int32)
        if n == 1:
            g[dlog[1]] = 0
        else:
            idx = dlog[(1 + 3 * pw_prev) % M]
            del pw_prev
            np.minimum.at(g, idx, g_prev); del idx
        del dlog
        h = np.concatenate([g, g]); h += np.arange(2 * P, dtype=np.int32); del g
        suf = np.minimum.accumulate(h[::-1])[::-1]; del h
        m = suf[1:P + 1] - np.arange(P, dtype=np.int32); del suf
        g_prev, pw_prev = m, pw
        yield n, m, pw

if __name__ == "__main__":
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 15
    ETA, TH = 1.641794, 0.939277
    prev = None
    print(" n   mean   med   q99   max  #max  mean-eta*n  max-eta*n  max-2n  argmax(x mod 81, smallest |x|)")
    for n, L, pw in lmin_levels(nmax):
        mean, mx = L.mean(), int(L.max())
        q = np.quantile(L, [0.5, 0.99])
        am = np.nonzero(L == mx)[0]
        xs = pw[am]; M = 3 ** n
        sx = np.where(xs > M // 2, xs - M, xs)
        best = int(sx[np.argmin(np.abs(sx))])
        print(f"{n:2d} {mean:6.2f} {q[0]:5.0f} {q[1]:5.0f} {mx:5d} {len(am):5d} {mean-ETA*n:10.2f} {mx-ETA*n:10.2f} {mx-2*n:6d}"
              f"   {sorted(set((xs % 81).tolist()))[:6]}  {best}", flush=True)
