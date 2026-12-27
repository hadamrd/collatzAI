"""e419: Lemma H' check (wall.md 7.1).  A common prefix c_1..c_k prepended to an untied pair gives D_full = 3^k h^T D_u.
Claim: sup_r X_r(prefix + pair) <= C 3^k E_H(pair)  (same C as Lemma H).  Tests k = 1, 2, 3 with random prefixes on charged MC
pairs and on the forced near-triple constructions.  Wrong variant that must fail: the same bound without the 3^k factor.
Usage: python e419_prefix_envelope.py THETA NMC RMAX [seed]
"""
import sys, random
th, _nmc, R = sys.argv[1], sys.argv[2], int(sys.argv[3]); seed = int(sys.argv[4]) if len(sys.argv) > 4 else 11
sys.argv = ['x', th, '1', '0', str(R)]
exec(compile(open(__file__.replace('e419_prefix_envelope.py', 'e414_fixed_word_envelope.py')).read().split('cases = [')[0], 'e414', 'exec'))
NMC = int(_nmc); random.seed(seed)
cases = [([7,2,5,4,3,1,6,1,1,2,1], [1,4,7,9,9,2,5,7,4,6,2]), ([1,4,7,9,3,2,5,5,5,2,2], [7,2,5,4,9,1,2,1,1,6,1])]
n = 0
while len(cases) < 14 and n < NMC:
    w, wp = word(), word(); n += 1
    if w[0] == wp[0]: continue
    S, Sp = acc(w), acc(wp)
    if any(charged(S, Sp, g, s + 2) for g in range(3 ** (s + 1)) if g % 3 == 2 and vl(g + 1, s + 1) == s): cases.append((w, wp))
worst, worst_wrong = 0, 0
for w, wp in cases:
    EH = envelope(acc(w), acc(wp))[0]
    for k in (1, 2, 3):
        pre = [random.choice([1, 1, 2, 2, 3, 4]) for _ in range(k)]
        X = max(profile(acc(pre + w), acc(pre + wp)).values())
        worst = max(worst, X / (3 ** k * EH)); worst_wrong = max(worst_wrong, X / EH)
        print(f" k={k} prefix={pre} supX={X:.1f}  E_H(pair)={EH:.0f}  X/(3^k E_H)={X/(3**k*EH):.3f}  X/E_H={X/EH:.3f}")
print(f"max X/(3^k E_H) = {worst:.3f}   wrong variant max X/E_H = {worst_wrong:.3f} (should exceed the Lemma H constant 0.5)")
