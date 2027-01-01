"""e499: statement audit (Python side) for Lean BetRenewIneq.renewal_ineq (E1 renewal port, step R2).

Claim: with letters in [0, K), weights P, g with prefix merges, a finite prefix-free block list B,
  sum_b P(U_b) P(V_b) Cs(n - l_b) <= Cs(n),   Cs(n) = sum_x law_n(x)^2 = sum_{w,w'} P(w)P(w')[serg w = serg w'].
Checks, exact Fractions, g = Hensel root of x^2+x+3 mod 3^n:
  1. Cs via the law equals Cs via word pairs (Cs_eq).
  2. The inequality for B = diagonal (a,a) + e497 blocks with letters < K, several n.
  3. Wrong variants, which must produce violations for some parameters:
     (a) not prefix-free: B contains a block and also its one-letter extensions (double counting);
     (b) non-merging pair (equal totals, W differs) in B.
Usage: python e499_renewal_ineq_audit.py
"""
from fractions import Fraction as Fr
from itertools import product
from collections import defaultdict
import importlib.util, sys, io, contextlib


def root_E1(N):
    x = 2
    for k in range(2, N + 1):
        for c in range(3):
            y = x + c * 3 ** (k - 1)
            if (y * y + y + 3) % 3 ** k == 0:
                x = y
                break
    return x


def serg(g, n, a):
    M = 3 ** n
    if n == 0:
        return 0
    h = pow(g, -1, M)
    s, T = 0, 0
    for i in range(n):
        T += a[i]
        s += pow(3, i, M) * pow(h, T, M)
    return s % M


def law(g, n, K, P):
    d = defaultdict(Fr)
    for w in product(range(K), repeat=n):
        pw = Fr(1)
        for a in w:
            pw *= P[a]
        d[serg(g, n, w)] += pw
    return d


def Cs(g, n, K, P):
    return sum(v * v for v in law(g, n, K, P).values())


def Cs_pairs(g, n, K, P):
    ws = list(product(range(K), repeat=n))
    tot = Fr(0)
    for w in ws:
        for w2 in ws:
            if serg(g, n, w) == serg(g, n, w2):
                pw = Fr(1)
                for a in w + w2:
                    pw *= P[a]
                tot += pw
    return tot


def wt(P, u):
    r = Fr(1)
    for a in u:
        r *= P[a]
    return r


spec = importlib.util.spec_from_file_location("e497", "e497_e1_blocks.py")
sys.argv = ["e497", "5", "4", "0.501"]
with contextlib.redirect_stdout(io.StringIO()):
    e497 = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(e497)

K = 5
P = [Fr(0)] + [Fr(1, 2) * Fr(1, 2) ** (a - 1) for a in range(1, K)]   # truncated geometric, theta = 1/2
P = [Fr(0), Fr(9, 20), Fr(1, 4), Fr(3, 20), Fr(1, 20)]                  # a generic law on 1..4
blocks = [(u, v) for (u, v) in e497.blocks if max(u + v) < K]
print("e497 blocks with letters <", K, ":", len(blocks), " max length", max(len(u) for u, _ in blocks))

# 1
g3 = root_E1(3)
print("1. Cs_eq at n=3:", Cs(g3, 3, K, P) == Cs_pairs(g3, 3, K, P))

# 2
def rhs(g, n, B):
    return sum(wt(P, u) * wt(P, v) * Cs(g, n - len(u), K, P) for u, v in B if len(u) <= n)

diag = [((a,), (a,)) for a in range(1, K)]
ok = True
for n in range(1, 7):
    g = root_E1(max(n, 1))
    B = diag + [(u, v) for u, v in blocks if len(u) <= n]
    lhs_, c = rhs(g, n, B), Cs(g, n, K, P)
    ok &= lhs_ <= c
    print(f"2. n={n}: sum_b = {float(lhs_):.6f} <= Cs = {float(c):.6f}  {lhs_ <= c}   (|B| = {len(B)})")
print("2. renewal inequality holds:", ok)

# 3a: not prefix-free (diag plus all two-letter diagonal extensions (a b, a b))
viol = 0
for n in range(2, 7):
    g = root_E1(n)
    B = diag + [((a, b), (a, b)) for a in range(1, K) for b in range(1, K)]
    viol += rhs(g, n, B) > Cs(g, n, K, P)
print("3a. not prefix-free: violations at", viol, "of 5 levels (must be > 0)")

# 3b: a non-merging pair with equal totals
pair = ((1, 2), (2, 1))
viol = 0
for n in range(2, 7):
    g = root_E1(n)
    B = diag + [pair, (pair[1], pair[0])]
    viol += rhs(g, n, B) > Cs(g, n, K, P)
print("3b. non-merging pair: violations at", viol, "of 5 levels (must be > 0)")
