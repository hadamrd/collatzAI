"""e425: untied amortization (wall.md 7.7).  Lambda*_m = 3 * prod_{n<=m} 3 c*_{[1..n]} with c* the untied per-digit cost of
the D'-jet component set [1..n] (e424), against the all-state Lambda_m of e413.  m* = least m with Lambda*_m < 1: the depth/
radius ratio a fresh deep ball must reach once ties are sterile (T2).  Full-resolution limit 3 theta(1-theta)/(1+theta).
Usage: python e425_untied_amortization.py THETA NMAX
"""
import sys, math
from math import comb
from collections import defaultdict
th, NM = float(sys.argv[1]), int(sys.argv[2])
def q(L):
    d = defaultdict(float); p = 1 - th
    for a in range(1, 3000):
        d[a % L] += p; p *= th
        if p < 1e-20: break
    return d
def cost(A):
    e = 0
    while 3 ** e <= max(A): e += 1
    L = 2 * 3 ** e; Q = list(q(L).items()); FV = {r: tuple(comb(L * 50 + r, m) * (-1) ** ((L * 50 + r - m) % 2) % 3 for m in A) for r in range(L)}
    ba = bu = 0.0
    for u in range(L):
        for up in range(L):
            d = defaultdict(float)
            for ra, wa in Q:
                fa = FV[(u + ra) % L]
                for rb, wb in Q:
                    fb = FV[(up + rb) % L]; d[tuple((x - y) % 3 for x, y in zip(fa, fb))] += wa * wb
            mx = max(d.values()); ba = max(ba, mx)
            if u != up: bu = max(bu, mx)
    return L, ba, bu
la = lu = math.log(3); ms_a = ms_u = None
print(f"theta={th}: full-resolution untied limit 3*pi1 = {3*th*(1-th)/(1+th):.4f}")
for n in range(1, NM + 1):
    L, ca, cu = cost(list(range(1, n + 1)))
    la += math.log(3 * ca); lu += math.log(3 * cu)
    if ms_u is None and lu < 0: ms_u = n
    if ms_a is None and la < 0: ms_a = n
    print(f" n={n:2d} (mod {L}): 3c={3*ca:.4f} 3c*={3*cu:.4f}   log Lambda_m all={la:+.3f} untied={lu:+.3f}")
print(f" m* untied = {ms_u}   m* all-state = {ms_a if ms_a else '> '+str(NM)}")
