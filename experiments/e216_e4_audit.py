"""E4g/E6g statement audit (EQexp.lean): exact Fractions, definitions copied literally from the Lean file.
syr L P 0 x = [x=0]; syr L P (n+1) x = sum_{a<L, 2^a x mod 3^(n+1) mod 3 = 1} P a * syr n ((2^a x mod 3^(n+1))//3)
gbr, Qm, Xc, offd exactly as in EQexp.lean."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
import sys

def make(L, P):
    @lru_cache(None)
    def syr(n, x):
        if n == 0:
            return F(1) if x == 0 else F(0)
        M = 3 ** n
        s = F(0)
        for a in range(L):
            t = pow(2, a) * x % M
            if t % 3 == 1:
                s += P(a) * syr(n - 1, t // 3)
        return s
    def gbr(n, a, x):
        M = 3 ** (n + 1); t = pow(2, a) * x % M
        return P(a) * syr(n, t // 3) if t % 3 == 1 else F(0)
    def Qm(n):
        return 3 ** n * sum(syr(n, x) ** 2 for x in range(3 ** n))
    def offd(S, v):
        return sum(v(a) for a in S) ** 2 - sum(v(a) ** 2 for a in S)
    def Xc(n):
        return 3 ** (n + 1) * sum(offd(range(L), lambda a: gbr(n, a, x)) for x in range(3 ** (n + 1)))
    return syr, gbr, Qm, Xc

def pfold(L):
    den = 2 ** L - 1
    return lambda a: F(2 ** L, den) * F(1, 2 ** L) if a == 0 else F(2 ** (L - a), den) if a < L else F(0)
pw_raw = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5, 8]
Pw = lambda a: F(pw_raw[a], 52) if a < 12 else F(0)
cases = [("Pfold6", 6, pfold(6)), ("Pfold2", 2, pfold(2)), ("Pw12", 12, Pw),
         ("unif135", 6, lambda a: F(1, 3) if a in (1, 3, 5) else F(0)),
         ("mass!=1", 4, lambda a: F(a + 1, 7) if a < 4 else F(0))]
fails = 0
for name, L, P in cases:
    syr, gbr, Qm, Xc = make(L, P)
    mass = sum(P(a) for a in range(L))
    s2 = sum(P(a) ** 2 for a in range(L))
    for n in range(0, 4):
        lhs, rhs = Qm(n + 1), 3 * s2 * Qm(n) + Xc(n)
        ok = lhs == rhs
        fails += not ok
        drop = (lhs == 3 * s2 * Qm(n))
        print(f"E4g {name} n={n}: Qm(n+1)={float(lhs):.6f} expansion_exact={ok} Xc={float(Xc(n)):.6f} dropXc_holds={drop}")
    # E6g: all one-parity S with positive weights, p = min P on S (hypotheses of the theorem) -- only for mass 1
    for n in range(0, 3):
        Q, X = Qm(n), Xc(n)
        worst = None
        for r in (0, 1):
            letters = [a for a in range(L) if a % 2 == r and P(a) > 0]
            for k in range(1, len(letters) + 1):
                for S in combinations(letters, k):
                    p = min(P(a) for a in S)
                    slack = k * Q + X / (3 * p * p) - k * k
                    if mass == 1 and slack < 0:
                        fails += 1; print("  E6g VIOLATION", name, n, S)
                    if worst is None or slack < worst[0]: worst = (slack, S)
        # wrong variants: mixed parity, no Xc term, Xc/(9p^2)
        mixed_bad = noX_bad = nine_bad = 0
        allpos = [a for a in range(L) if P(a) > 0]
        for k in range(1, len(allpos) + 1):
            for S in combinations(allpos, k):
                p = min(P(a) for a in S)
                same = len({a % 2 for a in S}) == 1
                if not same and k * Q + X / (3 * p * p) < k * k: mixed_bad += 1
                if same and k * Q < k * k: noX_bad += 1
                if same and k * Q + X / (9 * p * p) < k * k: nine_bad += 1
        print(f"  E6g {name} n={n} mass={mass}: Q={float(Q):.5f} min slack={float(worst[0]):.5f} at S={worst[1]}"
              f" | wrong variants violated: mixed-parity={mixed_bad} noXc={noX_bad} Xc/(9p^2)={nine_bad}")
print("FAILS", fails)
sys.exit(1 if fails else 0)
