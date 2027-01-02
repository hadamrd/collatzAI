import sympy as sp
from lib import *
for N in range(2, 14):
    row = []
    for m in range(1, 7):
        u = (N,) + (1,) * m + (2,); v = (1,) * m + (N + 1, 1)
        cs = Dcoeffs(u, v)
        fl = sp.factor_list(sp.Poly(cs, y).as_expr())[1]
        tag = '?'
        for f, e in fl:
            fc = [int(c) for c in sp.Poly(f, y).all_coeffs()]
            if len(fc) > 2 and (pev(fc, Fr(3, 4)) > 0) != (pev(fc, Fr(1, 1) - Fr(1, 10**6)) > 0) or (len(fc) > 2 and pev(fc, Fr(3,4)) * pev(fc, Fr(99,100)) < 0):
                cls = [r for r in range(9) if classify(fc, r, 9)[1]]
                st = all(classify(fc, r, 9)[0] == 'done' for r in range(9))
                tag = ''.join(map(str, cls)) + ('' if st else '*')
        row.append(tag or '-')
    print("N", N, row)
