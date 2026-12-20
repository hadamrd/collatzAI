"""Track Delta, orders (12): crossing multiplicity of exact overlap curves at small integer points (g,t).

Two-variable maps phi_a(y) = g^-a (t y + 1);  Y_w(g,t) = sum_j t^j g^-S_j;  Collatz point (2,3).
ONE fixed cutoff for every point: eventually periodic (EP) infinite words p q^inf, prefix |p| <= 3, period |q| <= 2,
letters <= 4 (1024 distinct infinite words, deduplicated by their first 12 letters).  An exact overlap at (g0,t0) is a pair
of EP words with different first letters and Y_u(g0,t0) = Y_u'(g0,t0) exactly (Fractions).  Its overlap curves are the
irreducible factors over Q of numer(Y_u - Y_u')(g,t) that vanish at (g0,t0).

Item 2: the 15 curves through (2,3), each with its generating pairs, and its share of the theta = 0.3 level-k primitive
collision mass D_k(2,k) at g = 2 (same quantity as e228 mode dist; letters <= 6, k = 6, exact mod 3^6), carried by the
length-k truncations of its generating pairs.
Usage: python e231_crossings.py [k=6]
"""
import sys, itertools
from fractions import Fraction
import numpy as np
import sympy as sp

PLEN, QLEN, LEP = 3, 2, 4
g, t = sp.symbols('g t')
pre = [()] + [p for r in range(1, PLEN + 1) for p in itertools.product(range(1, LEP + 1), repeat=r)]
per = [q for r in range(1, QLEN + 1) for q in itertools.product(range(1, LEP + 1), repeat=r)]
WORDS = {}
for p in pre:
    for q in per:
        key = tuple((p + q * 12)[:12])
        if key not in WORDS or len(p) + len(q) < sum(map(len, WORDS[key])):
            WORDS[key] = (p, q)


def fin(word, G0, T0):
    y = Fraction(0); A = Fraction(1)
    for a in reversed(word):
        y = (T0 * y + 1) / G0 ** a
    for a in word:
        A *= T0 / G0 ** a
    return y, A


def overlaps(G0, T0):
    G0, T0 = Fraction(G0), Fraction(T0)
    groups = {}
    for key, (p, q) in WORDS.items():
        yp, Ap = fin(p, G0, T0); B, A = fin(q, G0, T0)
        if A == 1:
            continue
        groups.setdefault(yp + Ap * B / (1 - A), []).append(key)
    return [(u, w) for ws in groups.values() for i, u in enumerate(ws) for w in ws[i + 1:] if u[0] != w[0]]


def symY(key):
    p, q = WORDS[key]
    def fs(word):
        y = sp.Integer(0); A = sp.Integer(1)
        for a in reversed(word):
            y = g ** (-a) * (t * y + 1)
        for a in word:
            A *= t * g ** (-a)
        return y, A
    yp, Ap = fs(p); B, A = fs(q)
    return yp + Ap * B / (1 - A)


def curves_through(pairs, G0, T0):
    cur = {}
    for u, w in pairs:
        num = sp.factor_list(sp.expand(sp.numer(sp.together(symY(u) - symY(w)))))[1]
        fs = [f for f, e in num if f.subs({g: G0, t: T0}) == 0]
        for f in fs:
            # normalize sign: leading coefficient positive
            P = sp.Poly(f, g, t)
            if P.LC() < 0:
                f = -f
            cur.setdefault(sp.expand(f), []).append((u, w))
    return cur


def fmt(key):
    p, q = WORDS[key]
    return "".join(map(str, p)) + "(" + "".join(map(str, q)) + ")^"


def main(k=6):
    pts = [(2, 3), (4, 5), (6, 7), (8, 9), (2, 5), (2, 7), (4, 3), (5, 3), (7, 3), (-2, 3),
           (3, 8), (-3, 8), (4, 15)]          # last three: extra points on g^2 = t + 1 (with (2,3), (-2,3))
    print(f"cutoff: EP words prefix<={PLEN}, period<={QLEN}, letters<={LEP}: {len(WORDS)} infinite words")
    allc = {}
    for G0, T0 in pts:
        prs = overlaps(G0, T0)
        cur = curves_through(prs, G0, T0)
        allc[(G0, T0)] = cur
        tag = "g=t-1" if G0 == T0 - 1 else ("g^2=t+1" if G0 * G0 == T0 + 1 else "")
        print(f"  ({G0},{T0}) {tag:8s}: exact overlaps {len(prs):3d}, distinct overlap curves {len(cur):3d}")
    C23 = allc[(2, 3)]
    # which (2,3) curves pass through the other points
    others = [p for p in pts if p != (2, 3)]
    print("\n curves through (2,3):  [also through: ...]  generating pairs (prefix(period)^inf)")
    # theta = 0.3 mass at g = 2, t = 3 (one variable), level k, letters <= 6
    L = 6; mod = 3 ** k; th = 0.3
    first = np.repeat(np.arange(1, L + 1), L ** (k - 1))
    hinv = pow(2, -1, mod)
    hp = [pow(hinv, a, mod) for a in range(L + 1)]
    Y = np.array([hp[a] for a in range(1, L + 1)], dtype=np.int64)
    S = np.arange(1, L + 1)
    for _ in range(k - 1):
        Y = (np.array(hp[1:L + 1])[:, None] * ((1 + 3 * Y) % mod)[None, :] % mod).ravel()
        S = (np.arange(1, L + 1)[:, None] + S[None, :]).ravel()
    W = (1 - th) ** k * th ** (S - k).astype(float)
    Dk = 0.0
    _, inv = np.unique(Y, return_inverse=True)
    Sm = np.zeros((inv.max() + 1, L))
    np.add.at(Sm, (inv, first - 1), W)
    for a in range(L):
        for b in range(a + 1, L):
            Dk += (Sm[:, a] * Sm[:, b]).sum()
    def idx(word):
        return sum((a - 1) * L ** (k - 1 - i) for i, a in enumerate(word))
    seen = set(); tot_ep = 0.0
    rows = []
    for f, prs in sorted(C23.items(), key=lambda x: sp.Poly(x[0], g, t).total_degree()):
        also = [p for p in others if f.subs({g: p[0], t: p[1]}) == 0]
        mass = 0.0
        for u, w in prs:
            iu, iw = idx(u[:k]), idx(w[:k])
            pr = (min(iu, iw), max(iu, iw))
            assert Y[iu] == Y[iw], "truncations must collide mod 3^k"
            if pr not in seen:
                seen.add(pr); mass += W[iu] * W[iw]
        tot_ep += mass
        gr = (sp.diff(f, g).subs({g: 2, t: 3}), sp.diff(f, t).subs({g: 2, t: 3}))
        rows.append((mass, f))
        print(f"  {str(f):60s} grad{gr} also{also}  theta.3 share {mass / Dk:.4f}")
        print("      pairs: " + "; ".join(f"{fmt(u)} ~ {fmt(w)}" for u, w in prs))
    print(f"\n D_{k}(2,{k}) theta=.3 (letters<=6) = {Dk:.4e}; all (2,3) curves together carry {tot_ep / Dk:.3f} "
          f"(e228 EP share with prefix<=4, letters<=6: 0.78)")


if __name__ == "__main__":
    main(*[int(x) for x in sys.argv[1:]])
