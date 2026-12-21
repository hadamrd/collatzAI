"""e269: statement audit for BetTwist.lean (twist lemma).
Exact Fractions mirror of BetDefs.syrg/gbrg (as in e268). Checks, for g coprime to 3 (2, 4, 5, 7, 8, 11, 26),
random rational P, L <= 7, n <= 3, letters a < L+2 and lags c <= 4. P is a total function with NONZERO values beyond L,
as in Lean (gbrg does not check a < L; the lemma also holds for such 'ghost' letters):
  sum_x gbrg_a(x) gbrg_{a+2c}(x) == P(a) P(a+2c) sum_y syrg(y) syrg(T_c y),  T_c y = (g^{2c}(3y+1) mod 3^{n+1}) // 3.
WRONG variants (must FAIL): twist with g^c instead of g^{2c} (fails for all classes); odd lag a+2c+1 with the same
formula -- wrong only for g = 2 mod 3 (for g = 1 mod 3 it is TRUE, since g^d = 1 mod 3 for all d), so counted there only.
Usage: python e269_twist_audit.py
"""
from fractions import Fraction as F
import random
random.seed(269)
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
def gbrg(g, P, S, n, a, x):
    M = 3**(n+1); t = pow(g, a) * x % M
    return P(a) * S[n].get(t // 3, F(0)) if t % 3 == 1 else F(0)
fails = checks = nonzero = w1 = w2 = 0
for g in (2, 4, 5, 7, 8, 11, 26):
    for L in (3, 5, 7):
        tab = [F(random.randint(1, 9), random.randint(1, 9)) for _ in range(L + 12)]
        P = lambda a, tab=tab: tab[a]           # total function, also beyond L (as in Lean)
        S = make(g, L, P, 4)
        for n in range(4):
            M = 3**(n+1)
            for a in range(L + 2):
                for c in range(0, 5):
                    lhs = sum(gbrg(g, P, S, n, a, x) * gbrg(g, P, S, n, a + 2*c, x) for x in range(M))
                    T = lambda y, e: pow(g, e) * (3*y + 1) % M // 3
                    rhs = P(a) * P(a+2*c) * sum(S[n].get(y, F(0)) * S[n].get(T(y, 2*c), F(0)) for y in range(3**n))
                    checks += 1; fails += lhs != rhs; nonzero += lhs != 0 and c > 0
                    rw1 = P(a) * P(a+2*c) * sum(S[n].get(y, F(0)) * S[n].get(T(y, c), F(0)) for y in range(3**n))
                    w1 += lhs != rw1
                    lo = sum(gbrg(g, P, S, n, a, x) * gbrg(g, P, S, n, a + 2*c + 1, x) for x in range(M))
                    w2 += (g % 3 == 2) and lo != P(a) * P(a+2*c+1) * sum(S[n].get(y, F(0)) * S[n].get(T(y, 2*c+1), F(0)) for y in range(3**n))
print(f"checks={checks} failures={fails} (must be 0); nonzero lag>0 cross terms={nonzero} (must be > 0)")
print(f"WRONG g^c twist: mismatches={w1} (must be > 0);  WRONG odd lag (g = 2 mod 3 only): mismatches={w2} (must be > 0)")
print("AUDIT", "PASSED" if fails == 0 and nonzero > 0 and w1 > 0 and w2 > 0 else "FAILED")
