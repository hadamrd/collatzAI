"""Fixed points of the referee's slope-1/3 cycle at each base gap d0, exact in Q(g), g^2 = -g - 3."""
from fractions import Fraction as F
import sys


class K:
    __slots__ = ('a', 'b')

    def __init__(s, a, b=0): s.a = F(a); s.b = F(b)

    def __add__(s, o): o = o if isinstance(o, K) else K(o); return K(s.a + o.a, s.b + o.b)
    __radd__ = __add__

    def __sub__(s, o): o = o if isinstance(o, K) else K(o); return K(s.a - o.a, s.b - o.b)

    def __rsub__(s, o): return K(o) - s

    def __neg__(s): return K(-s.a, -s.b)

    def __mul__(s, o):
        o = o if isinstance(o, K) else K(o)
        # (a + b g)(c + d g) = ac + (ad+bc) g + bd g^2, g^2 = -g - 3
        return K(s.a * o.a - 3 * s.b * o.b, s.a * o.b + s.b * o.a - s.b * o.b)
    __rmul__ = __mul__

    def conj(s):  # sigma: g -> -1 - g
        return K(s.a - s.b, -s.b)

    def norm(s): return s.a * s.a - s.a * s.b + 3 * s.b * s.b

    def inv(s):
        n = s.norm(); c = s.conj(); return K(c.a / n, c.b / n)

    def __truediv__(s, o):
        o = o if isinstance(o, K) else K(o); return s * o.inv()

    def __eq__(s, o): o = o if isinstance(o, K) else K(o); return s.a == o.a and s.b == o.b

    def __hash__(s): return hash((s.a, s.b))

    def __repr__(s): return f"({s.a}+{s.b}g)"


g = K(0, 1)
lam = {1: g / 3, 0: g}


def kap(d): return 1 - F(3) ** (-d)


def stepG(d, G, e, ep):
    d2 = d + e - ep
    return d2, lam[e] * G + kap(d2)


def affine(d0, word):
    """G -> mu G + nu over the word starting at gap d0."""
    mu = K(1); nu = K(0); d = d0
    for e, ep in word:
        d2 = d + e - ep
        mu = lam[e] * mu; nu = lam[e] * nu + kap(d2); d = d2
    return d, mu, nu


def pos(d): return d if d > 0 else 0


def lattice_ok(d, G):
    H = G * (F(3) ** pos(d))
    if H.a.denominator != 1 or H.b.denominator != 1: return False
    return H.a % 2 == 0 and H.b % 2 == 0


def parse(s):
    m = {'RR': (1, 1), 'UU': (0, 0), 'RU': (1, 0), 'UR': (0, 1)}
    return [m[t] for t in s.split()]


if __name__ == '__main__':
    C = parse(sys.argv[1]) if len(sys.argv) > 1 else parse("RR RR RR UR RU RR UU RR")
    for d0 in range(-5, 8):
        d, mu, nu = affine(d0, C)
        assert d == d0
        Gs = nu / (1 - mu)
        ok = True; G = Gs; dd = d0; traj = []
        for e, ep in C:
            dd, G = stepG(dd, G, e, ep); traj.append((dd, G)); ok &= lattice_ok(dd, G)
        print(d0, "fixed G* =", Gs, "lattice along cycle:", ok, " |G*|^2 =", float(Gs.norm()))
