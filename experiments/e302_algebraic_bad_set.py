"""e302: orders 20, item P -- is the bad set exactly "roots of short collision polynomials"?
Pre-registration: data/e302_preregistration.txt (commit d359fb4), written before this run.

Population: irreducible f in Z[x], deg 1..4, coefficients in [-6,6], content 1, leading > 0, simple root mod 3 at 2;
unique root r_f in 2+3Z_3 (Newton mod 3^60).  C = r_f agrees mod 3^40 with an e291 root from a pair of length <= 4
(letters <= 6); N = the rest.  T = sum_{k=7}^{11} log lambda_k from Q_n(r_f mod 3^13), n <= 12 (e283 Q_batch, GPU).
BAD iff T >= 0.  Main table shell 1; shells 2-3 separately; shells >= 4 excluded.
Outputs the 2x2 tables, Fisher exact p, every misclassified polynomial (data/e302_misclassified.txt), and checks E-a/b/c.
Usage: python e302_algebraic_bad_set.py
"""
import itertools, math, numpy as np, sympy
from scipy.stats import fisher_exact
from importlib.machinery import SourceFileLoader
E = SourceFileLoader('e283', 'e283_g2_layers.py').load_module()
P60 = 3**60; P40 = 3**40; K = 12
X = sympy.Symbol('x')
def ev(c, x, m):            # c = coefficients high -> low
    v = 0
    for a in c: v = (v*x + a) % m
    return v
def dev(c, x, m):
    d = len(c) - 1; v = 0
    for i, a in enumerate(c[:-1]): v = (v*x + a*(d - i)) % m
    return v
def lift(c):
    x = 2
    for _ in range(8):       # Newton doubles precision: 1 -> 256 digits >> 60
        x = (x - ev(c, x, P60)*pow(dev(c, x, P60), -1, P60)) % P60
    assert ev(c, x, P60) == 0
    return x
def v3(x, cap=60):
    x %= 3**cap
    if x == 0: return cap
    k = 0
    while x % 3 == 0: x //= 3; k += 1
    return k
polys = {}; nmult = 0; nred = 0
for d in range(1, 5):
    for c in itertools.product(range(1, 7), *[range(-6, 7)]*d):
        if math.gcd(*c) != 1: continue
        if ev(c, 2, 3) != 0: continue
        if dev(c, 2, 3) == 0: nmult += 1; continue
        if d >= 2 and not sympy.Poly(list(c), X).is_irreducible: nred += 1; continue
        r = lift(c)
        polys.setdefault(r, c)          # first (lowest degree, lexicographic) polynomial for each root
print(f"distinct roots {len(polys)}; excluded: multiple-root-mod-3 {nmult}, reducible {nred}", flush=True)
rows = [l.split() for l in open('data/e291_roots.txt')]
cat4 = {}; cat5 = {}
for x in rows:
    r = int(x[0]) % P40; L = int(x[2]); t = float(x[1])
    cat5.setdefault(r, (t, ' '.join(x[3:])))
    if L <= 4: cat4.setdefault(r, (t, ' '.join(x[3:])))
strong = [r for r, (t, _) in cat4.items() if t >= 0.505]
roots = list(polys); shell = {r: v3(r + 1) for r in roots}
use = [r for r in roots if shell[r] <= 3]
print(f"shell counts: " + " ".join(f"s{s}:{sum(1 for r in roots if shell[r]==s)}" for s in range(1, 5)) +
      f" s>=5:{sum(1 for r in roots if shell[r]>=5)}; using shells 1-3: {len(use)}", flush=True)
pw, dl = E.tables(K)
res = {}
for th in (0.505, 0.51):
    T = {}
    bs = 150
    for i in range(0, len(use), bs):
        b = use[i:i+bs]
        L = E.lams(E.Q_batch([r % 3**(K+1) for r in b], th, K, pw, dl))   # L[:, k-1] = lambda_k
        Ts = np.log(L[:, 6:11]).sum(1)                                       # k = 7..11
        for r, t in zip(b, Ts): T[r] = float(t)
    res[th] = T
out = open('data/e302_misclassified.txt', 'w')
for th in (0.505, 0.51):
    T = res[th]
    print(f"\n=== theta = {th} ===")
    for sh in (1, 2, 3):
        R = [r for r in use if shell[r] == sh]
        cC = [r for r in R if r % P40 in cat4]; cN = [r for r in R if r % P40 not in cat4]
        bC = sum(T[r] >= 0 for r in cC); bN = sum(T[r] >= 0 for r in cN)
        tab = [[bC, len(cC) - bC], [bN, len(cN) - bN]]
        p = fisher_exact(tab, alternative='greater')[1] if cC and cN else float('nan')
        print(f" shell {sh}: C: {bC} BAD / {len(cC)-bC} GOOD   N: {bN} BAD / {len(cN)-bN} GOOD   "
              f"P(BAD|C)={bC/max(1,len(cC)):.3f} P(BAD|N)={bN/max(1,len(cN)):.4f}  Fisher p={p:.2e}")
        for r in cC:
            if T[r] < 0:
                t4, pr = cat4[r % P40]
                out.write(f"theta={th} shell={sh} C-but-GOOD f={polys[r]} T={T[r]:+.4f} theta_c4={t4} pair={pr}\n")
        for r in cN:
            if T[r] >= 0:
                agree = max((v3(r - s, 40) for s in strong), default=0)
                in5 = cat5.get(r % P40)
                out.write(f"theta={th} shell={sh} N-but-BAD f={polys[r]} T={T[r]:+.4f} agree_strong={agree} "
                          f"L5={'yes ' + str(in5) if in5 else 'no'}\n")
    # expectations E-a, E-b, E-c on shell 1
    R1 = [r for r in use if shell[r] == 1]
    cg = [r for r in R1 if r % P40 in cat4 and T[r] < 0]
    ea = sum(cat4[r % P40][0] < th - 0.002 for r in cg)
    nb = [r for r in R1 if r % P40 not in cat4 and T[r] >= 0]
    eb = sum(max((v3(r - s, 40) for s in strong), default=0) >= 7 or (r % P40 in cat5) for r in nb)
    cs = [r for r in R1 if r % P40 in cat4 and cat4[r % P40][0] >= th]
    ec = sum(T[r] >= 0 for r in cs)
    print(f" E-a: C-but-GOOD with theta_c4 < theta-0.002: {ea}/{len(cg)}   E-b: N-but-BAD explained: {eb}/{len(nb)}   "
          f"E-c: C with theta_c4 >= theta that are BAD: {ec}/{len(cs)}")
    print(" C roots in shell 1 (f, theta_c4, T):", "; ".join(f"{polys[r]} {cat4[r % P40][0]:.4f} {T[r]:+.3f}"
                                                         for r in sorted(R1, key=lambda r: -T[r]) if r % P40 in cat4)[:2000])
out.close()
