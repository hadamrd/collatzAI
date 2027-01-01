"""e496: renewal (first-return) certificate for theta_c(E1), exact in Z[E1].

Claim. Let E1 be the root = 2 mod 3 of x^2+x+3 in Z_3. For words u of length L put T = a_1+...+a_L, excess E = T - L,
and W(u) = E1^T * Y_L(u) = sum_{i<L} 3^i E1^{T - T_{i+1}} in Z[E1].
A closed pair (u, v) has equal L, equal T and W(u) = W(v): the two prefixes merge exactly in K = Q(sqrt(-11)).
Let c_{L,E} = #ordered closed pairs of length L and excess E (u = v included; c_{0,0} = 1).
Closed pairs factor uniquely into first-return ones (cut at every exact merge), so with Z = sum c X^L Y^E the first-return
series is F = 1 - 1/Z, computed exactly in the (L, E)-graded algebra. Truncating at L <= LMAX, E <= EMAX is exact
coefficientwise, because both gradings are additive under concatenation.
The pair weight is 3^L prod p(a_i) p(b_i) = X^L Y^E with X = 3(1-theta)^2 and Y = theta^2.
Certificate: S(theta) = A(theta) + sum_{L>=2} f_{L,E} X^L Y^E, where A = 3(1-theta)/(1+theta) is the full diagonal class
(f_{1,E} = 1 for every E). Then S > 1 implies Q_n(E1) -> infinity (renewal: z_n >= renewal sequence of a truncated
f with total mass > 1; Q_n >= z_n = (M^n)_00, e1_theory Prop 3.1).
Checks: f integral and >= 0; f_{1,E} = 1; f_{2,E} = 0 (G = O(x^3)); the known pair family (1+j,2,c+1)~(3+j,1,c) appears in
f_{3,.}; wrong variant (the recursion W' = E1^{T'} + 2W', i.e. base 2 instead of 3) changes the counts.
Interval certificate: on [t1, t2], X >= X(t2), Y >= Y(t1), A >= A(t2) (all monotone on (0, 1)).
Usage: python e496_e1_renewal.py LMAX EMAX [wrong]
"""
import sys, time
from fractions import Fraction as Fr
import numpy as np

LMAX = int(sys.argv[1]); EMAX = int(sys.argv[2]); WRONG = len(sys.argv) > 3
BASE = 2 if WRONG else 3
TMAX = LMAX + EMAX
# powers of E1 in basis (1, E1): E1*(x + y E1) = -3y + (x - y) E1
px = [1]; py = [0]
for _ in range(TMAX + 1):
    x, y = px[-1], py[-1]; px.append(-3 * y); py.append(x - y)
px = np.array(px, dtype=np.int64); py = np.array(py, dtype=np.int64)
LIM = 2**61

c = {(0, 0): 1}
E = np.zeros(1, np.int64); X = np.zeros(1, np.int64); Yv = np.zeros(1, np.int64); C = np.ones(1, np.int64)
t0 = time.time()
for L in range(1, LMAX + 1):
    T = (L - 1) + E                         # total of the current (suffix) words
    parts = []
    for a in range(1, EMAX + 2):
        m = E + (a - 1) <= EMAX
        if not m.any(): continue
        nx = px[T[m]] + BASE * X[m]; ny = py[T[m]] + BASE * Yv[m]
        parts.append((E[m] + a - 1, nx, ny, C[m]))
    E = np.concatenate([p[0] for p in parts]); X = np.concatenate([p[1] for p in parts])
    Yv = np.concatenate([p[2] for p in parts]); C = np.concatenate([p[3] for p in parts])
    assert np.abs(X).max() < LIM and np.abs(Yv).max() < LIM, "overflow risk"
    o = np.lexsort((Yv, X, E)); E, X, Yv, C = E[o], X[o], Yv[o], C[o]
    new = np.ones(len(E), bool)
    new[1:] = (E[1:] != E[:-1]) | (X[1:] != X[:-1]) | (Yv[1:] != Yv[:-1])
    idx = np.flatnonzero(new)
    C = np.add.reduceat(C, idx); E, X, Yv = E[idx], X[idx], Yv[idx]
    sq = np.bincount(E, weights=None, minlength=EMAX + 1) * 0
    for e in range(EMAX + 1):
        sel = C[E == e]
        c[(L, e)] = int((sel.astype(object) ** 2).sum()) if len(sel) else 0
    print(f"L={L} classes={len(E)} t={time.time()-t0:.1f}s", flush=True)

# F = 1 - 1/Z in the graded algebra: f_{L,E} = c_{L,E} - sum_{k<L} f_{k,e} c_{L-k,E-e}
f = {}
for L in range(1, LMAX + 1):
    for e in range(EMAX + 1):
        v = c.get((L, e), 0)
        for k in range(1, L):
            for e1 in range(e + 1):
                v -= f[(k, e1)] * c.get((L - k, e - e1), 0)
        f[(L, e)] = v
neg = [(k, v) for k, v in f.items() if v < 0]
print("negative f:", neg[:5]); assert not neg, "f must be >= 0"
print("f_1,E:", [f[(1, e)] for e in range(EMAX + 1)])
print("f_2,E:", [f[(2, e)] for e in range(EMAX + 1)])
for L in range(3, LMAX + 1):
    print(f"f_{L},E:", [f[(L, e)] for e in range(EMAX + 1)])

def S(th, th_hi=None):
    """lower bound of the certificate on [th, th_hi] (or at th)"""
    hi = th if th_hi is None else th_hi
    Xv = 3 * (1 - hi) ** 2; Yw = th ** 2; A = 3 * (1 - hi) / (1 + hi)
    return A + sum(v * Xv ** L * Yw ** e for (L, e), v in f.items() if L >= 2 and v)

lo, hi = Fr(1, 2), Fr(9, 10)
for _ in range(40):
    mid = (lo + hi) / 2
    if S(mid) > 1: lo = mid
    else: hi = mid
print(f"pointwise threshold of S: {float(lo):.6f}")
# interval cover of [1/2, t*] with t* a bit below the pointwise threshold
tstar = Fr(int(float(lo) * 10**4) - 1, 10**4)
a = Fr(1, 2); n = 0; ok = True
while a < tstar:
    step = Fr(1, 10**4)
    while True:
        b = min(a + step, tstar)
        if S(a, b) > 1: break
        step /= 2
        if step < Fr(1, 10**9): ok = False; break
    if not ok: break
    a = b; n += 1
print(f"interval certificate on [1/2, {float(tstar)}]: {'OK' if ok else 'FAILED at ' + str(float(a))} ({n} intervals)")
