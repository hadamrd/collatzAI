"""e457: does the integer reverse tree of 1 hit every residue mod p (and mod p^m)?  Control: 3n-1. (duality.md section 10)
Reverse (accelerated) tree of T_d(x) = x/2, (3x+d)/2: children of y are 2y and (2y - d)/3 when that is a positive odd integer.
For 3n+1 the tree of 1 is conjecturally all of N; for 3n-1 it provably misses the other cycles' basins (5, 7, 17, ...).
Measure: the depth at which the tree (integers only) first covers all residues mod q, for primes q <= QMAX and some prime powers,
for d = +1 and d = -1.  Also the fraction of [1, X] reached (d = -1 must stay < 1).
Usage: python e457_tree_residue_coverage.py DEPTH QMAX [d-list, e.g. 1,-1]
"""
import sys
from sympy import primerange
DEPTH, QMAX = int(sys.argv[1]), int(sys.argv[2])
mods = list(primerange(5, QMAX)) + [25, 125, 625, 49, 343, 121, 169, 3125, 2401]
DS = [int(s) for s in sys.argv[3].split(",")] if len(sys.argv) > 3 else [1, -1]
for d in DS:
    level = {1}; seen = {1}; cov = {q: {1 % q} for q in mods}; done = {}
    for depth in range(1, DEPTH + 1):
        nxt = set()
        for y in level:
            for c in (2 * y, (2 * y - d) // 3 if (2 * y - d) % 3 == 0 else None):
                if c is None or c <= 0 or c in seen: continue
                if c != 2 * y and c % 2 == 0: continue      # (2y-d)/3 must be odd to be a T-odd step
                seen.add(c); nxt.add(c)
        level = nxt
        for q in mods:
            if q in done: continue
            s = cov[q]; s.update(c % q for c in nxt)
            if len(s) == q: done[q] = depth
    miss = [q for q in mods if q not in done]
    X = 10 ** 4; frac = sum(1 for n in range(1, X + 1) if n in seen) / X
    worst = max(done.values()) if done else None
    print(f"d={d:+d}: tree size {len(seen)} after depth {DEPTH}; covers all residues for {len(done)}/{len(mods)} moduli, "
          f"worst depth {worst}; uncovered moduli: {miss[:10]}; fraction of [1,1e4] reached: {frac:.3f}; contains 5,7,17? {[n in seen for n in (5, 7, 17)]}")
    print("   depth to full coverage, sample:", {q: done.get(q) for q in [5, 7, 11, 13, 101, 997, 25, 125, 625, 3125, 2401] if q in mods})
