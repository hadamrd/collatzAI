"""Targeted test of the sharp slope bound at LARGE gaps: cycles C = (RR)^{m1} X1 (RR)^{m2} X2 with short non-RR blocks
X1, X2 (gap-returning overall), base gap d in [-DM, DM].  Compute the exact fixed point and test the N1 admissibility
conditions (a necessary condition for lying on a merge) at every state.  Report any admissible cycle with
R-fraction > 3/4 (that would refute CONJ slope >= 1/3 up to reachability), and the max R-fraction found."""
import sys, itertools
from fractions import Fraction as F
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from cyc import K, g, lam, kap, pos

DM = int(sys.argv[1]); MMAX = int(sys.argv[2]); XL = int(sys.argv[3])
S = {'RR': (1, 1), 'UU': (0, 0), 'RU': (1, 0), 'UR': (0, 1)}


def admissible(d, G):
    if d == 0 and G == K(0): return False      # the origin (0,0) is not an interior state
    H = G * (F(3) ** pos(d))
    if H.a.denominator != 1 or H.b.denominator != 1: return False
    p, q = int(H.a), int(H.b)
    if p % 2 or q % 2: return False
    if d == 0: return True
    h0, h1 = p // 2, q // 2
    rb, rp = h0 % 3, (h0 + 2 * h1) % 3
    bad = 2 if d > 0 else 1
    return rb != bad and rp != bad


blocks = []
for L in range(1, XL + 1):
    for w in itertools.product(['RR', 'UU', 'RU', 'UR'], repeat=L):
        if w[0] == 'RR' or w[-1] == 'RR': continue
        blocks.append(w)
best = (0, None); found = []
cnt = 0
for X1 in blocks:
    for X2 in [()] + blocks:
        gapchange = sum(S[t][0] - S[t][1] for t in X1 + X2)
        if gapchange: continue
        for m1 in range(0, MMAX + 1):
            for m2 in ([0] if not X2 else range(0, MMAX + 1)):
                word = ['RR'] * m1 + list(X1) + ['RR'] * m2 + list(X2)
                n = len(word); r = sum(S[t][0] for t in word)
                if 4 * r <= 3 * n: continue
                for d0 in range(-DM, DM + 1):
                    mu = K(1); nu = K(0); d = d0
                    for t in word:
                        e, ep = S[t]; d = d + e - ep
                        mu = lam[e] * mu; nu = lam[e] * nu + kap(d)
                    if mu == K(1): continue
                    G = nu / (1 - mu); d = d0; ok = admissible(d0, G)
                    for t in word:
                        if not ok: break
                        e, ep = S[t]; d = d + e - ep; G = lam[e] * G + kap(d); ok = admissible(d, G)
                    cnt += 1
                    if ok:
                        found.append((d0, m1, X1, m2, X2, F(r, n)))
print("cycles tested:", cnt, " admissible cycles with R-fraction > 3/4:", len(found))
for f in found[:20]: print("  ", f)
