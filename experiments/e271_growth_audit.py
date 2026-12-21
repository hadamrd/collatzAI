"""e271: statement audit for BetGrowth.lean (universal one-step growth bound).
Exact Fractions mirror of BetDefs.syrg/Qgm. Claim: for g = 2 mod 3, P >= 0, any L:
   Q_{n+1} <= 3((sum_{a<L even} P)^2 + (sum_{a<L odd} P)^2) Q_n.
Checks: (1) the inequality on g in {2,5,8,11,14,26,53,80,242}, random P >= 0 (with zeros), L in {2,3,5,8}, n <= 3;
(2) SHARPNESS: equality at g = 3^{n+1} - 1 (all phases resonant);
(3) geometric letters (P(0)=0, P(a)=(1-t)t^{a-1}) give a factor -> 3(1+t^2)/(1+t)^2 (5/3 at t=1/2).
WRONG variants (must FAIL): (i) g = 1 mod 3 (4, 7, 10, and g = 3^{n+1}+1); (ii) the diagonal factor 3 sum P^2 as an upper bound.
Usage: python e271_growth_audit.py
"""
from fractions import Fraction as F
import random
random.seed(271)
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
Q = lambda S, n: 3**n * sum(v*v for v in S[n].values())
def bound(L, P): return 3*(sum(P(a) for a in range(L) if a % 2 == 0)**2 + sum(P(a) for a in range(L) if a % 2)**2)
viol = checks = eq_ok = eq_n = w1 = w2 = 0; tight = F(0)
for g in (2, 5, 8, 11, 14, 26, 53, 80, 242):
    for L in (2, 3, 5, 8):
        tab = [F(random.randint(0, 9), random.randint(1, 9)) for _ in range(L)]
        P = lambda a, tab=tab: tab[a]
        S = make(g, L, P, 4)
        for n in range(3):
            checks += 1
            if Q(S, n+1) > bound(L, P) * Q(S, n): viol += 1
            if Q(S, n+1) > 3*sum(P(a)**2 for a in range(L)) * Q(S, n): w2 += 1
for n in range(3):
    for L in (3, 5):
        tab = [F(random.randint(1, 9), 7) for _ in range(L)]; P = lambda a, tab=tab: tab[a]
        g = 3**(n+1) - 1; S = make(g, L, P, n+1); eq_n += 1
        eq_ok += Q(S, n+1) == bound(L, P) * Q(S, n)
        for gg in (4, 7, 10, 3**(n+1) + 1):
            S1 = make(gg, L, P, n+1)
            if Q(S1, n+1) > bound(L, P) * Q(S1, n): w1 += 1
print(f"(1) checks={checks} violations={viol} (must be 0)")
print(f"(2) equality at g = 3^(n+1)-1: {eq_ok}/{eq_n} (must be all)")
for t in (F(1, 2), F(3, 5)):
    L = 40; P = lambda a: (1-t)*t**(a-1) if a >= 1 else F(0)
    print(f"(3) t={t}: factor {float(bound(L, P)):.10f}  vs 3(1+t^2)/(1+t)^2 = {float(3*(1+t*t)/(1+t)**2):.10f}")
print(f"WRONG (i) g = 1 mod 3 violations: {w1} (must be > 0);  (ii) diagonal-factor upper bound violations: {w2} (must be > 0)")
print("AUDIT", "PASSED" if viol == 0 and eq_ok == eq_n and w1 > 0 and w2 > 0 else "FAILED")
