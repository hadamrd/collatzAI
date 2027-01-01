"""e497: explicit first-return block list at E1 for the Lean port (plan paper/e1_renewal_lean_plan.md, step R5).

Claim.
  At E1 = (-1+sqrt(-11))/2 (so E1^2 = -E1 - 3), the ordered pairs (u, v) of words over letters >= 1 with
  equal length l, equal total T, u != v, W(u) = W(v) in Z[E1], and no proper prefix pair with equal total and
  equal W (first return), number exactly 2 * f_{l,E} of e496 for each (l, E = T - l) in the window
  l <= LMAX, E <= EMAX.  Here W(a.u') = E1^{T(u')} + 3 W(u'), W(empty) = 0.
  With the Lean-style interval lower weights w_b(t0,t1) = 3^l (1-t1)^{2l} t0^{2E} and the diagonal blocks
  (a, a), a <= DIAG, the certificate sum exceeds 1 on every cell of a rational cover of [1/2, THETA0].

Check.
  Exact integers in the basis (1, E1); pair counts are compared with the e496 f table (recomputed here
  by the same graded inversion, independently of e496's numpy code path). Certificate sums are exact Fractions.

Wrong variant.
  'wrong' replaces E1 by the root of x^2 + x + 5 (norm 5, not an overlap root): no blocks, the sum stays
  below 1 (only the diagonal, A_trunc < 1 for theta > 1/2).

Usage: python e497_e1_blocks.py LMAX EMAX THETA0 [wrong]      e.g.  7 6 0.55
"""
import sys
from fractions import Fraction as Fr
from itertools import product
from collections import defaultdict

LMAX, EMAX = int(sys.argv[1]), int(sys.argv[2])
THETA0 = Fr(sys.argv[3])
WRONG = len(sys.argv) > 4 and sys.argv[4] == "wrong"
NORM = 5 if WRONG else 3          # minimal polynomial x^2 + x + NORM
DIAG = 40


def mulE(p):                       # (x + y E) * E = x E + y E^2 = -NORM y + (x - y) E
    x, y = p
    return (-NORM * y, x - y)


def powE(k, cache={0: (1, 0)}):
    if k not in cache:
        cache[k] = mulE(powE(k - 1))
    return cache[k]


def W(word):
    w, t = (0, 0), 0
    for a in reversed(word):
        e = powE(t)
        w = (e[0] + 3 * w[0], e[1] + 3 * w[1])
        t += a
    return w


def words(l, E):                   # compositions: l letters >= 1 with excess E
    if l == 0:
        if E == 0:
            yield ()
        return
    for a in range(1, E + 2):
        for rest in words(l - 1, E - (a - 1)):
            yield (a,) + rest


def prefix_merged(u, v):
    for k in range(1, len(u)):
        if sum(u[:k]) == sum(v[:k]) and W(u[:k]) == W(v[:k]):
            return True
    return False


blocks = []
count = defaultdict(int)
for l in range(2, LMAX + 1):
    for E in range(0, EMAX + 1):
        cls = defaultdict(list)
        for w in words(l, E):
            cls[W(w)].append(w)
        for ws in cls.values():
            for u in ws:
                for v in ws:
                    if u != v and not prefix_merged(u, v):
                        blocks.append((u, v))
                        count[(l, E)] += 1

# independent recomputation of e496's f by graded inversion of the pair counts c_{l,E}
c = {}
for l in range(1, LMAX + 1):
    for E in range(0, EMAX + 1):
        cls = defaultdict(int)
        for w in words(l, E):
            cls[W(w)] += 1
        c[(l, E)] = sum(m * m for m in cls.values())
f = {}
for l in range(1, LMAX + 1):
    for E in range(0, EMAX + 1):
        s = c[(l, E)]
        for k in range(1, l):
            for e1 in range(0, E + 1):
                s -= f[(k, e1)] * c[(l - k, E - e1)]
        f[(l, E)] = s
mism = [(k, count[k], f[k]) for k in f if k[0] >= 2 and count[k] != f[k]]
print(f"blocks (ordered, l>=2): {len(blocks)}   mismatches vs graded-inversion f: {mism[:5]}")
print("f_1,E =", [f[(1, E)] for E in range(EMAX + 1)], " (diagonal only: must be all 1)")
# prefix-freeness among the whole list (incl. diagonal (a,a)): no block pair is a proper prefix pair of another
first_letter_eq = sum(1 for u, v in blocks if u[0] == v[0])
print("non-diagonal blocks with equal first letter:", first_letter_eq, "(0 => diagonal blocks are prefix-free vs the rest)")
maxlen = max((len(u) for u, _ in blocks), default=1)


def cert(t0, t1):
    s = sum(3 * (1 - t1) ** 2 * t0 ** (2 * (a - 1)) for a in range(1, DIAG + 1))
    for u, v in blocks:
        l, E = len(u), sum(u) - len(u)
        s += 3 ** l * (1 - t1) ** (2 * l) * t0 ** (2 * E)
    return s


# greedy rational cover of [1/2, THETA0] by cells [t0, t1] with cert > 1
t0, cells, step = Fr(1, 2), [], Fr(1, 100)
while t0 < THETA0:
    st = step
    while st > Fr(1, 10 ** 6):
        t1 = min(t0 + st, THETA0)
        if cert(t0, t1) > 1:
            break
        st /= 2
    else:
        print(f"cover FAILS at t0 = {float(t0):.6f}")
        break
    cells.append((t0, t1, cert(t0, t1)))
    t0 = t1
else:
    print(f"cover of [1/2, {THETA0}] by {len(cells)} cells, min margin {float(min(m for *_, m in cells) - 1):.3e}")
    for a, b, m in cells:
        print(f"  [{a}, {b}]  cert - 1 = {float(m - 1):.3e}")
print("pointwise cert at 1/2 + 1e-9:", float(cert(Fr(1, 2), Fr(1, 2) + Fr(1, 10 ** 9))), "max block length", maxlen)
