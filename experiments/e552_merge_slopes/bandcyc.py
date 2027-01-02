"""Search cycles with R-fraction > num/den on the ADMISSIBLE lattice graph (N1 conditions; a superset of the interior
set) restricted to a gap band [d1, d2] and |H|^2 <= R2 * 9^|d|.  Any cycle found is then tested for reachability
from (0,0) and co-reachability by bidirectional BFS in a larger box."""
import sys, math
from sm import *
d1, d2, R2, num, den = map(int, sys.argv[1:6])


def admissible(s):
    d, p, q = s
    if p % 2 or q % 2: return False
    if d == 0: return True
    h0, h1 = p // 2, q // 2
    rb, rp = h0 % 3, (h0 + 2 * h1) % 3
    bad = 2 if d > 0 else 1
    return rb != bad and rp != bad


V = []
for d in range(d1, d2 + 1):
    N = R2 * 9 ** abs(d)
    qm = int(math.isqrt(4 * N // 11 + 1)) + 1
    for q in range(-qm, qm + 1):
        # p^2 - p q + 3 q^2 <= N  ->  (p - q/2)^2 <= N - 11 q^2 / 4
        rad = N - 11 * q * q / 4
        if rad < 0: continue
        r = math.isqrt(int(rad)) + 1
        for p in range(int(q / 2) - r - 1, int(q / 2) + r + 2):
            s = (d, p, q)
            if norm(p, q) <= N and admissible(s) and s != Z: V.append(s)
Vs = set(V)
E = []
for s in V:
    for e, ep in STEPS:
        t = step(s, e, ep)
        if t is not None and t in Vs: E.append((s, t, e))
print("band", d1, d2, "R2", R2, "states", len(V), "edges", len(E))
dist = {s: 0 for s in V}; pred = {}
x = None
for it in range(len(V) + 1):
    x = None
    for s, t, e in E:
        w = den * e - num
        if dist[s] + w > dist[t]:
            dist[t] = dist[s] + w; pred[t] = (s, e); x = t
    if x is None: break
if x is None:
    print("no admissible cycle with R-fraction >", num, "/", den); sys.exit()
for _ in range(len(V)): x = pred[x][0]
cyc = []; y = x
while True:
    s, e = pred[y]; cyc.append(s); y = s
    if y == x: break
print("found cycle through", x, "length", len(cyc))
