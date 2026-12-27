"""e433: state-aware Bellman bound (wall.md 7.6 caveat (3), 7.16).  Residue model at Lucas period L for D'-jet components A:
V'(u,u') = max_t sum_{a,b} 3 P(a)P(b) [F(u+a) - F(u'+b) = t] V(u+a, u'+b), with the adversary choosing only the carry target t
per state (carries are functions of the past), states following their true residue transitions.  Residue-tied states
(u = u', exact ties and folds) are not sterile (adversarial).  lambda = growth rate of this max-linear operator.
Compared with e429's per-digit sup over states (lambda(eta=1)).  New only if lambda < 1 below theta = 0.503973 (Theorem A).
Env: COMPS=1,2,3 (component set; default 1..6), WRONG=1 (sum over targets instead of max: must give lambda = 3).
Usage: python e433_state_bellman.py THETA [ITERS]
"""
import sys
from math import comb
from collections import defaultdict
th = float(sys.argv[1]); IT = int(sys.argv[2]) if len(sys.argv) > 2 else 400
import os
A = [int(x) for x in os.environ.get('COMPS', '1,2,3,4,5,6').split(',')]
e_ = 0
while 3 ** e_ <= max(A): e_ += 1
L = 2 * 3 ** e_; WRONG = os.environ.get('WRONG') == '1'
Q = defaultdict(float); p = 1 - th
for a in range(1, 4000):
    Q[a % L] += p; p *= th
    if p < 1e-22: break
Q = list(Q.items())
FV = {r: tuple(comb(L * 50 + r, m) * (-1) ** ((L * 50 + r - m) % 2) % 3 for m in A) for r in range(L)}
trans = {}
for u in range(L):
    for up in range(L):
        groups = defaultdict(list)
        for ra, wa in Q:
            for rb, wb in Q:
                key = tuple((x - y) % 3 for x, y in zip(FV[(u + ra) % L], FV[(up + rb) % L]))
                groups[key].append(((u + ra) % L, (up + rb) % L, 3 * wa * wb))
        trans[(u, up)] = list(groups.values())
V = {st: 1.0 for st in trans}; lam = None; hist = []
for it in range(IT):
    NV = {st: (sum if WRONG else max)(sum(w * V[(x, y)] for x, y, w in g) for g in gs) for st, gs in trans.items()}
    m = max(NV.values()); hist.append(m); V = {k: v / m for k, v in NV.items()}
tied = max(V[(u, u)] for u in range(L)); untied = max(v for (u, up), v in V.items() if u != up)
print(f"A={A} mod {L} wrong={WRONG} theta={th}: A2={3*(1-th)/(1+th):.4f}  state-aware lambda = {hist[-1]:.5f} (last iters {hist[-3]:.5f} {hist[-2]:.5f})  max V tied/untied = {tied:.3f}/{untied:.3f}")
