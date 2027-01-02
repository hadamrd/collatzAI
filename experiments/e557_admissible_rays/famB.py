"""Family B alone: factor carrying the root near -3/4, all Z_3 roots with classes mod 9."""
import sympy as sp
from lib import *
for m in range(1, 13):
    u2 = (3,) + (2,) * m + (1, 1); v2 = (1, 1) + (2,) * m + (3,)
    cs = Dcoeffs(u2, v2)
    fl = sp.factor_list(sp.Poly(cs, y).as_expr())[1]
    for f, e in fl:
        fc = [int(c) for c in sp.Poly(f, y).all_coeffs()]
        if len(fc) <= 2: 
            print(m, "lin", f, e); continue
        # root near -3/4?
        has = (pev(fc, Fr(-9, 10)) > 0) != (pev(fc, Fr(-3, 4)) > 0)
        res = {}
        for r in range(9):
            st, cert, j = classify(fc, r, 9)
            res[r] = (st, [(a % 27) for a, _ in cert])
        print(m, "deg", len(fc) - 1, "mult", e, "near -3/4:", has, {r: v for r, v in res.items() if v[1] or v[0] != 'done'})
