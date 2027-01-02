"""e543: the R5 / shell-2 transposition (Chapter IV review; I103).
Claim (VERIFIED): the off-diagonal merge tables at R5 = root of x^3+4x^2+3x+3 and shell-2 = root of x^3+4x^2+3x+9
(g = 2 mod 3 roots, exact arithmetic in Z[g]/(f)) satisfy c_{L,E}(shell2) = c_{E+1,L-1}(R5) for every grade with
T <= 21 (3,027,728 merges each at T = 21, zero violations). Not explained by the roots: the fields differ
(disc -327 = -3*109 versus -2511 = -3^4*31; sympy field_isomorphism: none); the two points are not 3/s-images of each
other (3/s sends R5 to x^3+3x^2+12x+9).  Usage: python e543_R5_shell2_transpose.py TB
"""
import sys; sys.path.insert(0, '/home/user/collatzAI/experiments')
from e537_mirror_renewal import compositions, trunc_states
TB = int(sys.argv[1])
PTS = {'R5': (3, 3, 4), 'shell2': (9, 3, 4)}          # g^3 = -(m0 + m1 g + m2 g^2)
tab = {n: {} for n in PTS}
for T in range(1, TB + 1):
    for n, m in PTS.items():
        cls = {}
        for s in compositions(T):
            key = trunc_states(s, m)[-1]
            cls[key] = cls.get(key, 0) + 1
        for (Lw, _), c in cls.items():
            if c > 1:
                g = (Lw, T - Lw); tab[n][g] = tab[n].get(g, 0) + c * (c - 1)
    a, b = tab['R5'], tab['shell2']
    bad = [(g, b.get(g, 0), a.get((g[1] + 1, g[0] - 1), 0)) for g in set(b) | {(E + 1, L - 1) for (L, E) in a}
           if sum(g) <= T and b.get(g, 0) != a.get((g[1] + 1, g[0] - 1), 0)]
    print(T, 'merges R5', sum(a.values()), 'shell2', sum(b.values()), 'transposition violations', bad[:5], flush=True)
