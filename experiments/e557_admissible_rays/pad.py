"""Padding wrong variant: front pair (1,5,3)|(7,1,1), whose D1 has a Hensel root alpha = 8 mod 9 with c = v3 D1'(alpha) = 4
and v3(alpha+1) = 2. Spliced with family B and tripled: paper Hensel needs 3 + k > 2c = 8, i.e. k >= 6."""
from generic import check
import mpmath as mp
for m in (3, 5):
    for k in range(0, 9):
        u2 = (3,) + (2,) * m + (1, 1); v2 = (1, 1) + (2,) * m + (3,)
        o = check((1, 5, 3) + (1,) * k + u2, (7, 1, 1) + (1,) * k + v2, -1)
        print(f"m={m} k={k}: deg={o['deg']} {o['note']} class8={o['st8']} adm={o['adm']} {o.get('x_tree_2mod3', '')} {o.get('cc','')} "
              f"|s|-rho3={mp.nstr(o['gap'][1], 5)}", flush=True)
