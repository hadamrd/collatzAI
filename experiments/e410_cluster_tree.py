"""e410: cluster tree of the roots of D in shell s for random pairs (I53 follow-up): actual (not worst-case) law of
near-double roots and of their leading-coefficient valuation alpha.
D(h) = sum_{i<L} 3^i (h^S_i - h^S'_i), h = 1/g, distinct first letters.  Ball B(c, 3^-l): Weierstrass degree
n = largest j minimising v3 d_j(c) + j*l (d_j Taylor coefficients at c, j <= J).  Search from l = s+1, refine balls
with n >= 2.  For each pair: delta2 = deepest l with a ball of >= 2 roots, alpha = v3 d_2 at that ball's centre,
delta3 = deepest l with >= 3 roots.  The I52 plateau weight is 3^alpha; the needed moment is E[3^alpha 1{2-cluster}].
Reports 3^a P(alpha >= a), P(delta2 >= d), P(delta3 >= d).
Usage: python e410_cluster_tree.py THETA S NSAMP [L=22] [LMAX=12] [seed]
"""
import sys, random
from math import comb
th = float(sys.argv[1]); s = int(sys.argv[2]); NS = int(sys.argv[3])
L = int(sys.argv[4]) if len(sys.argv) > 4 else 22; LM = int(sys.argv[5]) if len(sys.argv) > 5 else 12
random.seed(int(sys.argv[6]) if len(sys.argv) > 6 else 410)
P = L; MOD = 3 ** P; J = 6
def geo():
    a = 1
    while random.random() < th: a += 1
    return a
def v3(x):
    x %= MOD
    if x == 0: return P
    k = 0
    while x % 3 == 0: x //= 3; k += 1
    return k
def jets(S, Sp, c):
    out = []
    for j in range(J + 1):
        t = 0
        for i in range(L):
            if S[i] >= j: t += 3 ** i * comb(S[i], j) * pow(c, S[i] - j, MOD)
            if Sp[i] >= j: t -= 3 ** i * comb(Sp[i], j) * pow(c, Sp[i] - j, MOD)
        out.append(v3(t))
    return out
def degree(vs, l):
    m = min(v + j * l for j, v in enumerate(vs)); return max(j for j, v in enumerate(vs) if v + j * l == m)
res = []; n2 = 0
for _ in range(NS):
    w = [geo() for _ in range(L)]; wp = [geo() for _ in range(L)]
    if w[0] == wp[0] or (w[0] - wp[0]) % 2: continue
    S = [0] * L; Sp = [0] * L; a = b = 0
    for i in range(L): a += w[i]; b += wp[i]; S[i] = a; Sp[i] = b
    stack = [((-1 + 3 ** s * u) % 3 ** (s + 1), s + 1) for u in (1, 2)]
    d2 = d3 = 0; alpha = None
    while stack:
        c, l = stack.pop(); vs = jets(S, Sp, c); n = degree(vs, l)
        if n >= 2:
            if l >= d2: d2 = l; alpha = vs[2] if n == 2 else alpha
            if n >= 3: d3 = max(d3, l)
            if l < LM: stack += [(c + t * 3 ** l, l + 1) for t in range(3)]
    res.append((d2, d3, alpha if alpha is not None else -1))
N = len(res)
print(f"theta={th} shell={s} pairs (distinct first, same parity)={N} L={L} LMAX={LM}")
print(" d   P(delta2>=d)   P(delta3>=d)")
for d in range(s + 1, LM + 1): print(f" {d:2d}  {sum(r[0] >= d for r in res)/N:.3e}   {sum(r[1] >= d for r in res)/N:.3e}")
print(" a   3^a P(alpha>=a | has 2-cluster)    count")
cl = [r for r in res if r[0] > 0 and r[2] >= 0]
for a in range(0, 12):
    k = sum(r[2] >= a for r in cl)
    if k == 0: break
    print(f" {a:2d}  {3**a*k/len(cl):.4f}   {k}")
print(" E[3^alpha 1{2-cluster}] =", sum(3 ** r[2] for r in cl) / N, " (capped at alpha <= P)")
