"""e107 (queue item 25): exact-rational orbit of a pair state (al, be) under the pair dynamics
   T_{bb'}(al, be) = (al g^{b-b'}, g^b (be - g^-b + al g^-b') / 3),  admissible iff v3(be - g^-b + al g^-b') >= 1,
weight 3 p_b p_b'.  K_m(y) = sum over admissible paths; a path of length k landing at y with closeness
d(y) = min(v3(al-1), v3(be)) to the diagonal fixed point (1,0) contributes ~ weight * Q_{m-k} for m-k <= d.
Reports the total weight landing within closeness >= D of (1,0), per path length, and the best few paths.
usage: e107_pair_orbit.py g theta depth bmax"""
import sys
from fractions import Fraction as Fr
g, th, depth, bmax = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
def v3(x):
    if x == 0: return 99
    x = Fr(x); v = 0; n, d = x.numerator, x.denominator
    while n % 3 == 0: n //= 3; v += 1
    while d % 3 == 0: d //= 3; v -= 1
    return v
p = {b: (1-th)*th**(b-1) for b in range(1, bmax+1)}
G = Fr(g)
start = (1/G**2, -(G**2-1)/3/G**2)          # relation Z' = g^2 Z + (g^2-1)/3  <=>  Z - Z'/g^2 = -(g^2-1)/(3 g^2)
frontier = [(1.0, start, ())]
for k in range(1, depth+1):
    new = []
    for w, (al, be), path in frontier:
        for b in range(1, bmax+1):
            for b2 in range(1, bmax+1):
                s = be - G**(-b) + al*G**(-b2)
                if v3(s) < 1: continue
                y = (al*G**(b-b2), G**b*s/3)
                ww = w*3*p[b]*p[b2]
                if ww < 1e-7: continue
                new.append((ww, y, path+((b, b2),)))
    # merge identical states
    acc = {}
    for ww, y, path in new:
        if y in acc: acc[y] = (acc[y][0]+ww, acc[y][1])
        else: acc[y] = (ww, path)
    frontier = [(ww, y, path) for y, (ww, path) in acc.items()]
    close = {}
    for ww, (al, be), path in frontier:
        dd = min(v3(al-1), v3(be))
        close[dd] = close.get(dd, 0) + ww
    best = sorted(frontier, key=lambda t: -(min(v3(t[1][0]-1), v3(t[1][1])))*1e3 - t[0])[:2]
    tot = sum(ww for ww, _, _ in frontier)
    hist = ' '.join(f'd{dd}:{close[dd]:.3g}' for dd in sorted(close) if dd >= 1)
    print(f"k={k} states={len(frontier)} total weight={tot:.3f} | weight by closeness to (1,0): {hist}")
    for ww, (al, be), path in best:
        print(f"    closest: d={min(v3(al-1), v3(be))} w={ww:.3g} path={path} state=({al}, {be})"[:200])
    frontier = sorted(frontier, key=lambda t: -t[0])[:4000]
