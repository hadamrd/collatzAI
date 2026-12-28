r"""e443: the d = -1 control on the Yolcu-Aaronson-Heule mixed binary/ternary system T (arXiv:2105.14697, section 3-4.3).
Symbols (ASCII): f t 0 1 2 < >. Semantics read left to right from '<' = 1: f(x)=2x, t(x)=2x+1, c(x)=3x+c, '>' = end.
T_{+1}: f> -> > ; t> -> 2> ; f0->0f f1->0t f2->1f t0->1t t1->2f t2->2t ; <0-><t <1-><ff <2-><ft.   (YAH's T, 11 rules)
T_{-1}: identical except t> -> 1>  ((2x+1) -> 3x+1 = (3n-1)/2): Collatz on the negatives, which has the cycles 5, 17.
Claims checked:
 (a) semantics: every rule preserves the value up to the intended map (exact integers, all strings of length <= 6);
 (b) T_{-1} has a genuine loop (a repeated string under rewriting from <bin(5)>);
 (c) remove-one table: for each rule r, a natural affine matrix interpretation (dim D, entries 0..V) proving
     T_d \ {r} terminating (iterated rule removal), and separately a loop search; YAH Table 5 reports all 11 of T_{+1}.
 (d) necessary condition (PROVED, below): any weakly monotone interpretation proving T_{+1} must have NOT([2>] >= [1>]).
     Proof: if [2>] >= [1>], then [u t> v] > [u 2> v] >= [u 1> v] in every context, so the same interpretation
     orients T_{-1}, contradicting (b). Checked on every proof found in (c) that contains t>->2> as a strict/weak rule.
Wrong variant (must fail): an interpretation search on T_{-1} itself (it loops) must find no proof.
Max rule length 3, so with V <= 15 and D <= 4 all intermediate values are < 4^2*15^3*4 < 2^20: no wraparound.
Usage: python e443_T_minus1_control.py MODE [D] [V]    MODE = sem | table | full
"""
import sys, itertools, random
import z3
D = int(sys.argv[2]) if len(sys.argv) > 2 else 2; V = int(sys.argv[3]) if len(sys.argv) > 3 else 3
AUX = [('f0', '0f'), ('f1', '0t'), ('f2', '1f'), ('t0', '1t'), ('t1', '2f'), ('t2', '2t')]
BND = [('<0', '<t'), ('<1', '<ff'), ('<2', '<ft')]
def system(d): return [('f>', '>'), ('t>', '2>' if d == 1 else '1>')] + AUX + BND
def val(s):
    x = None
    for a in s:
        if a == '<': x = 1
        elif a == 'f': x = 2 * x
        elif a == 't': x = 2 * x + 1
        elif a in '012': x = 3 * x + int(a)
    return x
def syr(n, d): return n // 2 if n % 2 == 0 else (3 * n + d) // 2
def check_sem(d):
    bad = 0
    for L in range(0, 6):
        for w in itertools.product('ft012', repeat=L):
            s = '<' + ''.join(w) + '>'
            for l, r in system(d):
                i = s.find(l)
                while i >= 0:
                    s2 = s[:i] + r + s[i + len(l):]; ok = (val(s2) == (syr(val(s), d) if l in ('f>', 't>') else val(s)))
                    bad += not ok; i = s.find(l, i + 1)
    return bad
def canon(n): return '<' + ''.join('f' if b == '0' else 't' for b in bin(n)[3:]) + '>'
def find_loop(rules, NMAX=80, cap=4000, tries=3, seed=1):
    rnd = random.Random(seed)
    for n in range(1, NMAX + 1):
        for _ in range(tries):
            s = canon(n); seen = {s}
            for _ in range(cap):
                hits = [(i, l, r) for l, r in rules for i in [s.find(l)] if i >= 0]
                if not hits: break
                i, l, r = rnd.choice(hits); s = s[:i] + r + s[i + len(l):]
                if s in seen: return n
                seen.add(s)
    return None
def mat(word, M, v):
    Mt = [[int(i == j) for j in range(D)] for i in range(D)]; vt = [0] * D  # python ints or z3 BV, same code
    for a in word:          # left-to-right composition: x -> M_a x + v_a applied in order (consistent; reversal-invariant)
        vt = [sum(M[a][i][k] * vt[k] for k in range(D)) + v[a][i] for i in range(D)]
        Mt = [[sum(M[a][i][k] * Mt[k][j] for k in range(D)) for j in range(D)] for i in range(D)]
    return Mt, vt
