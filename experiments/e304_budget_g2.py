"""e304: orders 20, item B2 -- budget test at g = 2 (feasible part: the L <= 5, letters <= 6 catalogue).

Superposition hypothesis (from the bump law of e303): the excess of g at level k, x_k(g) = log(lambda_k(g)/Mbar_k), is
the sum of eps(rho) over overlap roots rho agreeing with g beyond level k, i.e. d(rho) = v3(g - rho) > k.
Test at g = 2, theta = 1/2: roots of the e291 catalogue with d >= 6 (180 roots); eps(rho) = mean_{k=12..16} log(lambda_k/Mbar_k)
from Q_n(rho mod 3^18), n <= 17 (e283 Q_batch, batches of 2).  Compare  B_k = sum_{rho: d(rho) > k} eps(rho)  with x_k(2).
Control: eps for 20 random shell-1 units (the noise floor of the eps estimate).
Usage: python e304_budget_g2.py
"""
import numpy as np, random, re
from importlib.machinery import SourceFileLoader
E = SourceFileLoader('e283', 'e283_g2_layers.py').load_module()
K = 17; th = 0.5
def v3(x, cap=60):
    x %= 3**cap
    if x == 0: return cap
    k = 0
    while x % 3 == 0: x //= 3; k += 1
    return k
rows = [l.split() for l in open('data/e291_roots.txt')]
R = [(int(x[0]), v3(int(x[0]) - 2)) for x in rows]; R = [(r, d) for r, d in R if d >= 6]
random.seed(304); ctrl = []
while len(ctrl) < 20:
    g = random.randrange(2, 3**19, 3)
    if g % 9 != 8: ctrl.append(g)
pw, dl = E.tables(K); Mb = E.model(th); Mv = np.array([Mb(k) for k in range(1, K)])
def eps(gs):
    L = np.concatenate([E.lams(E.Q_batch([g % 3**(K+1) for g in gs[i:i+2]], th, K, pw, dl)) for i in range(0, len(gs), 2)])
    return np.log(L/Mv)                    # [:, k-1], k = 1..16
X = eps([r for r, _ in R]); C = eps(ctrl)
e_r = X[:, 11:16].mean(1); e_c = C[:, 11:16].mean(1)
print(f"{len(R)} catalogue roots with d >= 6: eps mean {e_r.mean():+.2e}, sd {e_r.std():.2e}, max {e_r.max():+.2e}, "
      f"#eps>3sd(ctrl) {(e_r > 3*e_c.std()).sum()}")
print(f"controls (20 random units): eps mean {e_c.mean():+.2e}, sd {e_c.std():.2e}")
x2 = {}
for line in open('data/e283_g2_K18.txt'):
    pass
T = {}; cur = None
for line in open('data/e283_g2_K18.txt'):
    m = re.match(r'# g=2 theta=([\d.]+)', line)
    if m: cur = float(m.group(1)); T[cur] = {}; continue
    p = line.split()
    if cur is not None and len(p) == 7 and p[0].isdigit(): T[cur][int(p[0])] = np.log(float(p[3])/float(p[4]))
print("\n k   x_k(2)      B_k = sum_{d>k} eps   #roots(d>k)   B_k (eps > 3 sd only)")
thr = 3*e_c.std(); ds = np.array([d for _, d in R])
for k in range(5, 17):
    sel = ds > k
    print(f"{k:2d}  {T[th][k]:+.2e}   {e_r[sel].sum():+.2e}       {sel.sum():4d}        {e_r[sel & (e_r > thr)].sum():+.2e}")
