"""Family A (N,1^m,2)|(1^m,N+1,1): carrying factor of the positive root near 3/4; Z_3 root classes mod 9; D_A(-1)."""
import sympy as sp
from lib import *
for N in (3, 5, 8):
    for m in (1, 2, 3, 4):
        u = (N,) + (1,) * m + (2,); v = (1,) * m + (N + 1, 1)
        cs = Dcoeffs(u, v)
        fl = sp.factor_list(sp.Poly(cs, y).as_expr())[1]
        for f, e in fl:
            fc = [int(c) for c in sp.Poly(f, y).all_coeffs()]
            if len(fc) > 2 and (pev(fc, Fr(3, 4)) > 0) != (pev(fc, Fr(9, 10)) > 0):
                res = {r: classify(fc, r, 9)[:2] for r in range(9)}
                print(N, m, "deg", len(fc) - 1, {r: (s, [a % 27 for a, _ in c]) for r, (s, c) in res.items() if c or s != 'done'},
                      "D_A(-1) =", pev(cs, -1))
