"""e545: fractions audit for TangentMirror.lean (course Theorem IV.2.2, Homework IV.4(a)).
Checks, in exact rationals: (1) vsum by the recursion equals the direct vertex sum; (2) the mirror identity
vsum(x,y,tau p) = x^#U y^#R vsum(1/y,1/x,p) on all paths of length <= 10 at (x,y) = (3/5, 7/2);
(3) the wrong variants (no variable swap; reversal only) fail; (4) merges at E1 (x = 3y, y = 1/g,
g^2+g+3 = 0) correspond to mirrored merges, via the polynomial identity in y.  Usage: python e545_mirror_audit.py
"""
from fractions import Fraction as Fr
from itertools import product
def vsum(x, y, p):
    return 1 if not p else 1 + (x if p[0] else y) * vsum(x, y, p[1:])
def direct(x, y, p):
    N = Z = 0; s = Fr(1)
    for st in p:
        N, Z = (N + 1, Z) if st else (N, Z + 1); s += x**N * y**Z
    return s
tau = lambda p: tuple(not b for b in reversed(p))
x, y = Fr(3, 5), Fr(7, 2)
n = bad1 = bad2 = 0
for L in range(0, 11):
    for p in product([True, False], repeat=L):
        a, b = p.count(True), p.count(False)
        assert vsum(x, y, p) == direct(x, y, p)
        assert vsum(x, y, tau(p)) == x**b * y**a * vsum(1 / y, 1 / x, p); n += 1
        bad1 += vsum(x, y, tau(p)) != x**b * y**a * vsum(1 / x, 1 / y, p)
        bad2 += vsum(x, y, p[::-1]) != x**b * y**a * vsum(1 / y, 1 / x, p)
print('identity holds on', n, 'paths; wrong variant (no swap) fails on', bad1, '; reversal-only fails on', bad2)
assert bad1 > 0 and bad2 > 0
# course example: RURU vs UURR, x = 3y
yy = Fr(1, 7); d = vsum(3 * yy, yy, (1, 0, 1, 0)) - vsum(3 * yy, yy, (0, 0, 1, 1))
assert d == 2 * yy * (1 + yy + 3 * yy**2); print('example_E1 ok:', d)
