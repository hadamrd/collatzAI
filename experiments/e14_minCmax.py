"""Exp 14: at FIXED lambda (below lambda_k), the minimal max/min ratio over all feasible KL vectors (their LP
objective C^k_max).  Bounded in k  => a bounded certificate plausibly exists for the limit (route to lambda_k -> 2);
growing like the eigenvector (x1.3/level) => singularity forced.  HiGHS LP, k <= 10."""
import sys, os, math
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
sys.stdout.reconfigure(encoding='utf-8')
ALPHA = math.log2(3)

def lp(k, lam):
    N = 3 ** k; n = N // 3; Nk1 = N // 3; nk1 = Nk1 // 3
    m = 3 * np.arange(n) + 2
    idx4 = (((4 * m) % N) - 2) // 3
    # variables: c[0..n), a[0..nk1), C  (index n+nk1)
    nv = n + nk1 + 1; C = n + nk1
    rows, cols, vals, b = [], [], [], []
    r = 0
    def add(entries, rhs):
        nonlocal r
        for j, v in entries: rows.append(r); cols.append(j); vals.append(v)
        b.append(rhs); r += 1
    for i in range(n):
        mm = int(m[i]); e = [(i, 1.0), (int(idx4[i]), -lam ** -2)]
        if mm % 9 == 2:
            e.append((n + (((4 * mm - 2) // 3) % Nk1 - 2) // 3, -lam ** (ALPHA - 2)))
        elif mm % 9 == 8:
            e.append((n + (((2 * mm - 1) // 3) % Nk1 - 2) // 3, -lam ** (ALPHA - 1)))
        # merge duplicates (idx4 may equal i)
        d = {}
        for j, v in e: d[j] = d.get(j, 0) + v
        add(list(d.items()), 0.0)                       # c_m - lam^-2 c_4m - coef a <= 0
        add([(i, 1.0), (C, -1.0)], 0.0)                 # c_m <= C
    for j in range(nk1):
        mp = 3 * j + 2
        for t in range(3):
            add([(n + j, 1.0), ((mp + t * Nk1 - 2) // 3, -1.0)], 0.0)   # a <= c_lift
    A = coo_matrix((vals, (rows, cols)), shape=(r, nv)).tocsr()
    bounds = [(1, None)] * n + [(None, None)] * nk1 + [(1, None)]
    obj = np.zeros(nv); obj[C] = 1
    res = linprog(obj, A_ub=A, b_ub=b, bounds=bounds, method='highs')
    return res.fun if res.status == 0 else None

for lam in (1.60, 1.66, 1.70):
    out = []
    for k in range(5, 11):
        v = lp(k, lam)
        out.append(f"k={k}:{'infeas' if v is None else f'{v:.2f}'}")
    print(f"lambda={lam}: " + "  ".join(out), flush=True)
