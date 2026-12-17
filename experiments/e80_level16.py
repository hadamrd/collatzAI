"""Exp 80: memory-lean (chunked) theta = 1/2 recursion to n = 16 (3^16 = 43M residues, ~0.75 GB).
Per level prints: S_n (L^2), H_n = mean_units sqrt(D_n) (Hellinger), Richardson n*H_n - (n-1)*H_(n-1),
min D_n, Tao's least atom c_n = min_x P(Syrac(Z/3^n) = x), and the supermultiplicativity bound
beta <= 1 + (log 2 - log min D_n) / ((n-1) log 3)   [Tao 2020 blog, Lemma 2: c_(n1+n2-1) >= c_n1 c_n2].
Usage: python e80_level16.py NMAX"""
import sys
import math
import numpy as np

NMAX = int(sys.argv[1]); AMAX = 64; CH = 1 << 22
d = None; Hp = None
for n in range(1, NMAX + 1):
    M = 3 ** n; new = np.zeros(M)
    for s in range(0, M, CH):
        y = np.arange(s, min(M, s + CH), dtype=np.int64)
        acc = np.zeros(len(y))
        for a in range(1, AMAX + 1):
            t = (pow(2, a, 3 * M) * y - 1) % (3 * M); ok = t % 3 == 0
            acc[ok] += 2.0 ** -a * (d[(t[ok] // 3) % (M // 3)] if n > 1 else 1.0)
        new[s:s + len(y)] = acc
    d = new
    tot = 0.0; s2 = 0.0; sh = 0.0; mn = math.inf; U = 2 * 3 ** (n - 1)
    for s in range(0, M, CH):
        blk = d[s:s + CH]; idx = np.arange(s, s + len(blk)); u = idx % 3 != 0
        tot += float(blk[u].sum())
    mean = tot / U
    for s in range(0, M, CH):
        blk = d[s:s + CH]; idx = np.arange(s, s + len(blk)); u = idx % 3 != 0
        Dv = blk[u] / mean
        s2 += float((Dv ** 2).sum()); sh += float(np.sqrt(Dv).sum()); mn = min(mn, float(Dv.min()))
    S = s2 / U; H = sh / U
    rich = "" if Hp is None else f" rich={n * H - (n - 1) * Hp:.6f}"
    beta = "" if n < 2 else f" beta<={1 + (math.log(2) - math.log(mn)) / ((n - 1) * math.log(3)):.4f}"
    print(f"n={n:2d} S={S:.6f} H={H:.6f}{rich} minD={mn:.6f} c_n={mn / U:.4e}{beta}", flush=True)
    Hp = H
