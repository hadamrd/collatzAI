"""Item 208: check the shift-Harnack lemma (doubling_route.md par. 8).

Start classes y mod 3^j (uniform measure on the class, all residues allowed). Since
1+3y is = 1 mod 3, 1+3y = 2^{d(y)} mod 3^{j+1} with d(y) even, d in [0, L), L = 2*3^j.
Lemma: Push_s(class y') >= q^e * Push_s(class y) pointwise, e = (d(y') - d(y)) mod L,
for every number of steps s >= 1.  Report min over x, pairs of
Push(y')(x) / (q^e Push(y)(x))  (must be >= 1; = 1 is sharp).
Also U_s = min_x Push(class 0 complement)/Push(all) vs (q^2+q^4)/(1+q^2+q^4) for j = 1.
Usage: python e196_shift_harnack.py q j smax
"""
import sys
import numpy as np
from e195_ml_weight import push
from e41_syracuse_atoms import pow_table

q = float(sys.argv[1]); j = int(sys.argv[2]); smax = int(sys.argv[3])
M = 3 ** (j + 1); L = 2 * 3 ** j
pw = pow_table(M, L); dl = {int(v): i for i, v in enumerate(pw)}
d = [dl[(1 + 3 * y) % M] for y in range(3 ** j)]
hs = []
for y in range(3 ** j):
    h = np.zeros(3 ** j); h[y] = 1.0; hs.append(h)
u = (q**2 + q**4) / (1 + q**2 + q**4)
print(f"q={q} j={j}  d(y)={d}  u(q)={u:.6f}")
for s in range(1, smax + 1):
    mus, _ = push(hs, j, q, steps=s)
    worst = np.inf; tight = 0
    for a in range(3 ** j):
        for b in range(3 ** j):
            if a == b: continue
            e = (d[a] - d[b]) % L
            r = mus[a] / (q ** e * mus[b])
            worst = min(worst, float(r.min()))
    line = f"s={s:2d}  min Push(y')/(q^e Push(y)) = {worst:.6f}"
    if j == 1:
        tot = mus[0] + mus[1] + mus[2]
        U = 1 - mus[0] / tot
        line += f"   U_s = {U.min():.6f}  (U_s - u = {U.min() - u:.2e})"
    print(line, flush=True)
