"""e442: termination of the Collatz string rewriting systems S_d (e440) by affine matrix interpretations
(Endrullis-Waldmann-Zantema style) found with z3, plus loop detection, for d = +1 and d = -1 (pointwise_plan.md section 4).
S_d: 0R -> R ; x1R -> x H R (x in {0,1}; H = C for d = +1 (carry-in 2), H = B for d = -1 (carry-in 1)) ;
d H_c -> H_c' b with 3d + c = b + 2c' ; LA -> L, LB -> L1, LC -> L10.  S_{+1} terminates on L bin(n) R for all n iff
Collatz; S_{-1} loops from L101R (5 -> 7 -> 10 -> 5).
Interpretation: each symbol a -> (M_a in N^{dxd}, v_a in N^d), string = composition; rule l -> r is weakly decreasing if
M_l >= M_r and v_l >= v_r entrywise, strictly if moreover (v_l)_0 > (v_r)_0; monotone because M_a[0][0] >= 1.
Rule removal: repeatedly find an interpretation with all remaining rules weak and >= 1 strict; drop the strict ones.
Wrong variant that must fail: the looping system ab -> ba, ba -> ab (no proof may be found).
Loop check: from every L bin(n) R, n <= NLOOP, simulate the subsystem (finish-head-first strategy), and report a repeated
string (a genuine non-termination witness) if one is reached.
Usage: python e442_matrix_termination.py MODE [DIM] [BOUND]   MODE = test | remove1 | full
"""
import sys, itertools
import z3
DIM = int(sys.argv[2]) if len(sys.argv) > 2 else 2; BOUND = int(sys.argv[3]) if len(sys.argv) > 3 else 3
H = {0: 'A', 1: 'B', 2: 'C'}
def system(d):
    cin = 2 if d == 1 else 1
    r = [('0R', 'R'), ('01R', '0' + H[cin] + 'R'), ('11R', '1' + H[cin] + 'R')]
    for dg in (0, 1):
        for c in (0, 1, 2):
            t = 3 * dg + c; r.append((str(dg) + H[c], H[t // 2] + str(t % 2)))
    return r + [('LA', 'L'), ('LB', 'L1'), ('LC', 'L10')]
def interp_expr(word, M, v):
    # composition [a1]([a2](...[an](x))): matrix = M_a1 ... M_an, vector = v_a1 + M_a1 v_a2 + M_a1 M_a2 v_a3 + ...
    Mt = [[1 if i == j else 0 for j in range(DIM)] for i in range(DIM)]; vt = [0] * DIM
    for a in word:
        vt = [vt[i] + sum(Mt[i][k] * v[a][k] for k in range(DIM)) for i in range(DIM)]
        Mt = [[sum(Mt[i][k] * M[a][k][j] for k in range(DIM)) for j in range(DIM)] for i in range(DIM)]
    return Mt, vt
def find(rules, timeout=60000):
    syms = sorted(set(''.join(l + r for l, r in rules)))
    M = {a: [[z3.Int(f'M_{a}_{i}_{j}') for j in range(DIM)] for i in range(DIM)] for a in syms}
    v = {a: [z3.Int(f'v_{a}_{i}') for i in range(DIM)] for a in syms}
    s = z3.Solver(); s.set('timeout', timeout)
    for a in syms:
        for i in range(DIM):
            s.add(v[a][i] >= 0, v[a][i] <= BOUND)
            for j in range(DIM): s.add(M[a][i][j] >= 0, M[a][i][j] <= BOUND)
        s.add(M[a][0][0] >= 1)
    strict = []
    for idx, (l, r) in enumerate(rules):
        Ml, vl = interp_expr(l, M, v); Mr, vr = interp_expr(r, M, v)
        for i in range(DIM):
            s.add(vl[i] >= vr[i])
            for j in range(DIM): s.add(Ml[i][j] >= Mr[i][j])
        b = z3.Bool(f'strict_{idx}'); s.add(b == (vl[0] > vr[0])); strict.append(b)
    s.add(z3.Or(strict))
    if s.check() != z3.sat: return None
    m = s.model(); return [i for i, b in enumerate(strict) if z3.is_true(m.eval(b))]
def prove(rules):
    rules = list(rules); steps = []
    while rules:
        st = find(rules)
        if st is None: return False, steps, rules
        steps.append([rules[i] for i in st]); rules = [r for i, r in enumerate(rules) if i not in st]
    return True, steps, []
def loops(rules, NLOOP=60, cap=20000):
    for n in range(1, NLOOP + 1):
        s = 'L' + bin(n)[2:] + 'R'; seen = set()
        for _ in range(cap):
            if s in seen: return n
            seen.add(s)
            hits = [(s.find(a), a, b) for a, b in rules if a in s]
            if not hits: break
            hits.sort(key=lambda h: (not any(x in h[1] for x in 'ABC'), h[0])); i, a, b = hits[0]
            s = s[:i] + b + s[i + len(a):]
    return None
mode = sys.argv[1]
if mode == 'test':
    print('control (must prove): ', prove([('aa', 'a')])[0], prove([('ab', 'b'), ('ba', 'a')])[0])
    print('wrong variant (must NOT prove):', prove([('ab', 'ba'), ('ba', 'ab')])[0])
elif mode == 'remove1':
    for d in (1, -1):
        S = system(d)
        for i, rule in enumerate(S):
            sub = S[:i] + S[i + 1:]; ok, steps, left = prove(sub); lp = loops(sub)
            print(f"d={d:+d} dim={DIM} bound={BOUND}: drop {rule[0]}->{rule[1]:5s}: proof {ok!s:5s} ({len(steps)} rounds)  loop from n={lp}", flush=True)
elif mode == 'full':
    for d in (1, -1):
        ok, steps, left = prove(system(d)); print(f"d={d:+d} dim={DIM} bound={BOUND}: full system proof {ok}; rules left unremoved: {left}; loop from n={loops(system(d))}")
