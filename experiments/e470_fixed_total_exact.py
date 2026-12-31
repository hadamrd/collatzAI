"""e470: independent exact fixed-total atoms A(n,s,R) = 2*3^(n-1) * #{words: n letters >= 1, total s, Syrac_n = R mod 3^n} / C(s-1,n-1)
by a DP over (total, residue mod 3^n), letters applied with El Jaouhari's recursion X <- 2^{-a}(3X+1) (reversed-letter law, same
distribution of words at fixed shape). Control for e466 (integer enumeration): must agree exactly wherever 2^s R <= Y 3^n.
Usage: python e470_fixed_total_exact.py n smin smax"""
import sys, json, math
import numpy as np
n, smin, smax = map(int, sys.argv[1:4]); N = 3 ** n; RS = (5, 7, 11, 13, 17, 23)
inv2 = pow(2, -1, N)
# cnt[s] : array over residues of #words of current length with total s
cnt = {0: np.zeros(N, dtype=object)}; cnt[0][0] = 1
for k in range(n):
    new = {}
    for s, arr in cnt.items():
        nz = np.nonzero(arr)[0]
        for a in range(1, smax - s - (n - k - 1) + 1):
            m = pow(inv2, a, N); tgt = new.setdefault(s + a, np.zeros(N, dtype=object))
            for x in nz: tgt[(m * (3 * x + 1)) % N] += arr[x]
    cnt = new
H = {R: json.load(open("data/e466_hist_Y27.json"))[str(R)] for R in RS}
for s in range(smin, smax + 1):
    if s not in cnt: continue
    tot = math.comb(s - 1, n - 1); row = []
    for R in RS:
        a_dp = cnt[s][R % N] * 2 * 3 ** (n - 1) / tot
        valid = 2 ** s * R <= 2 ** 27 * 3 ** n
        a_en = H[R].get(f"{n},{s}", 0) * 2 * 3 ** (n - 1) / tot
        row.append(f"R={R}: dp {a_dp:.4f} enum {a_en:.4f}{'' if valid else ' (invalid)'}")
    print(f"n={n} s={s} (mu={s/n:.2f}): " + " | ".join(row))
