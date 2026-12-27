"""e429: corrected two-state bound (wall.md 7.10).  Residue model at Lucas period L for D'-jet components A, sup over carry
targets t (adversarial), states: untied (u != u' mod L) and tied (u = u').  Untied branch splits by the next state:
U_s(t) = 3 P(diff = t, next untied), E(t) = 3 P(diff = t, next tied).  Tied: x(t) = 3 P(diff = t, a != b mod L) (exit; fold mass
a = b mod L, a != b, counted with the exit), stay = A2 * eta (letters equal; eta = per-digit sterility, CONJ E').
Bellman fixed point: lambda = max_{state,t} [U_s + E r],  lambda r = x* + A2 eta r  (r = V_T/V_U).  Prints lambda(eta) and eta*
(lambda = 1).  Wrong variant: counting entry on top of the untied total (it.19 CORRECTION) must give a larger lambda.
Usage: python e429_two_state_rho.py THETA
"""
import sys
from math import comb
from collections import defaultdict
th = float(sys.argv[1]); A2 = 3 * (1 - th) / (1 + th)
def q(L):
    d = defaultdict(float); p = 1 - th
    for a in range(1, 3000):
        d[a % L] += p; p *= th
        if p < 1e-20: break
    return d
def ingredients(A):
    e = 0
    while 3 ** e <= max(A): e += 1
    L = 2 * 3 ** e; Q = list(q(L).items()); FV = {r: tuple(comb(L * 50 + r, m) * (-1) ** ((L * 50 + r - m) % 2) % 3 for m in A) for r in range(L)}
    pairs = []   # untied (U_s, E) candidates per (state, t)
    for u in range(L):
        for up in range(L):
            if u == up: continue
            dU = defaultdict(float); dE = defaultdict(float)
            for ra, wa in Q:
                fa = FV[(u + ra) % L]
                for rb, wb in Q:
                    key = tuple((x - y) % 3 for x, y in zip(fa, FV[(up + rb) % L]))
                    ((dE if (u + ra - up - rb) % L == 0 else dU))[key] += 3 * wa * wb
            for k in set(dU) | set(dE): pairs.append((dU.get(k, 0.0), dE.get(k, 0.0)))
    xs = 0.0
    for u in range(L):
        d = defaultdict(float)
        for ra, wa in Q:
            for rb, wb in Q:
                if ra == rb: continue
                d[tuple((x - y) % 3 for x, y in zip(FV[(u + ra) % L], FV[(u + rb) % L]))] += 3 * wa * wb
        xs = max(xs, max(d.values()))
    fold = 3 * (sum(w * w for _, w in Q) - sum(((1 - th) * th ** (a - 1)) ** 2 for a in range(1, 3000)))
    # prune dominated pairs
    pairs.sort(reverse=True); front = []; bestE = -1
    for us, ee in pairs:
        if ee > bestE: front.append((us, ee)); bestE = ee
    return L, front, xs + fold
def lam(front, xs, eta):
    lo, hi = max(A2 * eta, 0) + 1e-12, 10.0
    f = lambda l: max(us + ee * xs / (l - A2 * eta) for us, ee in front) - l
    for _ in range(200):
        mid = (lo + hi) / 2
        if f(mid) > 0: lo = mid
        else: hi = mid
    return hi
print(f"theta={th} A2={A2:.4f}")
for A in ([1, 2, 3], [1, 2, 3, 4], [1, 2, 3, 4, 5, 6], [1, 2, 3, 4, 5, 6, 7, 8]):
    L, front, xs = ingredients(A)
    Umax = max(us + ee for us, ee in front); Emax = max(ee for _, ee in front)
    out = [f"eta={eta}: {lam(front, xs, eta):.3f}" for eta in (0.0, 0.1, 0.3, 0.47, 1.0)]
    lo, hi = 0.0, 1.0 / A2
    for _ in range(60):
        mid = (lo + hi) / 2
        if lam(front, xs, mid) < 1: lo = mid
        else: hi = mid
    wrong = (Umax + (Umax ** 2 * 1.31 + 0) ** 0.5)  # it.19-style separate sups: lambda^2 = U lambda + U^2 B at B = 1.31, root
    wrong = (Umax + (Umax ** 2 + 4 * Umax ** 2 * 1.31) ** 0.5) / 2
    print(f" A={A} mod {L}: U_tot={Umax:.3f} E_max={Emax:.3f} x*={xs:.3f} | lambda: " + ", ".join(out) +
          f" | eta*(lambda=1) = {lo:.3f} | wrong variant (separate sups, B=1.31) = {wrong:.3f}")
