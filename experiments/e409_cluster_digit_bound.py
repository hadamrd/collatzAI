"""e409: per-digit worst-case cost of near-multiple-root clusters (CONJ B' of I52, counting route, I53).
Digit i of the Taylor coefficient d_m(c) = sum_i 3^i [C(S_i,m) c^(S_i-m) - C(S'_i,m) c^(S'_i-m)] receives the new
letter pair (a, b) at position i through C(S,m)(-1)^(S-m) mod 3 (c = -1 mod 3), plus a carry fixed by the past.
P_j := max over states (S_{i-1}, S'_{i-1} mod L) and targets t in (Z/3)^j of
       P_{a,b}( C(u+a,m)(-1)^(u+a-m) - C(u'+b,m)(-1)^(u'+b-m) = t_m mod 3,  m < j ),   L = 2*3^e > j-1 (Lucas period).
Heuristic bound (INFERENCE; needs the conditional-independence step to be proved):
  E #(k-clusters of tightness delta in a shell)  <~  3^delta * prod_{j=1..k} P_j^delta,
and the contribution 3^((k-2)delta) is summable iff rho_k := 3^(k-1) prod_{j<=k} P_j < 1.
Usage: python e409_cluster_digit_bound.py THETA JMAX
"""
import sys
from math import comb
from collections import defaultdict
th = float(sys.argv[1]); JM = int(sys.argv[2]); AM = 400
p = [(1 - th) * th ** (a - 1) for a in range(1, AM + 1)]
def f(S, m): return comb(S, m) * (-1) ** ((S - m) % 2) % 3 if S >= m else 0
print(f"theta={th}  sum p^2={sum(x*x for x in p):.5f}  A2/3={(1-th)/(1+th):.5f}")
P = []; rho = 1.0
for j in range(1, JM + 1):
    e = 0
    while 3 ** e <= j - 1: e += 1
    L = 2 * 3 ** e
    # residue distribution of letters mod L
    q = defaultdict(float)
    for a, w in enumerate(p, 1): q[a % L] += w
    best = 0.0; arg = None
    for u in range(L):
        # vector of the a-side for each letter residue, pushed to large S to keep binomials honest
        va = {r: tuple(f(L * 30 + u + r, m) for m in range(j)) for r in range(L)}
        for up in range(L):
            vb = {r: tuple(f(L * 30 + up + r, m) for m in range(j)) for r in range(L)}
            dist = defaultdict(float)
            for ra, wa in q.items():
                for rb, wb in q.items():
                    dist[tuple((x - y) % 3 for x, y in zip(va[ra], vb[rb]))] += wa * wb
            t, mx = max(dist.items(), key=lambda kv: kv[1])
            if mx > best: best, arg = mx, (u, up, t)
    P.append(best); rho = 3 * rho * best if j > 1 else best
    print(f" j={j} period L={L}: P_j = {best:.5f} (3P_j = {3*best:.4f}; worst state u,u',target = {arg})   rho_j = 3^(j-1) prod P = {rho:.4f}")
