"""e427: p-adic root repulsion for D' (wall.md 7.8).  For untied MC pairs, walk the D'-tree of shell s (split while the
Weierstrass degree of D' is >= 2) and record the deepest node with degree >= 2, depth d = l - (s+1) (d = -1: none).
Repulsion (generic random analytic functions): P(d >= k+1 | d >= k) ~ 1/9; no repulsion ~ 1/3.  With the subtree weight 3^sigma
(wall 6), CONJ H's deep part converges iff the ratio < 1/3.  Control: the same statistic for D itself (e410 saw ~1/8).
e427b (env PATTERN=1): for deep pairs (d >= 0) vs all pairs, record the fraction of the first 12 partial-sum differences
Z_i = S_i - S'_i with Z_i = 0 mod 6 (near-tied), the number of exact ties Z_i = 0, and v3 of the first letter difference.
e427c (env IS=1): importance sampling on first letters a = b mod 6, a != b (all deep pairs have it: 23/23 at theta=1/2,
s=1); weight w(a) = P(b = a mod 6, b != a); reports P(d >= k | a != b) = E[w 1{d>=k}] / P(a != b) and the ratios.
Env DUMP=k (with IS=1): print every pair with d >= k (letters, Z, the deepest centre).
Usage: python e427_dprime_repulsion.py THETA S NPAIRS [seed]
"""
import sys, random
from collections import Counter
th, s, N = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); seed = int(sys.argv[4]) if len(sys.argv) > 4 else 21
sys.argv = ['x', th, str(s), '0', '10']
exec(compile(open(__file__.replace('e427_dprime_repulsion.py', 'e414_fixed_word_envelope.py')).read().split('cases = [')[0], 'e414', 'exec'))
random.seed(seed); LMAX2 = s + 12
LASTC = [None]
def deepest(S, Sp, deriv):
    best = -1
    stack = [(c, s + 1) for c in range(3 ** (s + 1)) if c % 3 == 2 and vl(c + 1, s + 1) == s]
    while stack:
        c, l = stack.pop(); vs = jet(S, Sp, c)
        vd = [vs[k + 1] + vl(k + 1, 99) for k in range(J)] if deriv else vs
        ph, deg = gauss(vd, l)
        if deg >= 2:
            if l - (s + 1) > best: LASTC[0] = (c, l)
            best = max(best, l - (s + 1))
            if l < LMAX2: stack += [(c + t * 3 ** l, l + 1) for t in range(3)]
    return best
import os
PAT = os.environ.get('PATTERN') == '1'; patA, patD = Counter(), Counter(); first6 = Counter(); tieA, tieD = Counter(), Counter()
hd, hD = Counter(), Counter(); n = 0
ISM = os.environ.get('IS') == '1'; DUMPK = int(os.environ['DUMP']) if 'DUMP' in os.environ else None; thf = float(th); wsum = Counter(); Pab = 1 - (1 - thf) / (1 + thf)
def pw(b): return (1 - thf) * thf ** (b - 1)
while n < N:
    w, wp = word(), word()
    if ISM:
        a = w[0]; cands = [b for b in range(a % 6 if a % 6 else 6, 400, 6) if b != a]; ws = [pw(b) for b in cands]; tot = sum(ws)
        wp[0] = random.choices(cands, weights=ws)[0]
        S, Sp = acc(w), acc(wp); dd = deepest(S, Sp, True); n += 1
        if DUMPK is not None and dd >= DUMPK:
            Z = [S[i] - Sp[i] for i in range(10)]
            print(f"DUMP d={dd} w={w[:8]} w'={wp[:8]} Z={Z} Zmod18={[z % 18 for z in Z]} centre h={LASTC[0][0]} (mod 3^{LASTC[0][1]})", flush=True)
        for k in range(0, 12):
            if dd >= k: wsum[k] += tot
        continue
    if w[0] == wp[0]: continue
    n += 1; S, Sp = acc(w), acc(wp); dd = deepest(S, Sp, True); hd[dd] += 1
    if not PAT: hD[deepest(S, Sp, False)] += 1
    else:
        Z = [S[i] - Sp[i] for i in range(12)]; m6 = sum(1 for z in Z if z % 6 == 0); t0 = sum(1 for z in Z if z == 0)
        patA[m6] += 1; tieA[t0] += 1
        if dd >= 0: patD[m6] += 1; tieD[t0] += 1; first6[(w[0] - wp[0]) % 6 == 0] += 1
def report(h, name):
    tail = {k: sum(v for kk, v in h.items() if kk >= k) for k in range(0, 10)}
    print(f" {name}: counts of deepest deg>=2 depth: {dict(sorted(h.items()))}")
    print("   P(d>=k):", {k: f"{tail[k]/N:.2e}" for k in tail if tail[k]}, " ratios:", {k: round(tail[k + 1] / tail[k], 3) for k in tail if tail.get(k + 1)})
print(f"theta={th} s={s} N={N}")
if ISM:
    est = {k: wsum[k] / N / Pab for k in sorted(wsum)}; cnt = None
    print(" IS: P(d>=k | untied):", {k: f"{v:.3e}" for k, v in est.items()}, " ratios:", {k: round(est[k + 1] / est[k], 4) for k in est if k + 1 in est})
    sys.exit()
report(hd, "D'")
if not PAT: report(hD, "D (control)")
else:
    nd = sum(patD.values()); print(f" deep pairs: {nd}; first letters a = b mod 6 among deep: {dict(first6)}")
    print("  #(Z_i = 0 mod 6, i<12): all  ", {k: round(v / n, 4) for k, v in sorted(patA.items())})
    print("                          deep ", {k: round(v / max(nd, 1), 4) for k, v in sorted(patD.items())})
    print("  #(Z_i = 0, i<12):       all  ", {k: round(v / n, 4) for k, v in sorted(tieA.items())})
    print("                          deep ", {k: round(v / max(nd, 1), 4) for k, v in sorted(tieD.items())})
