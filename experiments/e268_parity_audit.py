"""e268: statement audit for BetParity.lean (branch parity orthogonality, l2_geometry §7.1).
Mirrors the Lean definitions exactly (BetDefs.syrg / gbrg / Qgm / Xg / offd), in exact Fractions:
  syrg 0 x = [x = 0];  syrg (n+1) x = sum_{a<L, g^a x % 3^{n+1} % 3 = 1} P a * syrg n ((g^a x % 3^{n+1}) // 3)
Checks, for g = 2 mod 3 (2, 5, 8, 11, 26), L <= 7, random rational P (not normalized, not geometric), n <= 3:
  (1) gbrg a x * gbrg b x = 0 whenever a, b differ in parity;
  (2) offd(all) = offd(even) + offd(odd) for every x, and Xg split;
  (3) Q_expansion_g (A1) still holds (sanity: the mirror is faithful to the banked theorem).
WRONG variants (must FAIL): g = 1 mod 3 (4, 7): some different-parity product is nonzero; and for g = 2 mod 3
the same-parity products are NOT all zero (the split is not trivially 0 = 0).
Usage: python e268_parity_audit.py
"""
from fractions import Fraction as F
import random
random.seed(268)

def make(g, L, P, nmax):
    S = [{0: F(1)}]
    for n in range(nmax):
        M = 3**(n+1); prev = S[-1]; cur = {}
        for x in range(M):
            s = F(0)
            for a in range(L):
                t = pow(g, a) * x % M
                if t % 3 == 1: s += P[a] * prev.get(t // 3, F(0))
            if s: cur[x] = s
        S.append(cur)
    return S

def gbrg(g, L, P, S, n, a, x):
    M = 3**(n+1); t = pow(g, a) * x % M
    return P[a] * S[n].get(t // 3, F(0)) if t % 3 == 1 else F(0)

def offd(vals):
    return sum(vals)**2 - sum(v*v for v in vals)

fails = 0; nontriv = 0
for g in (2, 5, 8, 11, 26):
    for L in (3, 6, 7):
        P = [F(random.randint(1, 9), random.randint(1, 9)) for _ in range(L)]
        S = make(g, L, P, 4)
        for n in range(4):
            M = 3**(n+1); X = F(0); Xs = F(0)
            for x in range(M):
                v = [gbrg(g, L, P, S, n, a, x) for a in range(L)]
                for a in range(L):
                    for b in range(L):
                        if a % 2 != b % 2 and v[a]*v[b] != 0: fails += 1
                        if a != b and a % 2 == b % 2 and v[a]*v[b] != 0: nontriv += 1
                ev = [v[a] for a in range(L) if a % 2 == 0]; od = [v[a] for a in range(L) if a % 2]
                if offd(v) != offd(ev) + offd(od): fails += 1
                X += offd(v); Xs += offd(ev) + offd(od)
            X *= M; Xs *= M
            Qn1 = M * sum(c*c for c in S[n+1].values()); Qn = 3**n * sum(c*c for c in S[n].values())
            if Qn1 != 3*sum(p*p for p in P)*Qn + X: fails += 1
            if X != Xs: fails += 1
print(f"(1)-(3) g = 2 mod 3: failures = {fails}  (must be 0); nonzero same-parity cross products = {nontriv} (must be > 0)")
wrong = 0
for g in (4, 7):
    L = 6; P = [F(random.randint(1, 9), 7) for _ in range(L)]; S = make(g, L, P, 3)
    for n in range(3):
        for x in range(3**(n+1)):
            v = [gbrg(g, L, P, S, n, a, x) for a in range(L)]
            wrong += sum(1 for a in range(L) for b in range(L) if a % 2 != b % 2 and v[a]*v[b] != 0)
print(f"WRONG variant g = 1 mod 3: nonzero different-parity products = {wrong} (must be > 0)")
ok = fails == 0 and nontriv > 0 and wrong > 0
print("AUDIT", "PASSED" if ok else "FAILED")
