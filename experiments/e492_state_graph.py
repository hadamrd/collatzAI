"""e492: normalized carry state graph of order-k tangent pairs at h = -1 (paper/ideas.md I93).

State (delta, F): delta = S - S' (gap of partial sums), F = T/(3^l g^{S'}) mod z^{k+1}, g = -(1+z), T = b_u - b_v truncated.
Step (a, b): delta' = delta + a - b,  F' = (g^{-b} F + g^{delta'} - 1)/3, allowed iff F' has integer coefficients.
Start (0, 0); first step a != b, min(a,b) = 1. A finite core = reaching F = 0 with delta != 0.
Claims / checks:
  (i)  control: Dijkstra on S' gives the minimal core span; must equal M_3(k) = 8, 21, 63 (e489) within the bounds.
  (ii) cycles (nontrivial SCCs) = eventually periodic INFINITE tangent pairs; report them and the weighted spectral
       radius at theta (edge weight 3 p(a) p(b), the per-level factor of the G_k core formula).
Bounds AMAX (letters), DMAX (|delta|), FMAX (|F_j|) truncate the graph; results are relative to them.
Usage: python e492_state_graph.py K AMAX DMAX FMAX [THETA] [dij]   (dij: stop after the Dijkstra part;
  with AMAX = DMAX = NMAX and FMAX huge, the Dijkstra part is an exhaustive minimal-span search up to span NMAX)
"""
import sys, heapq
from math import comb
from collections import defaultdict

K, AMAX, DMAX, FMAX = map(int, sys.argv[1:5]); THETA = float(sys.argv[5]) if len(sys.argv) > 5 else 0.5
n1 = K + 1
def gpow(n):  # coefficients of g^n = (-1)^n (1+z)^n mod z^{K+1}, n any integer
    s = -1 if n % 2 else 1
    if n >= 0: return tuple(s * comb(n, j) for j in range(n1))
    m = -n
    return tuple(s * (-1) ** j * comb(m + j - 1, j) for j in range(n1))
def mul(A, B):
    return tuple(sum(A[i] * B[j - i] for i in range(j + 1)) for j in range(n1))
GN = {n: gpow(n) for n in range(-AMAX - 1, DMAX + 2 * AMAX + 2)}
GP = {n: tuple(x for x in GN[n]) for n in range(-DMAX - AMAX - 1, DMAX + AMAX + 2)} if False else None
for n in range(-DMAX - AMAX - 1, DMAX + AMAX + 2): GN.setdefault(n, gpow(n))
res = defaultdict(list)  # residue mod 3 of g^n - 1  ->  list of n in [-DMAX, DMAX]
for n in range(-DMAX, DMAX + 1):
    res[tuple((x - (1 if j == 0 else 0)) % 3 for j, x in enumerate(GN[n]))].append(n)

def succ(state, first=False):
    d, F = state
    for b in range(1, AMAX + 1):
        X = mul(GN[-b], F)
        key = tuple((-x) % 3 for x in X)
        for d2 in res.get(key, ()):
            a = d2 - d + b
            if not (1 <= a <= AMAX): continue
            if first and (a == b or min(a, b) != 1): continue
            G = GN[d2]
            F2 = tuple((X[j] + G[j] - (1 if j == 0 else 0)) // 3 for j in range(n1))
            if max(abs(x) for x in F2) > FMAX: continue
            yield a, b, (d2, F2)

zero = tuple([0] * n1); start = (0, zero)
# (i) Dijkstra on S' (sum of b); span of a closure = S' + max(delta, 0)
dist = {start: 0}; pq = [(0, 0, start)]; best = None; cnt = 0; edges = defaultdict(list)
while pq:
    s, _, st = heapq.heappop(pq)
    if s > dist.get(st, 1 << 60): continue
    if best is not None and s >= best[0]: break
    if s > AMAX: break  # span cap: S' <= span <= AMAX
    cnt += 1
    for a, b, nx in succ(st, first=(st == start)):
        edges[st].append((a, b, nx))
        s2 = s + b
        if nx[1] == zero and nx[0] != 0:
            sp = s2 + max(nx[0], 0)
            if best is None or sp < best[0]: best = (sp, st, a, b)
            continue
        if s2 < dist.get(nx, 1 << 60):
            dist[nx] = s2; heapq.heappush(pq, (s2, cnt, nx))
print(f"k={K} AMAX={AMAX} DMAX={DMAX} FMAX={FMAX}: min core span {best[0] if best else None} (states settled {cnt})", flush=True)
if len(sys.argv) > 6 and sys.argv[6] == 'dij':
    if best: print("  last state", best[1], "step", best[2:]); 
    sys.exit(0)

# (ii) full reachable graph (BFS), excluding expansions from F = 0 states (they restart a core), then SCCs
seen = {start}; stack = [start]; E = {}
while stack:
    st = stack.pop()
    out = [] if (st != start and st[1] == zero) else list(succ(st, first=(st == start)))
    E[st] = out
    for a, b, nx in out:
        if nx not in seen: seen.add(nx); stack.append(nx)
    if len(seen) > 3_000_000: print("graph cap hit"); break
print(f"reachable states {len(seen)}")
# Tarjan (iterative)
idx = {}; low = {}; on = set(); S = []; sccs = []; c = 0
for root in E:
    if root in idx: continue
    work = [(root, iter(E.get(root, ())))]; idx[root] = low[root] = c; c += 1; S.append(root); on.add(root)
    while work:
        v, it = work[-1]; pushed = False
        for a, b, w in it:
            if w not in E: continue
            if w not in idx:
                idx[w] = low[w] = c; c += 1; S.append(w); on.add(w); work.append((w, iter(E[w]))); pushed = True; break
            elif w in on: low[v] = min(low[v], idx[w])
        if pushed: continue
        work.pop()
        if work: low[work[-1][0]] = min(low[work[-1][0]], low[v])
        if low[v] == idx[v]:
            comp = []
            while True:
                w = S.pop(); on.discard(w); comp.append(w)
                if w == v: break
            cs = set(comp)
            if len(comp) > 1 or any(nx == v for _, _, nx in E.get(v, ())): sccs.append(cs)
p = lambda a: (1 - THETA) * THETA ** (a - 1)
print(f"nontrivial SCCs: {len(sccs)}")
for cs in sorted(sccs, key=len, reverse=True)[:8]:
    # weighted spectral radius by power iteration
    x = {v: 1.0 for v in cs}; r = 0
    for _ in range(400):
        y = defaultdict(float)
        for v in cs:
            for a, b, w in E[v]:
                if w in cs: y[w] += x[v] * 3 * p(a) * p(b)
        r = max(y.values()) if y else 0
        if r == 0: break
        x = {v: y[v] / r for v in cs}
    ex = sorted(cs, key=lambda s: abs(s[0]))[0]
    loops = [(a, b) for a, b, w in E[ex] if w in cs]
    print(f"  SCC size {len(cs)}, deltas {sorted({s[0] for s in cs})[:12]}, spectral radius(theta={THETA}) {r:.4g}, e.g. state {ex} -> steps {loops[:6]}")
