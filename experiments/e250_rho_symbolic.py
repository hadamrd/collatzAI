"""e250: exact symbolic check of the threshold function rho(theta) = 3 s + 9 s (Hm + Hp) (the closed form used in
BetA10b, which equals the true infinite-letter rho_- of paper/bet2prime_outline.md section 5, cf. e249 ratio -> 1).
Addresses outline section 5 caveat 1 ("monotonicity of rho_- is checked only on the grid").
Method: rho - 1 = N/D with D > 0 on (0,1); Sturm sequences in exact Fractions count
  (a) the distinct roots of N in (0,1)       -> uniqueness of theta*
  (b) the distinct roots of (N'D - N D') in (0,1) -> monotonicity of rho on (0,1)
Wrong variant W1: dropping the factor 9 on w3 (rho = 3s + s(Hm+Hp)) moves the root; must NOT give 0.503973.
Sanity: bisection of the root must reproduce theta* = 0.503973; rho(1/2) = 1.010084, rho(101/200) = 0.997406."""
from fractions import Fraction as Fr

def trim(p):
    while len(p) > 1 and p[-1] == 0: p = p[:-1]
    return p
def add(p, q):
    n = max(len(p), len(q)); return trim([(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(n)])
def neg(p): return [-c for c in p]
def sub(p, q): return add(p, neg(q))
def mul(p, q):
    r = [Fr(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        if a:
            for j, b in enumerate(q): r[i + j] += a * b
    return trim(r)
def scal(c, p): return trim([c * a for a in p])
def mono(k, c=Fr(1)): return [Fr(0)] * k + [c]
def powp(p, k):
    r = [Fr(1)]
    for _ in range(k): r = mul(r, p)
    return r
def deriv(p): return trim([i * p[i] for i in range(1, len(p))]) if len(p) > 1 else [Fr(0)]
def ev(p, x):
    r = Fr(0)
    for c in reversed(p): r = r * x + c
    return r
def divmod_p(p, q):
    p = p[:]; out = [Fr(0)] * max(1, len(p) - len(q) + 1)
    while len(p) >= len(q) and any(p):
        k = len(p) - len(q); c = p[-1] / q[-1]; out[k] = c
        p = trim(sub(p, mul(mono(k, c), q)))
        if len(p) < len(q) or (len(p) == 1 and p[0] == 0): break
    return trim(out), p
def sturm_count(p, a, b):
    seq = [p, deriv(p)]
    while len(seq[-1]) > 1 or seq[-1][0] != 0:
        _, r = divmod_p(seq[-2], seq[-1])
        if len(r) == 1 and r[0] == 0: break
        seq.append(neg(r))
    def V(x):
        signs = [ev(q, x) for q in seq]; signs = [s for s in signs if s != 0]
        return sum(1 for i in range(len(signs) - 1) if (signs[i] > 0) != (signs[i + 1] > 0))
    return V(a) - V(b)

T = [Fr(0), Fr(1)]
one = [Fr(1)]
def clsN(r, al, be):
    return al % 2 == be % 2 and (al + 2 * be + (2 * r if al % 2 == 0 else r)) % 3 == 0
def rep(al): return 6 if al == 0 else al
def cpoly(r):   # Cinf(r) = (1-t)^2/(1-t^6)^2 * cpoly(r)
    p = [Fr(0)]
    for a in range(6):
        for b in range(6):
            if clsN(r, a, b): p = add(p, mono(rep(a) - 1 + rep(b) - 1))
    return p
c0, c1, c2 = cpoly(0), cpoly(1), cpoly(2)
assert c1 == c2
x = mono(6)
inner = add(mul(add(x, mul(x, x)), add(c1, c2)), scal(Fr(2), mul(powp(x, 3), c0)))
omt, opt = sub(one, T), add(one, T)
A = mul(powp(sub(one, mono(6)), 2), sub(one, mono(18)))       # (1-t^6)^2 (1-t^18)
def rho_ND(k9):
    N = mul(omt, add(scal(Fr(3), A), scal(Fr(k9), mul(powp(omt, 2), inner))))
    D = mul(opt, A)
    return N, D
def strip(p):  # remove factors (1-t), i.e. roots at t=1
    while ev(p, Fr(1)) == 0:
        p, r = divmod_p(p, sub(one, T)); assert len(r) == 1 and r[0] == 0
    return p
for k9, tag in ((9, "rho"), (1, "W1 (no factor 9)")):
    N, D = rho_ND(k9)
    F = strip(sub(N, D))                      # rho - 1 = (N - D)/D, D > 0 on (0,1)
    nroots = sturm_count(F, Fr(0), Fr(1))
    lo, hi = Fr(0), Fr(1)
    for _ in range(60):
        mid = (lo + hi) / 2
        if (ev(F, mid) > 0) == (ev(F, lo) > 0): lo = mid
        else: hi = mid
    print(f"{tag}: roots of rho-1 in (0,1): {nroots}; root ~ {float(lo):.6f}; deg {len(F)-1}")
    if k9 == 9:
        Dd = strip(sub(mul(deriv(N), D), mul(N, deriv(D))))
        print(f"  roots of rho' in (0,1): {sturm_count(Dd, Fr(0), Fr(1))}; sign of rho' at 1/2: {'-' if ev(sub(mul(deriv(N), D), mul(N, deriv(D))), Fr(1, 2)) < 0 else '+'}")
        for th in (Fr(1, 2), Fr(101, 200), Fr(3, 5)):
            print(f"  rho({float(th)}) = {float(ev(N, th) / ev(D, th)):.6f}")
        print(f"  D > 0 on (0,1): D has {sturm_count(strip(D), Fr(0), Fr(1))} roots in (0,1), D(1/2) > 0: {ev(D, Fr(1, 2)) > 0}")
