"""e270: statement audit for BetPoissonElem.lean (elementary finite Poisson identity).
Exact Fractions mirror of BetDefs.syrg/Qgm and BetTwist.twist:
  Q_{n+1} = 3^{n+1} sum_{a,b<L} [a = b mod 2] P(a)P(b) C_n(lag a b),  C_n(c) = sum_{y<3^n} syrg(y) syrg(T_c y),
  lag a b = |a-b|//2,  and 3^n C_n(0) = Q_n.
g = 2 mod 3 (2, 5, 8, 11, 26, 242), L in {2,3,5,8}, random rational P (total function, nonzero beyond L), n <= 3.
Also: with the geometric weights P(a) = (1-t)t^{a-1} (a >= 1, P(0) = 0) the weight sum_{a} P(a)P(a+2c) -> (1-t)/(1+t) t^{2c}
as L grows (the Poisson radius t^2), checked as a sanity link to l2_geometry 1.
WRONG variants (must FAIL): (i) no parity indicator; (ii) g = 1 mod 3 (4, 7); (iii) lag (a+b)//2.
Usage: python e270_poisson_elem_audit.py
"""
from fractions import Fraction as F
import random
random.seed(270)
def make(g, L, P, nmax):
    S = [{0: F(1)}]
    for n in range(nmax):
        M = 3**(n+1); prev = S[-1]; cur = {}
        for x in range(M):
            s = F(0)
            for a in range(L):
                t = pow(g, a) * x % M
                if t % 3 == 1: s += P(a) * prev.get(t // 3, F(0))
            if s: cur[x] = s
        S.append(cur)
    return S
def Q(S, n): return 3**n * sum(v*v for v in S[n].values())
def C(g, S, n, c):
    M = 3**(n+1)
    return sum(S[n].get(y, F(0)) * S[n].get(pow(g, 2*c) * (3*y+1) % M // 3, F(0)) for y in range(3**n))
def rhs(g, L, P, S, n, parity=True, lagf=lambda a, b: abs(a-b)//2):
    return 3**(n+1) * sum(P(a)*P(b)*C(g, S, n, lagf(a, b)) for a in range(L) for b in range(L)
                          if (a % 2 == b % 2) or not parity)
fails = checks = 0; w = [0, 0, 0]
for g in (2, 5, 8, 11, 26, 242):
    for L in (2, 3, 5, 8):
        tab = [F(random.randint(1, 9), random.randint(1, 9)) for _ in range(L + 5)]
        P = lambda a, tab=tab: tab[a]
        S = make(g, L, P, 4)
        for n in range(3):
            checks += 2
            fails += Q(S, n+1) != rhs(g, L, P, S, n)
            fails += 3**n * C(g, S, n, 0) != Q(S, n)
            w[0] += Q(S, n+1) != rhs(g, L, P, S, n, parity=False)
            w[2] += Q(S, n+1) != rhs(g, L, P, S, n, lagf=lambda a, b: (a+b)//2)
for g in (4, 7):
    L = 5; tab = [F(random.randint(1, 9), 5) for _ in range(L)]; P = lambda a, tab=tab: tab[a]; S = make(g, L, P, 3)
    for n in range(2): w[1] += Q(S, n+1) != rhs(g, L, P, S, n)
print(f"checks={checks} failures={fails} (must be 0)")
print(f"WRONG (i) no parity: {w[0]} mismatches; (ii) g=1 mod 3: {w[1]}; (iii) lag (a+b)/2: {w[2]}  (all must be > 0)")
t = F(1, 2); Pg = lambda a: (1-t)*t**(a-1) if a >= 1 else F(0)
for c in (0, 1, 2):
    wc = sum(Pg(a)*Pg(a+2*c) for a in range(1, 60))
    print(f"  geometric weight c={c}: {float(wc):.12f}  vs (1-t)/(1+t) t^(2c) = {float((1-t)/(1+t)*t**(2*c)):.12f}")
print("AUDIT", "PASSED" if fails == 0 and min(w) > 0 else "FAILED")
