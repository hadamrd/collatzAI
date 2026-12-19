"""e203 (GC attack A): first-disagreement decomposition of the collision count, gated and ungated.

Pairs (w,w') of compositions of l into k parts colliding mod 3^n are split by the length m of their common prefix.
  Y_m  = #colliding pairs sharing the first m letters = sum_t pre(m,t) * sum_y s_{k-m,l-t}(y)^2   (exact, DP)
  X_m  = Y_m - Y_{m+1}  (first disagreement at letter m+1; X_k := 0, Y_k = N)
  Xp_m = random-model prediction: sum_t pre(m,t) sum_{b != b', b = b' mod 2} S_{k-m-1,l-t-b} S_{k-m-1,l-t-b'} / 3^(n-m-1)
  (common prefix => agree mod 3^m, same parity => agree mod 3^(m+1); the remaining n-m-1 digits random)
Gate (optional, constant G): a state (prefix length m, prefix total t) is allowed iff 3^m N(k-m, l-t) <= G N(k,l);
  a word is gated iff every prefix state is allowed. Identical-prefix term is then <= (k+1) G.
Reports F = 3^n sum c^2 / N^2 (N = ungated class size, so F_G <= F), the identical-prefix part IP = sum_m 3^m sum_v (N_v/N)^2-type,
  and E_OD = sum X / sum Xp.
usage: python e203_gcA_od.py n k l [G]      (G omitted = ungated)
       python e203_gcA_od.py --validate
"""
import sys, math
import numpy as np
from itertools import combinations


def Cb(a, b):
    if a == -1 and b == -1:
        return 1
    if b < 0 or a < 0 or b > a:
        return 0
    return math.comb(a, b)


def run(n, k, l, G=None, keep_top=False):
    assert k <= n
    N = Cb(l - 1, k - 1)
    base = n - k

    def allowed(j, lp):        # state: suffix length j, suffix total lp  <=> prefix length k-j, total l-lp
        if G is None:
            return True
        return 3 ** (k - j) * Cb(lp - 1, j - 1) <= G * N

    # inner DP; record per level j: sum_y s^2 and S = sum_y s for each lp
    cur = {0: np.zeros(3 ** base, dtype=np.int64)}
    cur[0][0] = 1 if allowed(0, 0) else 0
    sq = {0: {0: int(cur[0][0])}}
    tot = {0: {0: int(cur[0][0])}}
    for j in range(1, k + 1):
        M = 3 ** (base + j)
        xs = np.arange(M, dtype=np.int64)
        lo, hi = j, l - (k - j)
        new = {}
        for lp in range(lo, hi + 1):
            if allowed(j, lp):
                new[lp] = np.zeros(M, dtype=np.int64)
        amax = hi - (j - 1)
        for a in range(1, amax + 1):
            t = (pow(2, a, M) * xs) % M
            valid = (t % 3) == 1
            child = t[valid] // 3
            for lp in new:
                src = cur.get(lp - a)
                if src is None:
                    continue
                new[lp][valid] += src[child]
        cur = new
        sq[j] = {lp: int(np.dot(v, v)) for lp, v in cur.items()}
        tot[j] = {lp: int(v.sum()) for lp, v in cur.items()}
    top = cur.get(l)
    # prefix DP: pre[m][t] = # prefixes of length m, total t, all states m' < m allowed
    pre = [{0: 1}]
    for m in range(1, k + 1):
        d = {}
        for t0, cnt in pre[m - 1].items():
            if not allowed(k - (m - 1), l - t0):
                continue
            for a in range(1, l - t0 - (k - m) + 1):
                d[t0 + a] = d.get(t0 + a, 0) + cnt
        pre.append(d)
    Y = []
    for m in range(0, k + 1):
        j = k - m
        Y.append(sum(cnt * sq[j].get(l - t, 0) for t, cnt in pre[m].items()))
    NG = Y[k]
    X = [Y[m] - Y[m + 1] for m in range(k)]
    Xp = []
    for m in range(k):
        j = k - m
        s = 0.0
        for t, cnt in pre[m].items():
            if not allowed(j, l - t):
                continue
            S = tot[j - 1]
            byp = {0: [], 1: []}
            for b in range(1, l - t - (j - 1) + 1):
                v = S.get(l - t - b, 0)
                if v:
                    byp[b % 2].append(v)
            for par in (0, 1):
                arr = byp[par]
                sm = sum(arr); s2 = sum(v * v for v in arr)
                s += cnt * (sm * sm - s2)
        Xp.append(s / 3 ** (n - m - 1))
    # identical-prefix (Cauchy-Schwarz) lower-bound profile on the gated set: 3^m sum_v (N_v)^2 / N^2
    IP = [3 ** m * sum(cnt * tot[k - m].get(l - t, 0) ** 2 for t, cnt in pre[m].items()) / N ** 2 for m in range(k + 1)]
    F = 3 ** n * Y[0] / N ** 2
    res = dict(N=N, NG=NG, F=F, Y=Y, X=X, Xp=Xp, IP=IP)
    if keep_top:
        res["c"] = top
    return res


