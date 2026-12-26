"""e402d: construct pairs with Weierstrass degree N >= 4 (refutes CONJ N <= 3 if found).
Kummer analysis (wall.md 4, LOG 2026-12-26): N >= 4 needs several leading terms i with i + v3(D_i) = mu and v3(D_i) >= 1,
so D_0 = a'_1 - a_1 divisible by a high power of 3. Search: closed tied excursions of length E with prescribed
D_i = 2 * 3^(mu-i) * d_i (even: parity tie), random units d_i, random base letters; N by the power-moment formula
(e402b, cross-checked there against the Taylor version) and re-checked here by e402's Taylor version.
Usage: python e402d_construct.py [tries=20000] [seed=1]
"""
import sys, random
from collections import Counter
sys.path.insert(0, __import__('os').path.dirname(__file__))
from e402b_cluster_search import Nu
from e402_frobenius_cluster import mN
n = int(sys.argv[1]) if len(sys.argv) > 1 else 20000; random.seed(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
hist = Counter(); found = []
for _ in range(n):
    E = random.randint(3, 6); mu = random.randint(2, 4)
    D = [2 * 3 ** max(mu - i, 0) * random.choice([1, -1, 2, -2, 4, -4]) * random.choice([1, 1, 3]) for i in range(E - 1)] + [0]
    base = [random.randint(1, 15) for _ in range(E)]
    # letters of w' : a'_i = a_i + D_i - D_{i-1}
    w = base[:]; wp = [w[i] + D[i] - (D[i - 1] if i else 0) for i in range(E)]
    shift = max(0, 1 - min(wp)); 
    if shift: w = [x + shift + (shift % 2) for x in w]; wp = [w[i] + D[i] - (D[i - 1] if i else 0) for i in range(E)]
    if min(wp) < 1 or w[0] == wp[0]: continue
    S = [sum(w[:i + 1]) for i in range(E)]; Sp = [sum(wp[:i + 1]) for i in range(E)]
    m, N, c = Nu(S, Sp); hist[N] += 1
    if N >= 4 and len(found) < 5: found.append((w, wp, m, N, mN(S, Sp)))
print("N histogram:", dict(sorted(hist.items())))
for f in found: print("N>=4:", f)
