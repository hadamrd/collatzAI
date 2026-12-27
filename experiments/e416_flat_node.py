"""e416: Lemma L check (wall.md 6, I58).  D = D_K + 3^K R: the tail moves every Taylor coefficient of D' by v >= K, so a node
b with phi'_b(D_K) < K keeps its Gauss value and Weierstrass degree.  Hence E_H(K) != E_H  =>  F_K := (some node of D_K's
D'-tree has phi'_b(D_K) >= K).  Prints violations (must be 0), P(F_K) split by root/deep node, and E[|E_H(K)-E_H|].
Wrong variant that must fail: F'_K with threshold K+3 in place of K (violations expected).
Usage: python e416_flat_node.py THETA S NPAIRS [seed]
"""
import sys, random
th, s, N = float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]); seed = int(sys.argv[4]) if len(sys.argv) > 4 else 5
sys.argv = ['x', str(th), str(s), '0', '10']
exec(compile(open(__file__.replace('e416_flat_node.py', 'e414_fixed_word_envelope.py')).read().split('cases = [')[0], 'e414', 'exec'))
random.seed(seed)
def tree(S, Sp):
    EH = 0.0; nodes = []
    stack = [(c, s + 1) for c in range(3 ** (s + 1)) if c % 3 == 2 and vl(c + 1, s + 1) == s]
    while stack:
        c, l = stack.pop(); vs = jet(S, Sp, c); vd = [vs[k + 1] + vl(k + 1, 99) for k in range(J)]
        ph, deg = gauss(vd, l); nodes.append((l, ph))
        if deg >= 2 and l < LMAX: stack += [(c + t * 3 ** l, l + 1) for t in range(3)]
        else: EH += 3.0 ** (ph - l + s + 1)
    return EH, nodes
Ks = [3, 4, 5, 6, 7, 8, 10]; st = {K: [0, 0, 0, 0, 0.0, 0] for K in Ks}   # viol, F_K, F_K root-only, F_K deep, err, viol of wrong variant
n = 0
while n < N:
    w, wp = word(), word()
    if w[0] == wp[0]: continue
    n += 1; S, Sp = acc(w), acc(wp); E, _ = tree(S, Sp)
    for K in Ks:
        EK, nd = tree(S[:K], Sp[:K]); ch = abs(EK - E) > 1e-9
        F = any(ph >= K for l, ph in nd); Fw = any(ph >= K + 3 for l, ph in nd)
        fr = any(ph >= K for l, ph in nd if l == s + 1); fd = any(ph >= K for l, ph in nd if l > s + 1)
        a = st[K]; a[0] += ch and not F; a[1] += F; a[2] += fr; a[3] += fd; a[4] += abs(EK - E); a[5] += ch and not Fw
print(f"theta={th} s={s} N={N}")
print("  K  violations  P(F_K)     P(root flat) P(deep flat)  E|E_H(K)-E_H|  wrong-variant violations")
for K in Ks:
    a = st[K]; print(f" {K:2d}  {a[0]:6d}   {a[1]/N:.3e}  {a[2]/N:.3e}   {a[3]/N:.3e}   {a[4]/N:.3e}     {a[5]}")
