"""e204 (GC attack B), part 4: Shannon vs Renyi-2 for uniform-composition offset laws mod 3^n.

For the class (n, k, l): c(x) = #{compositions of l into k parts with O_k = x mod 3^n} (exact DP of e202,
memory-lean: the last level computes only total l).  Reports
  logN/3^n, F = 3^n sum (c/N)^2, IPmax = max_m IP_m (attack A's prefix lower bound on F),
  Delta  = min(n log 3, log N) - H(c/N)          (Shannon deficit, nats),
  spiky mass  nu{x : c(x)/N > e^{beta n} 3^{-n}} for beta = 0.05, 0.1,
  F_flat = 3^n sum_{non-spiky} (c/N)^2 at beta = 0.1.
usage: python e204_gcB_entropy.py rho nmin nmax [kmode]   kmode: 'n' (k = n, default) or 'min' (smallest k<=n with N>=3^n)
"""
import sys, math
import numpy as np


def class_counts_lean(n, k, l):
    base = n - k
    j0 = max(0, k - n)
    assert j0 == 0
    cur = {0: np.zeros(3 ** base, dtype=np.int64)}
    cur[0][0] = 1
    for j in range(1, k + 1):
        M = 3 ** (base + j)
        xs = np.arange(M, dtype=np.int64)
        lo, hi = j, l - (k - j)
        targets = range(lo, hi + 1) if j < k else [l]
        new = {lp: np.zeros(M, dtype=np.int64) for lp in targets}
        amax = hi - (j - 1)
        for a in range(1, amax + 1):
            t = (pow(2, a, M) * xs) % M
            valid = np.nonzero((t % 3) == 1)[0]
            child = t[valid] // 3
            del t
            for lp in targets:
                if lp - a < (j - 1) or lp - a not in cur:
                    continue
                new[lp][valid] += cur[lp - a][child]
            del valid, child
        cur = new
        del xs
    return cur[l]


def IP_max(k, l):
    N = math.comb(l - 1, k - 1); best = (1.0, 0)
    for m in range(1, k):
        s = 0
        for t in range(m, l - (k - m) + 1):
            s += math.comb(t - 1, m - 1) * math.comb(l - t - 1, k - m - 1) ** 2
        v = 3 ** m * s / N ** 2
        if v > best[0]:
            best = (v, m)
    return best


if __name__ == "__main__":
    rho = float(sys.argv[1]); nmin, nmax = int(sys.argv[2]), int(sys.argv[3])
    kmode = sys.argv[4] if len(sys.argv) > 4 else "n"
    print(f"rho={rho} kmode={kmode}")
    print(" n  k   l   log(N/3^n)    F        IPmax(m)      Delta    spiky(.05) spiky(.10)  F_flat(.10)")
    for n in range(nmin, nmax + 1):
        if kmode == "n":
            k = n; l = int(round(rho * n))
        else:
            k = None
            for kk in range(1, n + 1):
                ll = int(round(rho * kk))
                if math.comb(ll - 1, kk - 1) >= 3 ** n:
                    k, l = kk, ll; break
            if k is None:
                print(f"{n:2d}  no k<=n"); continue
        c = class_counts_lean(n, k, l).astype(np.float64)
        N = float(c.sum()); assert N == math.comb(l - 1, k - 1)
        p = c / N
        F = 3 ** n * float(np.dot(p, p))
        nz = p[p > 0]; H = float(-(nz * np.log(nz)).sum())
        Delta = min(n * math.log(3), math.log(N)) - H
        out = []
        for beta in (0.05, 0.10):
            spk = p > math.exp(beta * n) / 3 ** n
            out.append(float(p[spk].sum()))
        Ff = 3 ** n * float(np.dot(p[~spk], p[~spk]))
        ip, im = IP_max(k, l)
        print(f"{n:2d} {k:2d} {l:3d}   {math.log(N / 3 ** n):+7.3f}   {F:8.3f}   {ip:8.3f}({im:2d})   {Delta:7.4f}   {out[0]:.4f}     {out[1]:.4f}     {Ff:8.3f}", flush=True)
        del c, p