def brute_pairs(n, k, l):
    M = 3 ** n; inv2 = pow(2, -1, M)
    c = {}
    for cuts in combinations(range(1, l), k - 1):
        A = list(cuts) + [l]
        x = sum(pow(3, m) * pow(inv2, A[m], M) for m in range(k)) % M
        c[x] = c.get(x, 0) + 1
    return sum(v * v for v in c.values())


if __name__ == "__main__":
    if sys.argv[1] == "--validate":
        for (n, k, l) in [(3, 2, 4), (4, 3, 6), (5, 4, 8), (6, 4, 9), (6, 5, 9), (7, 5, 11), (7, 7, 13), (8, 6, 14)]:
            r = run(n, k, l)
            print(f"validate n={n} k={k} l={l}: N={r['N']} pairs DP={r['Y'][0]} brute={brute_pairs(n, k, l)}")
        sys.exit()
    n, k, l = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    G = float(sys.argv[4]) if len(sys.argv) > 4 else None
    r = run(n, k, l, G)
    N = r["N"]
    print(f"n={n} k={k} l={l} rho={l / k:.3f} N={N} N/3^n={N / 3 ** n:.3f} gate G={G} NG/N={r['NG'] / N:.4f}")
    print(f"  F_G = 3^n sum c_G^2/N^2 = {r['F']:.4f}   3^n/N = {3 ** n / N:.4f}")
    sX, sXp = sum(r["X"]), sum(r["Xp"])
    print(f"  off-diagonal pairs sumX={sX}  random-model sumXp={sXp:.1f}  E_OD = {sX / sXp if sXp else float('nan'):.4f}")
    print(f"  identical-prefix max_m 3^m sum_v (N_v/N)^2 = {max(r['IP']):.4f} at m={int(np.argmax(r['IP']))}; sum_m = {sum(r['IP']):.4f}")
    print("   m      X_m        Xp_m      X/Xp")
    for m in range(k):
        x, xp = r["X"][m], r["Xp"][m]
        print(f"  {m:2d} {x:10d} {xp:12.1f}  {x / xp if xp > 0 else float('nan'):7.3f}")


def scan(rhos, ns, G=None, kfrac=1.0):
    print(f"scan: k = round({kfrac} n), l = round(rho k), gate G={G}")
    print(" rho    n   k   l    N/3^n     F_G      3^n/N    E_OD    maxIP(m)     sumIP   NG/N")
    for rho in rhos:
        for n in ns:
            k = max(2, round(kfrac * n)); l = round(rho * k)
            g = None if G is None else (G if G > 0 else n)
            r = run(n, k, l, g)
            N = r["N"]; sX, sXp = sum(r["X"]), sum(r["Xp"])
            ip = r["IP"]; mi = int(np.argmax(ip))
            print(f"{rho:4.2f} {n:4d} {k:3d} {l:3d} {N / 3 ** n:9.3f} {r['F']:8.4f} {3 ** n / N:8.4f} {sX / sXp if sXp else float('nan'):7.3f}"
                  f" {max(ip):8.3f}({mi:2d}) {sum(ip):8.3f} {r['NG'] / N:6.3f}", flush=True)