def find(rules, timeout=300000):
    syms = sorted(set(''.join(l + r for l, r in rules)))
    # bitvectors (bit-blasted to SAT); BW = 20 bits holds every product of <= 3 matrices with entries <= V (no overflow)
    BW = 20
    M = {a: [[z3.BitVec(f'M{a}{i}{j}', BW) for j in range(D)] for i in range(D)] for a in syms}
    v = {a: [z3.BitVec(f'v{a}{i}', BW) for i in range(D)] for a in syms}
    s = z3.SolverFor('QF_BV'); s.set('timeout', timeout)
    for a in syms:
        s.add(z3.UGE(M[a][0][0], 1))
        for i in range(D):
            s.add(z3.ULE(v[a][i], V))
            for j in range(D): s.add(z3.ULE(M[a][i][j], V))
    strict = []
    for idx, (l, r) in enumerate(rules):
        Ml, vl = mat(l, M, v); Mr, vr = mat(r, M, v)
        for i in range(D):
            s.add(z3.UGE(vl[i], vr[i]))
            for j in range(D): s.add(z3.UGE(Ml[i][j], Mr[i][j]))
        b = z3.Bool(f's{idx}'); s.add(b == z3.UGT(vl[0], vr[0])); strict.append(b)
    s.add(z3.Or(strict)); res = s.check()
    if res != z3.sat: return None, str(res)
    m = s.model(); ev = lambda e: m.eval(e).as_long()
    Mv = {a: [[ev(M[a][i][j]) for j in range(D)] for i in range(D)] for a in syms}; vv = {a: [ev(v[a][i]) for i in range(D)] for a in syms}
    return ([i for i, b in enumerate(strict) if z3.is_true(m.eval(b))], (Mv, vv)), 'sat'
def ge(w1, w2, interp):
    Mv, vv = interp; A, a = mat(w1, Mv, vv); B, b = mat(w2, Mv, vv)
    return all(a[i] >= b[i] for i in range(D)) and all(A[i][j] >= B[i][j] for i in range(D) for j in range(D))
def prove(rules):
    rules = list(rules); rounds = []
    while rules:
        out, st = find(rules)
        if out is None: return False, rounds, st
        idx, interp = out
        rounds.append(([rules[i] for i in idx], interp, [r for r in rules]))
        rules = [r for i, r in enumerate(rules) if i not in idx]
    return True, rounds, 'proved'
mode = sys.argv[1]
if mode == 'sem':
    print('semantic violations d=+1:', check_sem(1), ' d=-1:', check_sem(-1))
    print('loop in T_{-1} from n =', find_loop(system(-1)), '; loop in T_{+1} (n<=80):', find_loop(system(1)))
elif mode in ('table', 'full'):
    for d in (1, -1):
        S = system(d); cases = [(None, S)] if mode == 'full' else [(r, [x for x in S if x != r]) for r in S]
        for r, sub in cases:
            ok, rounds, st = prove(sub); lp = find_loop(sub)
            nec = ''
            if ok and d == 1 and ('t>', '2>') in sub:  # meaningful only where T_{-1} minus the same rule loops
                # the round in which t>->2> is still present: its interpretation must not have [2>] >= [1>]
                # per round containing t>->2>: 'blk' = [2>] not >= [1>] (this round cannot be transferred to T_{-1});
                # 'tr' = transferable; 'free' = symbol 1 absent from the round (it can be interpreted to transfer).
                tags = []
                for _, it, present in rounds:
                    if ('t>', '2>') not in present: continue
                    if '1' not in it[0]: tags.append('free')
                    else: tags.append('blk' if not ge('2>', '1>', it) else 'tr')
                nec = ' rounds: ' + ','.join(tags) + (' -> proof is sign-aware' if 'blk' in tags else ' -> transfers to T_{-1}')
            tag = 'full' if r is None else f'drop {r[0]}->{r[1]}'
            print(f"d={d:+d} D={D} V={V} {tag:14s}: proof {ok!s:5s} [{st}, {len(rounds)} rounds]  loop n={lp}{nec}", flush=True)
