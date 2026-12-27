"""e414: fixed-word envelope test (Lemma H candidate, wall.md 5.4 / I57).
For a fixed pair (S, S') (partial sums, distinct first letters) D(h) = sum_i 3^i (h^S_i - h^S'_i), h = 1/g.
Cluster tree of D' (in h): start from the 2 residue balls of shell s (radius 3^-(s+1)); split a ball into 3 children while
D' has Weierstrass degree >= 2 on it.  Leaf b (degree <= 1, radius 3^-l, Gauss valuation phi'_b):  E_H = sum_b 3^(phi'_b - l + s + 1).
Candidate (theta-free):  sup_r X_r(pair) <= C * E_H(pair),  X_r = e224/e406 charged-coset profile.
Wrong variant that must fail: E_0 = 3^(phi_B) of D on the residue balls only (the refuted envelope of e404c/e406).
Usage: python e414_fixed_word_envelope.py THETA S NMC RMAX [seed]
"""
import sys, random
from math import comb
th = float(sys.argv[1]); s = int(sys.argv[2]); NMC = int(sys.argv[3]); R = int(sys.argv[4])
random.seed(int(sys.argv[5]) if len(sys.argv) > 5 else 1)
P = 3 * R + 12; MOD = 3 ** P; LMAX = R + 6; J = 10
def v3(x, cap=P):
    x %= MOD
    if x == 0: return cap
    k = 0
    while x % 3 == 0: x //= 3; k += 1
    return k
def vl(x, cap):
    k = 0
    while k < cap and x % 3 == 0: x //= 3; k += 1
    return k
def Dg(S, Sp, g, M):
    gi = pow(g, -1, M); return sum(3 ** i * (pow(gi, a, M) - pow(gi, b, M)) for i, (a, b) in enumerate(zip(S, Sp))) % M
def charged(S, Sp, g0, r):
    M = 3 ** (2 * r)
    if Dg(S, Sp, g0, 3 ** r) != 0: return False
    g1 = g0 * (1 + 3 ** (r - 1)); return (Dg(S, Sp, g1, M) - Dg(S, Sp, g0, M)) % (3 ** (2 * r - 1)) == 0
def profile(S, Sp):
    prof = {}; cand = [g for g in range(3 ** (s + 1)) if g % 3 == 2 and vl(g + 1, s + 1) == s]
    for r in range(s + 2, R + 1):
        reps = [c + 3 ** (r - 2) * t for c in cand for t in range(3)] if r > s + 2 else cand
        reps = [g % 3 ** (r - 1) for g in reps]; nc = 2 * 3 ** (r - 2 - s)
        prof[r] = 3 ** r * sum(charged(S, Sp, g, r) for g in reps) / nc
        cand = [g for g in reps if Dg(S, Sp, g, 3 ** (r - 1)) == 0]
    return prof
def jet(S, Sp, c):   # v3 of Taylor coefficients d_j of D at h = c
    return [v3(sum(3 ** i * (comb(a, j) * pow(c, a - j, MOD) * (a >= j) - comb(b, j) * pow(c, b - j, MOD) * (b >= j))
                   for i, (a, b) in enumerate(zip(S, Sp)))) for j in range(J + 1)]
def gauss(vs, l):
    m = min(v + j * l for j, v in enumerate(vs)); return m, max(j for j, v in enumerate(vs) if v + j * l == m)
def envelope(S, Sp):
    EH = 0.0; E0 = 0.0; trunc = 0
    stack = [(c, s + 1) for c in range(3 ** (s + 1)) if c % 3 == 2 and vl(c + 1, s + 1) == s]
    for c, l in stack: E0 += 3.0 ** gauss(jet(S, Sp, c), l)[0]
    while stack:
        c, l = stack.pop(); vs = jet(S, Sp, c)
        vd = [vs[k + 1] + vl(k + 1, 99) for k in range(J)]      # v3 of d'_k = (k+1) d_{k+1}
        ph, deg = gauss(vd, l)
        if deg >= 2 and l < LMAX: stack += [(c + t * 3 ** l, l + 1) for t in range(3)]
        else:
            trunc += deg >= 2; EH += 3.0 ** (ph - l + s + 1)
    return EH, E0, trunc
def word():
    w = []
    while len(w) < 3 * R + 14:
        a = 1
        while random.random() < th: a += 1
        w.append(a)
    return w
acc = lambda w: [sum(w[:i + 1]) for i in range(len(w))]
cases = [("reviewer", [7,2,5,4,3,1,6,1,1,2,1], [1,4,7,9,9,2,5,7,4,6,2]),     # forced near-triple clusters (rev3/build.py, g0=2)
         ("build11", [1,4,7,9,3,2,5,5,5,2,2], [7,2,5,4,9,1,2,1,1,6,1]),
         ("build13", [1,4,7,9,3,2,5,5,5,2,3,1,5], [7,2,5,4,9,1,2,1,1,6,2,2,2]),
         ("build15", [1,4,7,9,3,2,5,5,5,2,3,1,3,4,2], [7,2,5,4,9,1,2,1,1,6,2,8,4,1,6])]
n = 0
while n < NMC:
    w, wp = word(), word()
    if w[0] == wp[0]: continue
    n += 1; S, Sp = acc(w), acc(wp)
    g0s = [g for g in range(3 ** (s + 1)) if g % 3 == 2 and vl(g + 1, s + 1) == s]
    if any(charged(S, Sp, g, s + 2) for g in g0s): cases.append(("mc", w, wp))
print(f"theta={th} s={s} RMAX={R}: MC pairs {NMC}, charged at r={s+2}: {len(cases)-1}")
worst = []; worst0 = []
for tag, w, wp in cases:
    S, Sp = acc(w), acc(wp); pr = profile(S, Sp); X = max(pr.values()); EH, E0, tr = envelope(S, Sp)
    worst.append((X / EH, tag, X, EH, tr)); worst0.append((X / E0, tag))
    if tag != "mc": print(f" {tag} profile", {r: v for r, v in pr.items() if v}, f"E_H={EH:.1f} E_0={E0:.1f} trunc={tr}")
worst.sort(reverse=True)
print(" max sup_r X_r / E_H:", [(round(a, 3), t, round(x, 1), round(e, 1), tr) for a, t, x, e, tr in worst[:6]])
print(" wrong variant: max sup_r X_r / E_0 =", max(worst0), " (must be unbounded-looking: >> the E_H ratio)")
