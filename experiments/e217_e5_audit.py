"""E5 audit (EDiag.lean): exact 3*sum Pfold^2 vs (2^L+1)/(2^L-1); wrong variant folded Geom(2/3)."""
from fractions import Fraction as F
def pfold(L, a): return F(1, 2**L-1) if a == 0 else F(2**(L-a), 2**L-1)
def pth(L, a, th=F(2,3)):
    z = (1-th)/(1-th**L)
    return z*th**(L-1) if a == 0 else z*th**(a-1)
bad = 0
for L in range(1, 41):
    A = 3*sum(pfold(L, a)**2 for a in range(L))
    ok = A == F(2**L+1, 2**L-1) and A >= 1 and A >= 1 - F(1, 4**(L-1))
    bad += not ok
    if L <= 6 or L in (18, 40): print(L, A, ok, float(A))
for L in (2, 6, 18):
    m = sum(pth(L, a) for a in range(L)); A = 3*sum(pth(L, a)**2 for a in range(L))
    print("Geom(2/3) fold L=%d mass=%s A2=%s (%.4f) spec-holds=%s" % (L, m, A if L < 10 else '...', float(A), A >= 1 - F(1, 4**(L-1))))
print("BAD", bad)
