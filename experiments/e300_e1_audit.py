"""e300: statement audit of LEAN BetOverlap.E1_exceptional (z^2+z+3 = 0, z = 2 mod 3; Q_n(z) -> inf on (1/2, 101/200]).

(1) E1 = 424491824 mod 3^19 satisfies x^2 + x + 3 = 0 mod 3^19; prefix relation h + 3h^3 = h^3 + 3h^4 (h = 1/E1) mod 3^N, N <= 19;
    full-word rewrite (1,2,c+1,w) ~ (3,1,c,w): centres equal mod 3^19 for random continuations (exact integers);
    wrong variants: g = 2 (relation fails), prefixes (1,2)~(3,2) (unequal total), pair (1,2,c+1)~(3,1,c+1).
(2) KE1(theta) exact (Fractions, true Pgeo, 8-letter diagonal, C = {1,2,3}) at theta = 1/2, 101/200, 0.51, and the lbE
    lower bound at 101/200 (must be > 1); wrong variant: KE1(0.51) < 1 (so the range cannot be pushed to 0.51 with
    this constant) and the bound without the pair term (27 * diag^3 < 1 for theta > 1/2).
Usage: python e300_e1_audit.py
"""
import random
from fractions import Fraction as F
M = 3**19; E1 = 424491824
print("(1) E1^2+E1+3 mod 3^19 =", (E1*E1 + E1 + 3) % M)
def rel(g, N, a=(1, 2), b=(3, 1)):
    m = 3**N; h = pow(g, -1, m)
    c = lambda w: (pow(h, w[0], m) + 3*pow(h, w[0]+w[1], m)) % m
    return (c(a) - c(b)) % m
print("    prefix relation at E1, N=3..19 all zero:", all(rel(E1 % 3**N, N) == 0 for N in range(3, 20)),
      "| wrong g=2:", rel(2, 5), "| wrong prefixes (1,2)~(3,2):", rel(E1, 19, b=(3, 2)))
def cen(g, w, m=M):
    h = pow(g, -1, m); S = 0; t = 0
    for i, a in enumerate(w): S += a; t += 3**i*pow(h, S, m)
    return t % m
random.seed(0); bad = badw = 0
for _ in range(500):
    c = random.randint(1, 6); w = [random.randint(1, 6) for _ in range(random.randint(0, 12))]
    bad += cen(E1, [1, 2, c+1] + w) != cen(E1, [3, 1, c] + w)
    badw += cen(E1, [1, 2, c+1] + w) != cen(E1, [3, 1, c+1] + w)
print(f"    full-word rewrite at E1 mod 3^19: {bad}/500 failures; wrong variant (c+1 both): {badw}/500 differ")
P = lambda t, a: 0 if a == 0 else (1-t)*t**(a-1)
def KE1(t, lb=False):
    p = (lambda a: 0 if a == 0 else F(99, 200)*F(1, 2)**(a-1)) if lb else (lambda a: P(t, a))
    return 27*(sum(p(a)**2 for a in range(8))**3 + 2*sum(p(1)*p(2)*p(c+1)*p(3)*p(1)*p(c) for c in (1, 2, 3)))
for t in (F(1, 2), F(101, 200), F(51, 100)):
    print(f"(2) KE1({float(t)}) = {float(KE1(t)):.6f}   27*diag^3 alone = {float(27*sum(P(t,a)**2 for a in range(8))**3):.6f}")
print(f"    lbE bound at 101/200: {float(KE1(None, lb=True)):.6f} (> 1 required)")
