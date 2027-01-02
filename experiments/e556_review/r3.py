"""Complete Z_3 root classification of h = P_m/(y (y-1)^j) in residue class 1 mod 3 (and all classes), for the
wrong variants k = 0 (and small k at m = 3). Tree of residues a mod 3^j with f(a) = 0 mod 3^j; a branch stops when Hensel
certifies (v3 f(a) > 2 v3 f'(a)) or dies. If all branches die -> rigorous: no Z_3 root in that class."""
import sys
import sympy as sp
y = sp.symbols('y')
def Wc(u):
    T = sum(u); S = 0; d = {}
    for i, a in enumerate(u):
        S += a; d[T - S] = d.get(T - S, 0) + 3**i
    return d
def polyZ(u): return sum(c * y**e for e, c in Wc(u).items())
def v3(n):
    if n == 0: return 10**9
    k = 0
    while n % 3 == 0: n //= 3; k += 1
    return k
def pev(cs, a):
    r = 0
    for c in cs: r = r * a + c
    return r
def classify(cs, r, cap=200000, K=200):
    n = len(cs) - 1; dcs = [c * (n - i) for i, c in enumerate(cs[:-1])]
    frontier = [r] if pev(cs, r) % 3 == 0 else []
    cert = []
    for j in range(1, K):
        nf = []
        for a in frontier:
            fa = pev(cs, a); da = pev(dcs, a)
            if fa == 0 or v3(fa) > 2 * v3(da): cert.append(a); continue
            if v3(fa) >= j:
                for t in range(3):
                    b = a + t * 3**j
                    if v3(pev(cs, b)) >= j + 1: nf.append(b)
        frontier = nf
        if not frontier: return ('done', cert, j)
        if len(frontier) > cap: return ('cap', cert, j)
    return ('K', cert, K)
def pair(m, k):
    u2 = (3,) + (2,) * m + (1, 1); v2 = (1, 1) + (2,) * m + (3,)
    return (4, 1, 2) + (1,) * k + u2, (1, 5, 1) + (1,) * k + v2
for m, k in [(2, 0), (3, 0), (4, 0), (6, 0), (10, 0), (3, 1), (3, 2), (3, 3), (2, 12), (5, 1), (5, 2)]:
    U, V = pair(m, k)
    D = sp.expand(polyZ(U) - polyZ(V))
    fl = sp.factor_list(D)[1]
    big = [f for f, e in fl if sp.degree(f, y) > 1]
    assert len(big) == 1, fl
    cs = [int(c) for c in sp.Poly(big[0], y).all_coeffs()]
    res = {r: classify(cs, r) for r in (0, 1, 2)}
    print(f"m={m} k={k} deg h={len(cs)-1} other factors={[sp.factor(f) for f,e in fl if sp.degree(f,y)<=1]}",
          {r: (s, len(c), c[:1] and c[0] % 27, j) for r, (s, c, j) in res.items()})
