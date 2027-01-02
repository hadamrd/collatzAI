"""Exact (rational / Q(sqrt k)) branch-and-bound certificate that (*) 1 + G_u = s^d (1 + G_v) has no solution for
s = R e^{i pi p/q}, R in [R1, R2], 1 <= d < D; d >= D by the modulus bound.  Node = decisions for exponents <= t.
Pruning (exact): a rational functional w with  sup_{R in cell} L_w(Delta) + 3^-ku R2^t V[(e_w(t+.))+] +
3^-kv R2^(t+d) V[(-e_w(t+d+.))+] < 0, V evaluated at RT >= R2 (monotone in R) by verified Bellman supersolutions.
Floats only choose candidate directions.  Usage: python3 bnb_exact.py p q RT M cells R_lo R_hi"""
import sys, math
from fractions import Fraction as Fr
import numpy as np
from qfield import K
from trig import cos_k, sin_k
from method import Vexact

p, q = int(sys.argv[1]), int(sys.argv[2]); RT = Fr(sys.argv[3]); M = int(sys.argv[4]); NC = int(sys.argv[5])
RLO, RHI = Fr(sys.argv[6]), Fr(sys.argv[7])
assert RHI <= RT
N = 2 * q; phi = math.pi * p / q
Kf = K(*((2, 2) if q == 4 else (2, 3)))
NA = 720
al = np.linspace(0, 2 * math.pi, NA, endpoint=False)
W = [(Fr(round(math.cos(a) * 10**4), 10**4), Fr(round(math.sin(a) * 10**4), 10**4)) for a in al]
# float tables
ef = np.array([[float(wa) * math.cos(r * phi) + float(wb) * math.sin(r * phi) for r in range(N)] for wa, wb in W])
def Vsup_f(R, f, iters=80):
    A = f.shape[0]; V = np.zeros((A, N)); RN = R ** N
    for _ in range(iters):
        Wt = np.zeros((A, N))
        for t in range(N):
            best = np.zeros(A)
            for r in range(t + 1, t + N + 1):
                vr = V[:, r] if r < N else RN * V[:, r - N]
                best = np.maximum(best, (R ** r * f[:, r % N] + vr) / 3)
            Wt[:, t] = best
        V = Wt
    return V[:, 0]
RTf = float(RT)
VPf = np.zeros((NA, N)); VNf = np.zeros((NA, N))
for j in range(N):
    VPf[:, j] = Vsup_f(RTf, np.maximum(0.0, ef[:, (j + np.arange(N)) % N]))
    VNf[:, j] = Vsup_f(RTf, np.maximum(0.0, -ef[:, (j + np.arange(N)) % N]))
# exact caches
RTk = Kf.c(RT)
ecache, vcache = {}, {}
def e_ex(a):
    if a not in ecache:
        wa, wb = W[a]
        ecache[a] = [Kf.add(Kf.scal(wa, cos_k(Kf, p * r, q)), Kf.scal(wb, sin_k(Kf, p * r, q))) for r in range(N)]
    return ecache[a]
def V_ex(a, j, sign):
    key = (a, j, sign)
    if key not in vcache:
        e = e_ex(a); z = Kf.c(0)
        f = []
        for r in range(N):
            x = e[(j + r) % N] if sign > 0 else Kf.scal(-1, e[(j + r) % N])
            f.append(x if Kf.sign(x) > 0 else z)
        vcache[key] = Vexact(Kf, RTk, f, N)[0]
    return vcache[key]
pw = {}
def P(x, n):
    if (x, n) not in pw: pw[(x, n)] = x ** n
    return pw[(x, n)]
def exact_sup(a, terms, t, ku, kv, d, R1, R2):
    """terms: list of (coef rational, exponent r): Delta = sum coef * s^r.  Returns exact upper bound (element of K)."""
    e = e_ex(a); tot = Kf.c(0)
    for c, r in terms:
        x = Kf.scal(c, e[r % N])
        sg = Kf.sign(x)
        if sg == 0: continue
        tot = Kf.add(tot, Kf.scal(P(R2, r) if sg > 0 else P(R1, r), x))
    tot = Kf.add(tot, Kf.scal(P(R2, t) / Fr(3) ** ku, V_ex(a, t % N, +1)))
    tot = Kf.add(tot, Kf.scal(P(R2, t + d) / Fr(3) ** kv, V_ex(a, (t + d) % N, -1)))
    return tot
def float_sup(terms, t, ku, kv, d, R1, R2):
    tot = np.zeros(NA)
    r1, r2 = float(R1), float(R2)
    for c, r in terms:
        x = float(c) * ef[:, r % N]
        tot += np.where(x > 0, x * r2 ** r, x * r1 ** r)
    tot += r2 ** t / 3 ** ku * VPf[:, t % N] + r2 ** (t + d) / 3 ** kv * VNf[:, (t + d) % N]
    return tot
def cell(d, R1, R2, cap=100000):
    stack = [(0, ((Fr(1), 0), (Fr(-1), d)), 0, 0)]
    nodes = 0; exact_checks = 0
    while stack:
        t, terms, ku, kv = stack.pop(); nodes += 1
        if nodes > cap: return False, nodes, exact_checks
        fs = float_sup(terms, t, ku, kv, d, R1, R2)
        pruned = False
        for a in np.argsort(fs)[:3]:
            if fs[a] > 1e-3: break
            exact_checks += 1
            if Kf.sign(exact_sup(int(a), terms, t, ku, kv, d, R1, R2)) < 0: pruned = True; break
        if pruned: continue
        if t == M: return False, nodes, exact_checks
        t1 = t + 1
        for A in (0, 1):
            for B in (0, 1):
                nt = terms + (((Fr(1, 3 ** (ku + 1)), t1),) if A else ()) + (((Fr(-1, 3 ** (kv + 1)), t1 + d),) if B else ())
                stack.append((t1, nt, ku + A, kv + B))
    return True, nodes, exact_checks
# modulus bound for large d: min Re(1+G_u) >= 1 - V[(-cos)+] ; |s^d (1+G_v)| <= R^d * 3/(3-R)
cosr = [cos_k(Kf, p * r, q) for r in range(N)]
fneg = [Kf.scal(-1, c) if Kf.sign(c) < 0 else Kf.c(0) for c in cosr]
lo = Kf.sub(Kf.c(1), Vexact(Kf, RTk, fneg, N)[0])
D = 1
while Kf.sign(Kf.sub(lo, Kf.c(RT ** D * 3 / (3 - RT)))) <= 0: D += 1
print(f"{p}pi/{q}: d >= {D} excluded by the modulus bound at RT = {RT} (valid for all R <= RT)", flush=True)
ok_all = True
edges = [RLO + (RHI - RLO) * i / NC for i in range(NC + 1)]
for i in range(NC):
    R1, R2 = edges[i], edges[i + 1]
    line = []
    for d in range(1, D):
        ok, n, ex = cell(d, R1, R2)
        line.append(f"d{d}:{'ok' if ok else 'FAIL'}({n})")
        ok_all &= ok
    print(f"  cell [{float(R1):.5f}, {float(R2):.5f}]: " + " ".join(line), flush=True)
print("CERTIFIED" if ok_all else "NOT CERTIFIED", f"on R in [{RLO}, {RHI}]")
