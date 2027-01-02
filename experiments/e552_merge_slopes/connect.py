"""Is the steep cycle C_m = (RR)^m RU UR at base gap d0 INTERIOR (reachable from (0,0) and co-reachable)?
Sources: ladder nodes (d, 0), d != 0, which are interior by Theorem 1 (explicit ladder walks).
Bidirectional BFS in the gap band [d0 - W, d0 + W] (|d| >= 1 throughout), box |H|^2 <= R2 * 9^|d|, pruning by the
N1 admissibility conditions (necessary for interior, so pruning loses nothing of the interior).
  forward : from ladder nodes to the cycle state s0 (gives reachability of s0)
  second  : forward from s0 to ladder nodes (gives co-reachability of s0)
On success, prints explicit full atoms E . C^k . X (ladder in, band path, k cycles, band path, ladder out) and
re-verifies them from scratch with check_families.check_pair (exact, word level).
Usage: connect.py m d0 W R2 MAXSTATES"""
import sys
from collections import deque
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from sm import step, back, norm, Z, STEPS
from steep import cycle_states
from cyc import F, pos
import check_families as CF

m, d0, W, R2, MAXS = map(int, sys.argv[1:6])
word = ['RR'] * m + ['RU', 'UR']
st = cycle_states(d0, word)
d, G = st[0]
H = G * (F(3) ** pos(d))
s0 = (d, int(H.a), int(H.b))
print("cycle base state s0 =", s0, " |H|^2 =", norm(s0[1], s0[2]), " 9^|d| =", 9 ** abs(d))
SM = {'RR': (1, 1), 'UU': (0, 0), 'RU': (1, 0), 'UR': (0, 1)}
# check the cycle in integer arithmetic
s = s0
for t in word: s = step(s, *SM[t]); assert s is not None
assert s == s0, "cycle does not close in integer arithmetic"


def adm(s):
    d, p, q = s
    if p % 2 or q % 2: return False
    if d == 0: return False
    h0, h1 = p // 2, q // 2
    rb, rp = h0 % 3, (h0 + 2 * h1) % 3
    bad = 2 if d > 0 else 1
    return rb != bad and rp != bad


def ok(s):
    return s is not None and abs(s[0] - d0) <= W and s[0] != 0 and adm(s) and norm(s[1], s[2]) <= R2 * 9 ** abs(s[0])


def search(starts, goal_test, fwd):
    par = {x: None for x in starts}; qu = deque(starts)
    while qu and len(par) < MAXS:
        x = qu.popleft()
        if goal_test(x): return x, par
        for e, ep in STEPS:
            y = step(x, e, ep) if fwd else back(x, e, ep)
            if ok(y) and y not in par:
                par[y] = (x, e, ep); qu.append(y)
    return None, par


lad = [(dd, 0, 0) for dd in range(d0 - W, d0 + W + 1) if dd != 0]
hit, par = search(lad, lambda x: x == s0, True)
print("reach s0 from a ladder node:", hit is not None, " states explored", len(par))
fw = None
if hit is not None:
    fw = []; x = hit
    while par[x] is not None:
        x0, e, ep = par[x]; fw.append((e, ep)); x = x0
    fw = fw[::-1]; src = x
    print("  from ladder node", src, "length", len(fw))
ladset = set(lad)
hit2, par2 = search([s0], lambda x: x in ladset, True)
print("co-reach: s0 -> a ladder node:", hit2 is not None, " states explored", len(par2))
bw = None
if hit2 is not None:
    bw = []; x = hit2
    while par2[x] is not None:
        x0, e, ep = par2[x]; bw.append((e, ep)); x = x0
    bw = bw[::-1]; dst = hit2
    print("  to ladder node", dst, "length", len(bw))


def ladder_to(dd):
    """step-pair word (0,0) -> (dd, 0) along the ladder."""
    up = 'RU' if dd > 0 else 'UR'
    return ' '.join([up + ' UU RR'] * abs(dd))


def ladder_from(dd):
    """(dd, 0) -> (0,0): down moves with null block, last one bare."""
    dn = 'UR' if dd > 0 else 'RU'
    return ' '.join([dn + ' UU RR'] * (abs(dd) - 1) + [dn])


if fw is not None and bw is not None:
    N = {(1, 1): 'RR', (0, 0): 'UU', (1, 0): 'RU', (0, 1): 'UR'}
    for k in (0, 1, 2, 5, 10, 30):
        full = ladder_to(src[0]) + ' ' + ' '.join(N[x] for x in fw) + ' ' + ' '.join(word * k) + ' ' + \
            ' '.join(N[x] for x in bw) + ' ' + ladder_from(dst[0])
        p, q = CF.parse(' '.join(full.split()))
        r = CF.check_pair(p, q)
        a, b = r[4]
        print(f"  atom k={k}: merged(paths) {r[0]} merged(words) {r[1]} irreducible {r[2]} maxgap {r[3]} "
              f"content ({a},{b}) b/a = {b/a:.4f}")
