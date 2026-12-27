"""e431: mixing of frozen carries at ties (wall.md 7.15; E'_unif).  Exact enumeration as in e428 (letters <= AMAX, theta rational,
shell s): pairs tied at K and flat to K on a root ball (centre c).  The frozen carry vector at the next digit is
w_m = (d'_m(c) / 3^(K - m(s+1))) mod 3 for every m with K + 1 - m(s+1) >= 1 (d'_m = (m+1) d_{m+1}); excess >= 1 iff w = 0.
Reports, per visible class (S_K mod 18), the law of w: P(w = 0), max atom, and the uniform value 3^-n; plus the mutual
information I(w; class) in bits.  Mixing (E'_unif heuristic) predicts P(w = 0) ~ 3^-n in every class.
Pairs flat at both centres are split evenly between them.  Control: P(w = 0 at some flat centre) must equal e428's P(excess >= 1 | tie, flat).
Usage: python e431_carry_mixing.py THETA_NUM THETA_DEN S K AMAX
"""
import sys, itertools, math
from fractions import Fraction as F
from collections import Counter, defaultdict
from math import comb
tn, td, s, K, A = map(int, sys.argv[1:6]); th = F(tn, td)
sys.argv = ['x', str(float(th)), str(s), '10', str(K + 6)]
exec(open('e421_flat_splitting.py').read().split('pop = []')[0])
w8 = {a: (1 - th) * th ** (a - 1) for a in range(1, A + 1)}
def flat_at(S, Sp, c, KK):
    for k in range(J):
        need = KK - k * (s + 1)
        if need <= 0: break
        m = k + 1
        t = sum(3 ** i * (comb(a, m) * pow(c, a - m, MOD) * (a >= m) - comb(b, m) * pow(c, b - m, MOD) * (b >= m)) for i, (a, b) in enumerate(zip(S, Sp)))
        if v3(m * t) < need: return False
    return True
def wvec(S, Sp, c):
    out = []
    for k in range(J):
        need = K + 1 - k * (s + 1)
        if need <= 0: break
        m = k + 1
        t = m * sum(3 ** i * (comb(a, m) * pow(c, a - m, MOD) * (a >= m) - comb(b, m) * pow(c, b - m, MOD) * (b >= m)) for i, (a, b) in enumerate(zip(S, Sp)))
        out.append((t % MOD) // 3 ** (need - 1) % 3)
    return tuple(out)
bysum = defaultdict(list)
for word in itertools.product(range(1, A + 1), repeat=K): bysum[sum(word)].append(word)
acc = lambda x: [sum(x[:i + 1]) for i in range(len(x))]
law = defaultdict(Counter); tot = F(0); n_comp = None; any0 = F(0); pairs = F(0)
for n, ws in bysum.items():
    for x in ws:
        Sx = acc(x); wx = 1
        for a in x: wx *= w8[a]
        for y in ws:
            if x[0] == y[0] or x == y: continue
            Sy = acc(y)
            fc = [c for c in centres if flat_at(Sx, Sy, c, K)]
            if not fc: continue
            wy = 1
            for a in y: wy *= w8[a]
            vs = [wvec(Sx, Sy, c) for c in fc]; n_comp = len(vs[0])
            if any(v == tuple([0] * n_comp) for v in vs): any0 += wx * wy
            pairs += wx * wy
            for c, v in zip(fc, vs):
                law[Sx[-1] % 18][v] += wx * wy / len(fc); tot += wx * wy / len(fc)
print(f"theta={th} s={s} K={K} AMAX={A}: tied&flat mass {float(tot):.3e}, next-digit carry vector has n={n_comp} components (uniform 3^-n = {3.0**-n_comp:.4f})")
p0 = F(0); joint = Counter(); marg_w = Counter(); marg_c = Counter()
for cl, d in sorted(law.items()):
    m = sum(d.values()); p0 += d.get(tuple([0] * n_comp), 0)
    for v, q in d.items(): joint[(cl, v)] += q / tot; marg_w[v] += q / tot; marg_c[cl] += q / tot
    print(f"  class S mod 18 = {cl:2d}: mass {float(m/tot):.4f}  P(w=0|class) = {float(d.get(tuple([0]*n_comp),0)/m):.4f}  max atom {float(max(d.values())/m):.4f}  #atoms {len(d)}")
mi = sum(float(q) * math.log2(float(q) / (float(marg_w[v]) * float(marg_c[cl]))) for (cl, v), q in joint.items() if q > 0)
hw = -sum(float(q) * math.log2(float(q)) for q in marg_w.values() if q > 0)
print(f"  control: P(w=0 at some flat centre) = {float(any0/pairs):.4f} (= e428 P(excess>=1 | tie, flat))")
print(f"  overall (pair-centre weighted) P(w=0) = {float(p0/tot):.4f}   H(w) = {hw:.3f} bits (uniform {n_comp*math.log2(3):.3f})   I(w; class) = {mi:.3f} bits")
