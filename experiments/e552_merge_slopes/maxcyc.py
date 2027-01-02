"""Extreme R-fraction cycles in the interior graph of a box; extract one cycle with mean > T = num/den."""
import sys
from sm import *
D = int(sys.argv[1]); R2 = int(sys.argv[2]); num = int(sys.argv[3]); den = int(sys.argv[4])
df, pf = bfs(D, R2, True); db, pb = bfs(D, R2, False)
I = [s for s in df if s in db and s != Z]
Iset = set(I)
print("interior states", len(I))
edges = []
for s in I:
    for e, ep in STEPS:
        t = step(s, e, ep)
        if t is not None and t in Iset: edges.append((s, t, e, ep))
print("edges", len(edges))
# positive cycle detection for weight den*e - num (cycle mean of e > num/den)
dist = {s: 0 for s in I}; pred = {s: None for s in I}
x = None
for it in range(len(I) + 1):
    x = None
    for s, t, e, ep in edges:
        w = den * e - num
        if dist[s] + w > dist[t]:
            dist[t] = dist[s] + w; pred[t] = (s, e, ep); x = t
    if x is None: break
if x is None:
    print("no cycle with R-fraction >", num, "/", den); sys.exit()
for _ in range(len(I)): x = pred[x][0]
cyc = []; y = x
while True:
    s, e, ep = pred[y]; cyc.append((e, ep)); y = s
    if y == x: break
cyc = cyc[::-1]
P, Pp = paths(cyc)
r = P.count('R')
print("cycle length", len(cyc), "R-frac", r, "/", len(cyc), "start state", x)
print(" p :", P); print(" p':", Pp)
tr = run(cyc, x); print(" returns:", tr[-1] == x, "gaps", [t[0] for t in tr])
# entry and exit words
w_in = trace(pf, x)[::-1]; w_out = trace(pb, x)
print(" entry:", paths(w_in)); print(" exit :", paths(w_out))
