"""e427: p-adic root repulsion for D' (wall.md 7.8).  For untied MC pairs, walk the D'-tree of shell s (split while the
Weierstrass degree of D' is >= 2) and record the deepest node with degree >= 2, depth d = l - (s+1) (d = -1: none).
Repulsion (generic random analytic functions): P(d >= k+1 | d >= k) ~ 1/9; no repulsion ~ 1/3.  With the subtree weight 3^sigma
(wall 6), CONJ H's deep part converges iff the ratio < 1/3.  Control: the same statistic for D itself (e410 saw ~1/8).
Usage: python e427_dprime_repulsion.py THETA S NPAIRS [seed]
"""
import sys, random
from collections import Counter
th, s, N = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); seed = int(sys.argv[4]) if len(sys.argv) > 4 else 21
sys.argv = ['x', th, str(s), '0', '10']
exec(compile(open(__file__.replace('e427_dprime_repulsion.py', 'e414_fixed_word_envelope.py')).read().split('cases = [')[0], 'e414', 'exec'))
random.seed(seed); LMAX2 = s + 12
def deepest(S, Sp, deriv):
    best = -1
    stack = [(c, s + 1) for c in range(3 ** (s + 1)) if c % 3 == 2 and vl(c + 1, s + 1) == s]
    while stack:
        c, l = stack.pop(); vs = jet(S, Sp, c)
        vd = [vs[k + 1] + vl(k + 1, 99) for k in range(J)] if deriv else vs
        ph, deg = gauss(vd, l)
        if deg >= 2:
            best = max(best, l - (s + 1))
            if l < LMAX2: stack += [(c + t * 3 ** l, l + 1) for t in range(3)]
    return best
hd, hD = Counter(), Counter(); n = 0
while n < N:
    w, wp = word(), word()
    if w[0] == wp[0]: continue
    n += 1; S, Sp = acc(w), acc(wp); hd[deepest(S, Sp, True)] += 1; hD[deepest(S, Sp, False)] += 1
def report(h, name):
    tail = {k: sum(v for kk, v in h.items() if kk >= k) for k in range(0, 10)}
    print(f" {name}: counts of deepest deg>=2 depth: {dict(sorted(h.items()))}")
    print("   P(d>=k):", {k: f"{tail[k]/N:.2e}" for k in tail if tail[k]}, " ratios:", {k: round(tail[k + 1] / tail[k], 3) for k in tail if tail.get(k + 1)})
print(f"theta={th} s={s} N={N}")
report(hd, "D'"); report(hD, "D (control)")
