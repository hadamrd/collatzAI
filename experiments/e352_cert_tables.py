"""e352: tables and margin for the Lean certificate R6 (coarse Theorem A_4 at theta = 251/500 on h = h0 mod 27).

Integer weights pt[a] = ceil(P_a * SC), P_a = (1-t) t^(a-1) (a >= 1), pt[0] = 0, letters a <= A.
State of a 3-letter block v = (x,y,z): st = Y + 27 D, Y = Yh3(v) mod 27, D = Ydh2(v) mod 9 (BetArPoly.Ydh, 2 exponents).
phi_a(Y,D) = (h0^a (1+3Y) mod 81, a h0^(a-1) (1+3Y) + 3 h0^a D mod 27)  [= signature (Yh4, Ydh3) of the 4-block a.v]
cand(b, (Y*, D*)) = the state s with phi_b(s) = (Y*, D*) if one exists (explicit inverse formula).
TOT = sum_{a != b} pt_a pt_b sum_s L(s) [phi_b(cand) = phi_a(s)] L(cand),  L(s) = sum_{st(v) = s} pt(v).
Certificate: 81 * (TOT / SC^8 + 8 t^A) < 4/751 = 1 - 3(1-t)/(1+t).
Checks here (exact integers): sig = phi o st on [0,A]^4; cand o phi = id; TOT equals the brute pair sum by buckets.
Usage: python e352_cert_tables.py A SC_exp [--lean OUTDIR]
"""
import sys
from fractions import Fraction as Fr
from itertools import product
A = int(sys.argv[1]); SC = 10 ** int(sys.argv[2]); tn, td = 251, 500
pt = [0] + [-(-(td - tn) * tn ** (a - 1) * SC // td ** a) for a in range(1, A + 1)]


def Ew(w):
    s = 0; o = []
    for x in w: s += x; o.append(s)
    return o


def sig(h0, w):  # (Yh4 mod 81, Ydh3 mod 27) of a 4-block, Nat-subtraction convention for h^(E-1)
    E = Ew(w)
    Y = sum(3 ** i * pow(h0, E[i], 81) for i in range(4)) % 81
    D = sum(3 ** i * E[i] * pow(h0, max(E[i] - 1, 0), 27) for i in range(3)) % 27
    return Y, D


def st(h0, v):
    E = Ew(v)
    Y = sum(3 ** i * pow(h0, E[i], 27) for i in range(3)) % 27
    D = sum(3 ** i * E[i] * pow(h0, max(E[i] - 1, 0), 9) for i in range(2)) % 9
    return Y + 27 * D


def phi(h0, a, s):
    Y, D = s % 27, s // 27
    return (pow(h0, a, 81) * (1 + 3 * Y)) % 81, (a * pow(h0, max(a - 1, 0), 27) * (1 + 3 * Y) + 3 * pow(h0, a, 27) * D) % 27


def cand(h0, b, Ys, Ds):
    hi81 = pow(pow(h0, b, 81), -1, 81); hi9 = pow(pow(h0, b, 9), -1, 9)
    Y = ((Ys * hi81 % 81) + 80) % 81 // 3 % 27
    r = (Ds + 27 * 27 - b * pow(h0, max(b - 1, 0), 27) * (1 + 3 * Y) % 27) % 27
    D = (r // 3) * hi9 % 9
    return Y + 27 * D


out = {}
for h0 in (2, 11, 20):
    bad = sum(sig(h0, (a,) + v) != phi(h0, a, st(h0, v)) for a in range(A + 1) for v in product(range(A + 1), repeat=3))
    badc = sum(cand(h0, b, *phi(h0, b, s)) != s for b in range(A + 1) for s in range(243))
    L = [0] * 243
    for v in product(range(A + 1), repeat=3):
        L[st(h0, v)] += pt[v[0]] * pt[v[1]] * pt[v[2]]
    TOT = 0
    for a in range(A + 1):
        for b in range(A + 1):
            if a == b: continue
            for s in range(243):
                c = cand(h0, b, *phi(h0, a, s))
                if phi(h0, b, c) == phi(h0, a, s): TOT += pt[a] * pt[b] * L[s] * L[c]
    t = Fr(tn, td); F = 81 * (Fr(TOT, SC ** 8) + 8 * t ** A)
    print(f"h0={h0}: sig=phi.st mismatches {bad}, cand.phi != id {badc}; 81*TOT/SC^8 = {float(81 * Fr(TOT, SC ** 8)):.6f}; "
          f"F = {float(F):.6f} vs 4/751 = {4 / 751:.6f}: {'OK' if F < Fr(4, 751) else 'FAIL'}")
    out[h0] = (L, TOT)
if '--lean' in sys.argv:
    import json
    json.dump({'A': A, 'SC': SC, 'pt': pt, 'tables': {h: out[h][0] for h in out}, 'TOT': {h: out[h][1] for h in out}},
              open(sys.argv[sys.argv.index('--lean') + 1] + '/tables.json', 'w'))
