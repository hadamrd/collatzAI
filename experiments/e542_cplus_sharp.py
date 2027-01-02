"""e542: sharp form of Theorem C+ (exact Chebyshev jump instead of its linear term).
Claim (PROVED paper, sketch in paper/drafts_parity_bound.md, section C++): a base-3 tangent pair of order k with top gap 2
and span N needs J_k(2/(N-2)) < 1, where J_k(s) = T_k(1+s) - T_k(1-s) (same test polynomial as Theorem C+, whose
proof only used J_k(s) >= 2k^2 s). Hence M_3(k) >= N*(k) := min{N : J_k(2/(N-2)) < 1} (the top-gap >= 4 case is
covered by Theorem C, ~6.48k^2). Asymptotically N*(k) ~ (4/v*^2) k^2 = 4.01105 k^2, v* the root of cosh v - cos v = 1,
because T_k(1 +- s) -> cosh v, cos v with v = k sqrt(2s).
Check: mpmath 40 digits; N*(k) = 4k^2+3 for k <= 9 (consistent with the LP ceiling 4k^2+3 at k = 2..5) and exceeds it
from k = 10. Usage: python e542_cplus_sharp.py
"""
from mpmath import mp, mpf, cosh, cos, findroot, chebyt
mp.dps = 40
vs = findroot(lambda v: cosh(v) - cos(v) - 1, 1.0)
print("v* =", vs, " v*^2 =", vs**2, " 4/v*^2 =", 4/vs**2)
def J(k, N):            # exact Chebyshev jump at the stretched test, top gap 2
    s = mpf(2)/(N-2)
    return chebyt(k, 1+s) - chebyt(k, 1-s)
def Nstar(k):           # least N with J < 1  (a pair needs J < 1 - 3^-t < 1)
    N = 4*k*k + 3
    while J(k, N) >= 1: N += 1
    return N
for k in [1,2,3,4,5,6,8,10,12,15,20,30,50,100,200]:
    n = Nstar(k); print(k, n, n - (4*k*k+3), float(n/k**2))
