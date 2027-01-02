"""exact cos(k pi/q), sin(k pi/q) for q in {1,2,3,4,6} as elements of K = Q(sqrt 3) (q = 3, 6, 1, 2) or Q(sqrt 2) (q = 4)."""
from fractions import Fraction as Fr
def field_for(q):
    return (2, 2) if q == 4 else (2, 3)
def cos_k(Kf, k, q):
    # angle k*pi/q ; reduce to units of pi/12 (q | 12 for q in 1,2,3,4,6) -- use 24ths to cover q=4 (pi/4 = 3 pi/12)
    u = (k * (12 // q)) % 24          # angle = u * pi / 12
    # cos(u pi/12) for u multiple of 2 or 3
    table = {0: (1, 0), 2: (0, Fr(1, 2)), 3: (0, Fr(1, 2)), 4: (Fr(1, 2), 0), 6: (0, 0), 8: (Fr(-1, 2), 0),
             9: (0, Fr(-1, 2)), 10: (0, Fr(-1, 2)), 12: (-1, 0)}
    # cos(u) with u in pi/12 units; (a, b) means a + b*gen where gen = sqrt3 (for u even) or sqrt2 (for u = 3, 9)
    def base(u):
        u %= 24
        if u > 12: u = 24 - u
        return table[u]
    a, b = base(u)
    if u % 2 == 1 or (u % 6 == 3):   # odd multiples of pi/4 -> sqrt 2
        assert Kf.A == 2
    elif b != 0:
        assert Kf.A == 3
    return (Fr(a), Fr(b))
def sin_k(Kf, k, q):
    # sin x = cos(pi/2 - x): in pi/q units, pi/2 = q/2 ... use pi/12 units directly
    u = (k * (12 // q)) % 24
    return cos_u(Kf, 6 - u)
def cos_u(Kf, u):
    q_dummy = 12
    return cos_k(Kf, u, 12)
