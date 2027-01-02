"""e542: sharp form of Theorem C+ (exact Chebyshev jump instead of its linear term).
Claim (PROVED paper, sketch in paper/drafts_parity_bound.md, section C++): a base-3 tangent pair of order k with top gap 2
and span N needs J_k(2/(N-2)) < 1, where J_k(s) = T_k(1+s) - T_k(1-s) (same test polynomial as Theorem C+, whose
proof only used J_k(s) >= 2k^2 s). Hence M_3(k) >= N*(k) := min{N : J_k(2/(N-2)) < 1} (the top-gap >= 4 case is
covered by Theorem C, ~6.48k^2). Asymptotically N*(k) ~ (4/v*^2) k^2 = 4.01105 k^2, v* the root of cosh v - cos v = 1,
because T_k(1 +- s) -> cosh v, cos v with v = k sqrt(2s).
Check: mpmath 40 digits; N*(k) = 4k^2+3 for k <= 9 (consistent with the LP ceiling 4k^2+3 at k = 2..5) and exceeds it
from k = 10. Usage: python e542_cplus_sharp.py            (N*(k) table)
       python e542_cplus_sharp.py lp K N1 N2 ...  (L1 LP in a Chebyshev moment basis: feasible => no one-polynomial
         argument proves more; controls: k = 2 gives 19 with value 23/48 (exact certificate), and N below the Lean
         bound 4k^2+3 must be infeasible, which the binomial-basis LP of e536 FAILS for k >= 15)
"""
import sys
# L1 relaxation in a Chebyshev moment basis (well conditioned). Top dipole (N, N-2), parity-signed rest.
import numpy as np
from numpy.polynomial import chebyshev as C
from scipy.optimize import linprog
def feas(K, N):
    u = lambda z: (2.0*np.asarray(z, float) - (N + 1)) / (N - 1)      # [1, N] -> [-1, 1]
    V = lambda z: C.chebvander(u(z), K).T                               # (K+1) x len(z)
    sig = lambda z: (-1.0) ** (np.asarray(z) % 2)
    zx = np.arange(1, N); zy = np.arange(1, N - 2)
    top = sig([N])[0] * V([N])[:, 0] - sig([N - 2])[0] * V([N - 2])[:, 0]
    A = np.vstack([np.hstack([V(zx) * sig(zx), -V(zy) * sig(zy)]),
                   np.concatenate([np.ones(len(zx)), -np.ones(len(zy))])])
    b = np.concatenate([-top, [0.0]])
    c = np.concatenate([np.ones(len(zx)), np.zeros(len(zy))])
    r = linprog(c, A_eq=A, b_eq=b, bounds=(0, 1/3), method='highs')
    return r.status == 0 and r.fun < 0.5 - 1e-9, (r.fun if r.status == 0 else None)

if len(sys.argv) > 1 and sys.argv[1] == 'lp':
    K = int(sys.argv[2])
    for N in map(int, sys.argv[3:]):
        f, v = feas(K, N); print(K, N, 'FEASIBLE' if f else 'infeasible', v, flush=True)
    sys.exit(0)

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
