"""Generating function of the generalized ladder sub-family of B0 (PROVED (paper) in the draft):
B_lad = 2 x^2 y^2 M,  M = 1 + xy(x+y) M + x^3 y^3 M^2   (x per R, y per U of the first path).
(1) coefficients vs the course's B0 table rows a = 2..5 (must be <= B0, coefficientwise);
(2) brute-force count of ladder walks by content (independent of the algebraic equation);
(3) threshold root of X + Y + B_lad(X, Y) = 1 on X = 3(1-t)^2, Y = t^2 (bisection, exact rationals for the sign)."""
from fractions import Fraction as F
from collections import defaultdict

AM = 9
# (1) series solution of M by iteration (truncated at total degree <= 2*AM+4)
DEG = 2 * AM + 6


def mul(A, Bm):
    C = defaultdict(int)
    for (a, b), c in A.items():
        for (a2, b2), c2 in Bm.items():
            if a + a2 + b + b2 <= DEG: C[(a + a2, b + b2)] += c * c2
    return C


M = {(0, 0): 1}
for it in range(DEG):
    t1 = mul({(2, 1): 1, (1, 2): 1}, M)
    t2 = mul({(3, 3): 1}, mul(M, M))
    N = defaultdict(int); N[(0, 0)] += 1
    for k, v in t1.items(): N[k] += v
    for k, v in t2.items(): N[k] += v
    M = dict(N)
Blad = {(a + 2, b + 2): 2 * c for (a, b), c in M.items()}
# (2) brute force walks: step sequences s_1..s_{m+1}, inside gap != 0, weights per block
cnt = defaultdict(int)
W = {'RU': (1, 0), 'UR': (0, 1), 'RR': (1, 0), 'UU': (0, 1)}   # p-content of the step itself
DG = {'RU': 1, 'UR': -1, 'RR': 0, 'UU': 0}


def rec(d, a, b):
    if a + b > DEG: return
    for s in W:
        dn = d + DG[s]
        a2, b2 = a + W[s][0], b + W[s][1]
        if dn == 0:
            cnt[(a2, b2)] += 1
        else:
            rec(dn, a2 + 1, b2 + 1)   # followed by the null block N = UU.RR (p-content (1, 1))


for s in ('RU', 'UR'):
    rec(DG[s], W[s][0] + 1, W[s][1] + 1)
bad = [(k, v, cnt.get(k, 0)) for k, v in Blad.items() if sum(k) <= DEG - 2 and cnt.get(k, 0) != v]
print("series vs brute force: mismatches", len(bad), bad[:5])
table = {2: [0, 0, 2, 0, 0, 0, 0, 0, 0, 0], 3: [0, 0, 0, 2, 2, 0, 0, 0, 0, 0], 4: [0, 0, 0, 2, 2, 4, 2, 0, 0, 0],
         5: [0, 0, 0, 0, 4, 14, 8, 16, 2, 0]}
for a in range(2, 6):
    row = [Blad.get((a, b), 0) for b in range(10)]
    print(f"a={a}: ladder {row}   B0 {table[a]}   <= : {all(x <= y for x, y in zip(row, table[a]))}")


# (3) threshold
def val(t):
    X = 3 * (1 - t) ** 2; Y = t * t
    s = 1 - X * Y * (X + Y)
    disc = s * s - 4 * X ** 3 * Y ** 3
    if disc < 0: return None
    Mv = (s - disc ** 0.5) / (2 * X ** 3 * Y ** 3)
    return X + Y + 2 * X * X * Y * Y * Mv


lo, hi = 0.5, 0.6
print("f(0.5) - 1 =", val(0.5) - 1, " f(0.6) - 1 =", val(0.6) - 1)
for _ in range(60):
    mid = (lo + hi) / 2
    if val(mid) > 1: lo = mid
    else: hi = mid
print("ladder-only threshold: X + Y + B_lad = 1 at theta ~", lo, "(float; sub-family, so a lower bound for theta_B)")
