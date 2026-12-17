"""Exp 54: direct test of Wirsching's (*3) (as restated in Tavares, arXiv 2608.27617):
  g_l(k, a) >= mu * gbar_l(k)  for all units a mod 3^l, all k with |k - l| <= delta sqrt(l), all l >= l0.
g_l(k, a) = #words (a_1..a_l), a_i >= 1, sum(a_i - 1) = k, with Syrac_l(w) = a mod 3^l  (Syracuse-letter form; letters
j+1 <-> Wirsching's j).  gbar = mean over the 2*3^(l-1) units.  Exact integer DP in discrete-log coordinates:
  Syrac_n(w) = 2^-a1 (1 + 3 Syrac_{n-1}(w')):  C_n[t, s] = sum_{a>=1} h_n[t + a, s - a + 1],
  h_n[dlog(1+3y)] = C_{n-1}[y]  (y over ALL residues mod 3^(n-1); children need not be units, as in g's recursion).
Validated by brute force for l <= 5.  Usage: python e54_star3.py lmax [delta]"""
import sys, itertools, math
import numpy as np
from e48_lmin_distribution import pow_table32

def levels(lmax, delta):
    S = lmax + int(math.ceil(delta * math.sqrt(lmax))) + 1
    prev = None                                   # prev: dict residue-array form: counts over residues mod 3^(n-1), shape (3^(n-1), S+1)
    for n in range(1, lmax + 1):
        M, P = 3 ** n, 2 * 3 ** (n - 1)
        pw = pow_table32(M, P)
        dlog = np.full(M, -1, dtype=np.int64); dlog[pw] = np.arange(P)
        h = np.zeros((P, S + 1), dtype=np.int64)
        if n == 1:
            h[dlog[1], 0] = 1
        else:
            y = np.arange(3 ** (n - 1))
            np.add.at(h, dlog[(1 + 3 * y) % M], prev)
        C = np.zeros((P, S + 1), dtype=np.int64)
        for a in range(1, S + 2):
            C[:, a - 1:] += np.roll(h, -a, axis=0)[:, :S + 2 - a]
        full = np.zeros((M, S + 1), dtype=np.int64); full[pw] = C
        prev = full
        yield n, C

def brute(l, S):
    M = 3 ** l; out = {}
    for w in itertools.product(range(1, S + 2), repeat=l):
        s = sum(w) - l
        if s > S: continue
        x, e = 0, 0
        for j, a in enumerate(w):
            e += a; x = (x + pow(3, j) * pow(2, -e, M)) % M
        out[(x, s)] = out.get((x, s), 0) + 1
    return out

if __name__ == "__main__":
    lmax = int(sys.argv[1]); delta = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
    for n, C in levels(4, 1.0):
        M = 3 ** n; pw = pow_table32(M, 2 * 3 ** (n - 1)); S = C.shape[1] - 1
        b = brute(n, S)
        for t in range(len(pw)):
            for s in range(S + 1):
                assert C[t, s] == b.get((int(pw[t]), s), 0), (n, t, s)
    print("validated vs brute force, l <= 4")
    print(f"delta={delta}:  l | per-slice min g/gbar over window (k: ratio) | worst | canonical-window min ratio")
    for n, C in levels(lmax, delta):
        if n < 4: continue
        r = int(math.floor(delta * math.sqrt(n)))
        ks = [k for k in range(n - r, n + r + 1) if 0 <= k < C.shape[1]]
        ratios = {k: C[:, k].min() / C[:, k].mean() for k in ks}
        win = C[:, ks].sum(1); wr = win.min() / win.mean()
        print(f" {n:2d} | " + " ".join(f"{k}:{ratios[k]:.3f}" for k in ks) + f" | {min(ratios.values()):.4f} | {wr:.4f}", flush=True)
