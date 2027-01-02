"""Steep cycles C_m = (RR)^m RU UR (p-content m+1 R, 1 U: R-fraction (m+1)/(m+2)) and their rotations.
For which base gaps d is the fixed point admissible (N1 conditions at every state)?  Exact arithmetic in Q(g).
Usage: steep.py MMAX DMAX"""
import sys
from fractions import Fraction as F
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from cyc import K, g, lam, kap, pos

S = {'RR': (1, 1), 'UU': (0, 0), 'RU': (1, 0), 'UR': (0, 1)}


def admissible(d, G):
    if d == 0 and G == K(0): return False
    H = G * (F(3) ** pos(d))
    if H.a.denominator != 1 or H.b.denominator != 1: return False
    p, q = int(H.a), int(H.b)
    if p % 2 or q % 2: return False
    if d == 0: return True
    h0, h1 = p // 2, q // 2
    rb, rp = h0 % 3, (h0 + 2 * h1) % 3
    bad = 2 if d > 0 else 1
    return rb != bad and rp != bad


def cycle_states(d0, word):
    mu = K(1); nu = K(0); d = d0
    for t in word:
        e, ep = S[t]; d += e - ep; mu = lam[e] * mu; nu = lam[e] * nu + kap(d)
    assert d == d0
    G = nu / (1 - mu); out = [(d0, G)]; d = d0
    for t in word[:-1]:
        e, ep = S[t]; d += e - ep; G = lam[e] * G + kap(d); out.append((d, G))
    return out


if __name__ == '__main__':
    MMAX, DMAX = int(sys.argv[1]), int(sys.argv[2])
    for m in range(1, MMAX + 1):
        w = ['RR'] * m + ['RU', 'UR']
        hits = []
        for d0 in range(-DMAX, DMAX + 1):
            st = cycle_states(d0, w)
            if all(admissible(d, G) for d, G in st): hits.append(d0)
        print(f"m={m}  R-fraction {m+1}/{m+2}: admissible base gaps in [-{DMAX},{DMAX}]: {hits}", flush=True)
