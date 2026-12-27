"""e415: locality of the D'-tree energy E_H (wall.md 6, CONJ H; I58).
For untied MC pairs (distinct first letters), compare E_H(full) with E_H(K) computed from the words truncated to K letters
(D_K = D mod 3^K).  If E[|E_H(K) - E_H|] decays geometrically in K uniformly as theta -> 1/2, the deep leaves are local and
E[E_H] reduces to a finite prefix enumeration plus a tail.  Also splits E_H into root-ball leaves (l = s+1) and deep leaves,
and reports the deep part conditioned on the number of returns to 0 of the difference walk Z_i = S_i - S'_i (i < 20).
Control: K = full length must give error 0.
Usage: python e415_leaf_locality.py THETA S NPAIRS [seed]
"""
import sys, random
from collections import defaultdict
th, s, N = float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]); seed = int(sys.argv[4]) if len(sys.argv) > 4 else 3
sys.argv = ['x', str(th), str(s), '0', '10']
exec(compile(open(__file__.replace('e415_leaf_locality.py', 'e414_fixed_word_envelope.py')).read().split('cases = [')[0], 'e414', 'exec'))
random.seed(seed)
def env2(S, Sp):
    root = deep = 0.0
    stack = [(c, s + 1) for c in range(3 ** (s + 1)) if c % 3 == 2 and vl(c + 1, s + 1) == s]
    while stack:
        c, l = stack.pop(); vs = jet(S, Sp, c); vd = [vs[k + 1] + vl(k + 1, 99) for k in range(J)]
        ph, deg = gauss(vd, l)
        if deg >= 2 and l < LMAX: stack += [(c + t * 3 ** l, l + 1) for t in range(3)]
        elif l == s + 1: root += 3.0 ** (ph - l + s + 1)
        else: deep += 3.0 ** (ph - l + s + 1)
    return root, deep
Ks = [3, 4, 5, 6, 8, 10, 13, 16]; err = defaultdict(float); neq = defaultdict(int); tot = rt = dp = 0.0
byret = defaultdict(lambda: [0, 0.0]); n = 0
while n < N:
    w, wp = word(), word()
    if w[0] == wp[0]: continue
    n += 1; S, Sp = acc(w), acc(wp); r0, d0 = env2(S, Sp); E = r0 + d0; tot += E; rt += r0; dp += d0
    ret = sum(S[i] == Sp[i] for i in range(20)); byret[min(ret, 3)][0] += 1; byret[min(ret, 3)][1] += d0
    for K in Ks + [len(S)]:
        a, b = env2(S[:K], Sp[:K]); e = abs(a + b - E); err[K] += e; neq[K] += e > 1e-9
L = len(S)
print(f"theta={th} s={s} N={N}: E[E_H]={tot/N:.3f}  root part {rt/N:.3f}  deep part {dp/N:.4f}")
print("  K   E|E_H(K)-E_H|   P(E_H(K) != E_H)")
for K in Ks + [L]: print(f" {K:3d}   {err[K]/N:.4e}      {neq[K]/N:.4e}" + ("   <- control (full length)" if K == L else ""))
print(" deep part by # returns of Z to 0 (i<20):", {k: (c, round(v / max(c, 1), 4)) for k, v in [(k, byret[k][1]) for k in sorted(byret)] for c in [byret[k][0]]})
