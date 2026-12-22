"""e339: statement audit for lean/BetOverlapFam.lean (E1_exceptional_fam, Qgm_overlap_fam, KF_gt_one).

Claims checked with exact fractions:
 (1) definitions: syrg/Qgm as in BetDefs (syrg_0(x) = [x = 0], syrg_{n+1}(x) = sum_{a<L, g^a x mod 3^{n+1} = 1 mod 3}
     P(a) syrg_n((g^a x mod 3^{n+1}) / 3), Qgm = 3^n sum syrg^2).
 (2) the family block identity blk(1+j,2,c+1) = blk(3+j,1,c) at g = E1 mod 3^{n+3} for all j < 6, c < 9, all x;
     WRONG variant: the same identity at g = 2 (not a root) must fail.
 (3) the finite inequality Q_{n+3} >= KF_L * Q_n (KF with the full diagonal of the L letters, as in Qgm_overlap_fam)
     at E1, theta in {51/100, 511/1000}, n <= 3, L = 14;  WRONG variant: KF with the pair term multiplied by 1e3
     must violate it somewhere (non-vacuity of the pair term's size).
 (4) the three interval certificates 1 < KF(lbI) and the threshold: KF(Pgeo theta) < 1 at theta = 0.5125
     (so 511/1000 is close to the method's limit 0.51197 for this family; the Lean range cannot be pushed past it).
Usage: python e339_e1fam_audit.py
"""
from fractions import Fraction as F

E1 = 424491824  # root of g^2+g+3 mod 3^19, = 2 mod 3 (BetOverlap docstring)
assert (E1 * E1 + E1 + 3) % 3 ** 19 == 0 and E1 % 3 == 2


def Pgeo(th, a):
    return F(0) if a == 0 else (1 - th) * th ** (a - 1)


def syrg_table(g, L, P, n):
    tab = [{0: F(1)}]
    for m in range(n):
        M = 3 ** (m + 1); cur = {}
        prev = tab[-1]
        for x in range(M):
            s = F(0)
            for a in range(L):
                y = pow(g, a, M) * x % M
                if y % 3 == 1:
                    s += P(a) * prev.get(y // 3, F(0))
            if s: cur[x] = s
        tab.append(cur)
    return tab


def Q(tab, n):
    return 3 ** n * sum(v * v for v in tab[n].values())


def br(g, m, a, Fn, x):
    M = 3 ** (m + 1); y = pow(g, a, M) * x % M
    return Fn(y // 3) if y % 3 == 1 else F(0)


def blk(g, tab, n, a, b, c, x):
    base = lambda y: tab[n].get(y, F(0))
    f1 = lambda y: br(g, n, c, base, y)
    f2 = lambda y: br(g, n + 1, b, f1, y)
    return br(g, n + 2, a, f2, x)


def KF(P, Ld=14):
    S2 = sum(P(a) ** 2 for a in range(Ld))
    pair = sum(P(1 + j) * P(2) * P(c + 1) * P(3 + j) * P(1) * P(c) for j in range(6) for c in range(9))
    return 27 * (S2 ** 3 + 2 * pair), 27 * 2 * pair


fails = 0
# (2) block identity
for g, expect in [(E1, True), (2, False)]:
    th = F(51, 100); P = lambda a: Pgeo(th, a); L = 14
    for n in [1, 2]:
        gn = g % 3 ** (n + 3)
        tab = syrg_table(gn, L, P, n)
        bad = sum(1 for j in range(6) for c in range(9) for x in range(3 ** (n + 3))
                  if blk(gn, tab, n, 1 + j, 2, c + 1, x) != blk(gn, tab, n, 3 + j, 1, c, x))
        print(f"(2) g={'E1' if g == E1 else g} n={n}: block-identity mismatches {bad}  (expect {'0' if expect else '>0'})")
        fails += (bad != 0) if expect else (bad == 0)
# (3) finite inequality
for th in [F(51, 100), F(511, 1000)]:
    P = lambda a, th=th: Pgeo(th, a); L = 14
    K, pair = KF(P, L)
    tab = syrg_table(E1 % 3 ** 7, L, P, 6)
    for n in range(0, 4):
        tabn = syrg_table(E1 % 3 ** (n + 3), L, P, n + 3)
        lhs, rhs = K * Q(tabn, n), Q(tabn, n + 3)
        wrong = (K + 999 * pair) * Q(tabn, n)
        print(f"(3) th={th} n={n}: KF={float(K):.6f}  KF*Q_n={float(lhs):.6f} <= Q_n+3={float(rhs):.6f} {lhs <= rhs};"
              f"  wrong(pair x1000) {float(wrong):.4f} violates: {wrong > rhs}")
        fails += (lhs > rhs)
        if n == 3: fails += not (wrong > rhs)
# (4) certificates
def lbI(t0, t1):
    return lambda a: F(0) if a == 0 else (1 - t1) * t0 ** (a - 1)
for t0, t1 in [(F(1, 2), F(507, 1000)), (F(507, 1000), F(51, 100)), (F(51, 100), F(511, 1000))]:
    v = KF(lbI(t0, t1))[0]
    print(f"(4) cert [{t0},{t1}]: KF(lbI) = {float(v):.6f} > 1: {v > 1}"); fails += not (v > 1)
for t0, t1 in [(F(511, 1000), F(5125, 10000))]:
    v = KF(lbI(t0, t1))[0]; print(f"(4) WRONG cert [{t0},{t1}]: KF(lbI) = {float(v):.6f} (must be < 1): {v < 1}"); fails += not (v < 1)
v = KF(lambda a: Pgeo(F(5125, 10000), a))[0]
print(f"(4) KF(Pgeo 0.5125) = {float(v):.6f} (< 1: the method's limit is below 0.5125)"); fails += not (v < 1)
print("FAILURES", fails)
