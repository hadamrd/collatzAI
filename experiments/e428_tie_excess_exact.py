"""e428: exact (truncated-letter) law of the frozen excess at a tie in progress (wall.md 7.9: CONJ E' = translation-state
death law).  Enumerate prefix pairs (a_1..a_K), (a'_1..a'_K), letters <= AMAX, a_1 != a'_1, tied at K (S_K = S'_K) and flat to
depth K on a root ball of shell s (e421 definition, Gauss norm of D' on the ball).  Excess t = phi'(D_K) - K.  Weights are
exact P(a) = (1-theta) theta^(a-1) (Fractions); the law is conditional on the truncated set (lost letter mass <= 2K theta^AMAX).
e428b: also the law conditional on the excursion pattern before K (prior exact tie; prior mod-6 fold).
Also prints the (Z-walk) structure of excess>=1 cases.  Control: e421c MC (K = 2: 400/400 excess 0).
Usage: python e428_tie_excess_exact.py THETA_NUM THETA_DEN S K AMAX
"""
import sys, itertools
from fractions import Fraction as F
from collections import Counter, defaultdict
tn, td, s, K, A = map(int, sys.argv[1:6]); th = F(tn, td)
sys.argv = ['x', str(float(th)), str(s), '10', str(K + 6)]
exec(open('e421_flat_splitting.py').read().split('pop = []')[0])
w = {a: (1 - th) * th ** (a - 1) for a in range(1, A + 1)}
bysum = defaultdict(list)
for word in itertools.product(range(1, A + 1), repeat=K):
    bysum[sum(word)].append(word)
law = Counter(); tot = F(0); pat = defaultdict(lambda: [F(0), F(0), 0]); ntied = 0; struct = Counter()
acc = lambda x: [sum(x[:i + 1]) for i in range(len(x))]
for n, ws in bysum.items():
    for x in ws:
        Sx = acc(x); wx = 1
        for a in x: wx *= w[a]
        for y in ws:
            if x[0] == y[0] or x == y: continue
            Sy = acc(y)
            if not flat(Sx, Sy, K): continue
            ntied += 1; wy = 1
            for a in y: wy *= w[a]
            t = gaussval(Sx, Sy) - K; law[t] += wx * wy; tot += wx * wy
            Z = [p - q for p, q in zip(Sx, Sy)][:-1]
            key = ("prior-tie" if 0 in Z else "no-prior-tie", "prior-fold6" if any(z != 0 and z % 6 == 0 for z in Z) else "no-fold6")
            pat[key][0] += wx * wy; pat[key][2] += 1
            if t >= 1: pat[key][1] += wx * wy
            if t >= 1: struct[(t, tuple(p - q for p, q in zip(Sx, Sy)))] += 1
print(f"theta={th} s={s} K={K} AMAX={A}: tied & flat pairs {ntied}, conditional mass {float(tot):.3e}")
cum = F(0)
for t in sorted(law, reverse=True):
    cum += law[t]; law[t] = cum
for t in sorted(law):
    print(f"  P(excess >= {t} | tie_K, flat_K) = {float(law[t] / tot):.6f}")
for k, (m, m1, c) in sorted(pat.items()): print(f"  pattern {k}: n={c} mass share {float(m/tot):.4f}  P(excess>=1 | pattern) = {float(m1/m):.4f}")
print("  excess>=1 Z-walks (Z_1..Z_K):", struct.most_common(10))
