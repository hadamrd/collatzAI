"""Best-first search for reach / co-reach witnesses of a steep-cycle state (no box; admissibility pruning only).
co-reach: forward steps from s0 to (0,0);  reach: backward steps from s0 to (0,0).  Priority log3 N(H) + A |d|.
On success the full atom  R . C^k . X  is re-verified exactly at the word level (check_families.check_pair).
Usage: bestfirst.py m|WORD d0 A MAXSTATES   (WORD like RR.RR.RU.RR.UR)"""
import sys, math, heapq
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from sm import step, back, norm, Z, STEPS
from steep import cycle_states
from cyc import F, pos
import check_families as CF

m, d0 = sys.argv[1], int(sys.argv[2]); A = float(sys.argv[3]); MAXS = int(sys.argv[4])
word = ['RR'] * int(m) + ['RU', 'UR'] if m.isdigit() else m.split('.')
d, G = cycle_states(d0, word)[0]
H = G * (F(3) ** pos(d)); s0 = (d, int(H.a), int(H.b))
SM = {'RR': (1, 1), 'UU': (0, 0), 'RU': (1, 0), 'UR': (0, 1)}
NM = {v: k for k, v in SM.items()}


def adm(s):
    d, p, q = s
    if p % 2 or q % 2: return False
    if d == 0: return True
    h0, h1 = p // 2, q // 2
    rb, rp = h0 % 3, (h0 + 2 * h1) % 3
    bad = 2 if d > 0 else 1
    return rb != bad and rp != bad


def pri(s): return math.log(norm(s[1], s[2]) + 1, 3) + A * abs(s[0])


def search(fwd):
    par = {s0: None}; hp = [(pri(s0), 0, s0)]; cnt = 0
    while hp and len(par) < MAXS:
        _, _, x = heapq.heappop(hp)
        for e, ep in STEPS:
            y = step(x, e, ep) if fwd else back(x, e, ep)
            if y is None or y in par or not adm(y): continue
            par[y] = (x, e, ep)
            if y == Z:
                path = []; z = y
                while par[z] is not None:
                    z0, e1, ep1 = par[z]; path.append((e1, ep1)); z = z0
                return path[::-1] if fwd else path, len(par)
            cnt += 1; heapq.heappush(hp, (pri(y), cnt, y))
    return None, len(par)


co, n1 = search(True)
print("s0 =", s0, " co-reach witness:", None if co is None else len(co), "(explored", n1, ")", flush=True)
re, n2 = search(False)
print("       reach witness:", None if re is None else len(re), "(explored", n2, ")", flush=True)
if co and re:
    # re: steps from (0,0) to s0 (backward search path listed from s0 outward -> reverse order of application)
    tr = [Z]
    for e, ep in re: tr.append(step(tr[-1], e, ep))
    assert tr[-1] == s0, "reach witness replay failed"
    import json, os
    fn = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'witnesses.json')
    W = json.load(open(fn)) if os.path.exists(fn) else {}
    W[' '.join(word) + ' @ ' + str(d0)] = {'d0': d0, 'cycle': word, 'reach': [NM[x] for x in re],
                                           'coreach': [NM[x] for x in co]}
    json.dump(W, open(fn, 'w'), indent=0)
    print(" reach  word:", ' '.join(NM[x] for x in re))
    print(" cycle  word:", ' '.join(word))
    print(" co-reach word:", ' '.join(NM[x] for x in co))
    for k in (0, 1, 2, 5, 10, 40):
        full = ' '.join(NM[x] for x in re) + ' ' + ' '.join(word * k) + ' ' + ' '.join(NM[x] for x in co)
        p, q = CF.parse(' '.join(full.split()))
        r = CF.check_pair(p, q); a, b = r[4]
        print(f"  k={k:2d}: merged(paths) {r[0]} merged(words) {r[1]} irreducible(no (0,0) inside) {r[2]} "
              f"maxgap {r[3]} content ({a},{b}) b/a = {b}/{a} = {b/a:.4f}")
