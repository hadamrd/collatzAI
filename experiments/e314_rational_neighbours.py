"""e314: rational neighbours of g = 2 (orders 21 standing item): does layer growth at theta = 0.51 depend on height?
Rationals g = p/q = 2 mod 3, shell 1 (v3(g+1) = 1), with no exact collisions (adelic.md / overlap_locus 15: the only
rational collision point in this class is -1).  Their separation from collision roots weakens with height (the bound H
uses 2^A -> H(g)^A).  Compare the late excess E8 = mean_{k=8..K-1} log(lambda_k/Mbar_k) and the cumulative log-ratio
with random shell-1 residues (same code path, e283 single).  VERIFIED-numerics probe.
Usage: python e314_rational_neighbours.py data/e314_rational_single.txt  (parses e283 'single' output)
"""
import sys, re, numpy as np
txt = open(sys.argv[1]).read().split('# g=')[1:]
rows = []
for blk in txt:
    g = int(blk.split()[0]); lines = [l.split() for l in blk.splitlines()[2:] if l.strip() and len(l.split()) == 7]
    k = np.array([int(l[0]) for l in lines]); rat = np.array([float(l[5]) for l in lines]); cum = float(lines[-1][6])
    late = np.log(rat[k >= 8]).mean()
    rows.append((g, late, cum))
for g, late, cum in rows: print(f"{g:>14d}  late mean log(lambda/Mbar) (k>=8) = {late:+.5f}   cum = {cum:+.4f}")
