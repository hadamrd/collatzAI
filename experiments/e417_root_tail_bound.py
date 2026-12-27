"""e417: rigorous (paper) worst-case bound on the root-ball tail of CONJ H (wall.md 6, Lemma L).
phi'_B >= j  <=>  v3 d'_k >= j - k(s+1) for all k,  d'_k = (k+1) d_{k+1}  <=  v3 d_m >= j - (m-1)(s+1) - v3(m)  (m = k+1 >= 1).
At digit i the active components are A(i) = {m >= 1 : i < j - (m-1)(s+1) - v3(m)}; sequential conditioning gives
P(phi'_B >= j) <= prod_{i<j} cmax(A(i)),  cmax(A) = max over states/targets of P(F_A(u+a) - F_A(u'+a') = t)  (e412),
F_A(x) = (C(x,m)(-1)^(x-m) mod 3)_{m in A}, exact over residues mod 2*3^e (e = floor(log3 max A) + 1).
Tail  T(K) = sum_{j>=K} (2/3) 3^j P(phi'_B >= j) * 2 balls  bounds E[3^phi'_B ; phi'_B >= K] summed over the 2 root balls.
Compared with MC (e416 root-flat frequencies).  Components m > 9 are dropped (only weakens the condition: still a valid bound).
Usage: python e417_root_tail_bound.py THETA S [JMAX=80]
"""
import sys, math
from math import comb
from collections import defaultdict
th, s = float(sys.argv[1]), int(sys.argv[2]); JM = int(sys.argv[3]) if len(sys.argv) > 3 else 80
MMAX = 9
def v3(m):
    k = 0
    while m % 3 == 0: m //= 3; k += 1
    return k
q = {}
def qL(L):
    if L not in q:
        d = defaultdict(float); p = 1 - th
        for a in range(1, 4000):
            d[a % L] += p; p *= th
            if p < 1e-20: break
        q[L] = d
    return q[L]
cache = {}
def cmax(A):
    A = tuple(sorted(A))
    if not A: return 1.0
    if A in cache: return cache[A]
    e = 0
    while 3 ** e <= max(A): e += 1
    L = 2 * 3 ** e; Q = qL(L)
    F = lambda x: tuple(comb(x, m) * (-1) ** ((x - m) % 2) % 3 for m in A)
    FV = {r: F(L * 50 + r) for r in range(L)}
    best = 0.0
    for u in range(L):
        for up in range(L):
            d = defaultdict(float)
            for ra, wa in Q.items():
                fa = FV[(u + ra) % L]
                for rb, wb in Q.items():
                    fb = FV[(up + rb) % L]; d[tuple((x - y) % 3 for x, y in zip(fa, fb))] += wa * wb
            best = max(best, max(d.values()))
    cache[A] = best; return best
lp = []
for j in range(1, JM + 1):
    lg = 0.0
    for i in range(j):
        A = [m for m in range(1, MMAX + 1) if i < j - (m - 1) * (s + 1) - v3(m)]
        lg += math.log(cmax(A))
    lp.append(lg)
A2 = 3 * (1 - th) / (1 + th)
print(f"theta={th} s={s} A2={A2:.4f}")
print(" j   bound P(phi'_B>=j)   3^j*bound")
for j in (1, 2, 3, 4, 5, 6, 8, 10, 15, 20, 30, 50, 80):
    if j <= JM: print(f" {j:3d}  {math.exp(lp[j-1]):.3e}        {math.exp(lp[j-1] + j*math.log(3)):.3e}")
for K in (3, 5, 8, 10, 15, 20, 30):
    T = sum((4 / 3) * math.exp(lp[j - 1] + j * math.log(3)) for j in range(K, JM + 1))
    print(f" T({K}) <= {T:.3e}   (truncated at j={JM}; last term {math.exp(lp[-1] + JM*math.log(3)):.1e})")
