"""Referee: P-level and x-level checks for §6 (c). Usage: python3 r2.py level ms k
level = y (factor P_m) or x (factor f_m on doubled words directly)."""
import sys, math, time
import sympy as sp, mpmath as mp
from fractions import Fraction as Fr
x, y = sp.symbols('x y')
def Wc(u):
    T = sum(u); S = 0; d = {}
    for i, a in enumerate(u):
        S += a; d[T - S] = d.get(T - S, 0) + 3**i
    return d
def polyZ(u, var):
    return sum(c * var**e for e, c in Wc(u).items())
def v3(n):
    n = int(n)
    if n == 0: return 10**9
    k = 0
    while n % 3 == 0: n //= 3; k += 1
    return k
def pev(cs, a, M=None):
    r = 0
    for c in cs:
        r = r * a + int(c)
        if M: r %= M
    return r
N = 400; MOD = 3**N
def alpha_root():
    cs = [1, 2, 3, 3]; dcs = [3, 4, 3]; a = 1
    for _ in range(14): a = (a - pev(cs, a, MOD) * pow(pev(dcs, a, MOD), -1, MOD)) % MOD
    return a
ALPHA = alpha_root()
def hensel_at(cs, a):
    """exact integer test v3(f(a)) > 2 v3(f'(a)); returns (vf, vdf)."""
    n = len(cs) - 1
    dcs = [c * (n - i) for i, c in enumerate(cs[:-1])]
    return v3(pev(cs, a)), v3(pev(dcs, a))
def newton_lift(cs, a0, M):
    n = len(cs) - 1; dcs = [c * (n - i) for i, c in enumerate(cs[:-1])]
    a = a0
    for _ in range(12):
        fa = pev(cs, a, M); da = pev(dcs, a)
        vd = v3(da)
        # Newton with valuation: a - f/f' is fine 3-adically if v(f) > 2v(f'); do it in Q_3 via integer arithmetic
        u = da // 3**vd
        if fa % 3**vd: break
        a = (a - (fa // 3**vd) * pow(u, -1, M)) % M
    return a
def sqrt3adic(a, M):
    # b^2 = a, b = 2 mod 3, a = 1 mod 3
    b = 2
    for _ in range(12): b = (b - (b*b - a) * pow(2*b, -1, M)) % M
    assert (b*b - a) % M == 0 and b % 3 == 2
    return b
def degset_irreducible(P, primes):
    """rigorous irreducibility certificate by mod-p factor-degree subset-sum intersection (p not dividing lc, squarefree mod p)."""
    n = P.degree(); poss = set(range(n + 1))
    used = []
    for p in primes:
        if int(P.LC()) % p == 0: continue
        Pp = sp.Poly(P.as_expr(), P.gens[0], modulus=p)
        if sp.degree(sp.gcd(Pp, Pp.diff()), P.gens[0]) > 0: continue
        degs = [sp.degree(f, P.gens[0]) * e for f, e in Pp.factor_list()[1]]
        s = {0}
        for d in degs: s |= {t + d for t in s}
        poss &= s; used.append((p, sorted(degs)))
        if poss == {0, n}: return True, used
    return False, used
def pair(m, k, dbl):
    u2 = (3,) + (2,) * m + (1, 1); v2 = (1, 1) + (2,) * m + (3,)
    U = (4, 1, 2) + (1,) * k + u2; V = (1, 5, 1) + (1,) * k + v2
    if dbl: U = tuple(2*a for a in U); V = tuple(2*a for a in V)
    return U, V
level = sys.argv[1]; ms = [int(t) for t in sys.argv[2].split(',')]; k = int(sys.argv[3])
mp.mp.dps = 80
for m in ms:
    t0 = time.time()
    var = y if level == 'y' else x
    U, V = pair(m, k, level == 'x')
    D = sp.expand(polyZ(U, var) - polyZ(V, var))
    Dp = sp.Poly(D, var)
    fl = sp.factor_list(D)[1]
    desc = [(sp.degree(f, var), e) for f, e in fl]
    # locate real negative root (y level) or imaginary root (x level) factor by mpmath polyroots per factor
    target = None; info = []
    for f, e in fl:
        P = sp.Poly(f, var)
        if P.degree() < 2: continue
        cs = [int(c) for c in P.all_coeffs()]
        rts = mp.polyroots(cs, maxsteps=400, extraprec=600)
        if level == 'y':
            hits = [r for r in rts if abs(mp.im(r)) < mp.mpf(10)**-40 and -0.9 < mp.re(r) < -0.75]
            mod = [mp.sqrt(-mp.re(r)) for r in hits]
        else:
            hits = [r for r in rts if abs(mp.re(r)) < mp.mpf(10)**-40 and 0.86 < abs(r) < 0.9]
            mod = [abs(r) for r in hits]
        if hits:
            target = (P, cs, mod, rts)
    P, cs, mod, rts = target
    even = all(cs[i] == 0 for i in range(len(cs)) if (len(cs) - 1 - i) % 2 == 1)
    minmod_all = min(abs(r) for r in rts)
    # Hensel: y-level at a Newton lift of alpha; x-level at sqrt of that lift, = 2 mod 3
    M = 3**N
    if level == 'y':
        a0 = ALPHA % M
        a = newton_lift(cs, a0, M)
        vf, vd = hensel_at(cs, a)
        extra = f"v3(a-alpha)={v3(a - ALPHA)}, a mod 27 = {a % 27}"
        vf0, vd0 = hensel_at(cs, ALPHA % 3**60)
        extra += f"; at alpha itself: v3 h={vf0}, v3 h'={vd0}"
    else:
        # lift y-root first from h(y) = P(sqrt y)
        hc = cs[::2] if (len(cs) - 1) % 2 == 0 else None
        a = newton_lift(hc, ALPHA % M, M)
        b = sqrt3adic(a, M)
        vf, vd = hensel_at(cs, b)
        extra = f"b mod 3 = {b % 3}"
    # also check residues 2 mod 3 at x-level are not roots of trivial factors: a not 0, 1 ; b not -1
    ok = vf > 2 * vd
    irr, used = degset_irreducible(P, [5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97])
    print(f"[{level}] m={m} k={k} len={len(U)} T={sum(U)} degD={Dp.degree()} factors(deg,mult)={desc}")
    print(f"   target factor deg {P.degree()} even={even} irreducible-cert(mod p)={irr} primes={[p for p,_ in used]}")
    print(f"   roots on target: {[mp.nstr(t, 25) for t in mod]}; |s|-sqrt3/2 = {[mp.nstr(t - mp.sqrt(3)/2, 12) for t in mod]}; min |root| of factor = {mp.nstr(minmod_all, 12)}")
    print(f"   Hensel: v3(f(a))={vf}, v3(f'(a))={vd}, certified={ok}; {extra}  ({time.time()-t0:.1f}s)")
    sys.stdout.flush()
