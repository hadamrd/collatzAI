"""Checks of Theorem 2 (the potential bound) on ALL atoms (elements of B0) of length n <= NMAX at E1.
For every atom: (i) every interior delta = (3-g)H - 3c_d is a nonzero element of 2Z[g];
(ii) RR steps divide N(delta) by exactly 3; (iii) every non-RR interior step has log3 N(delta')/N(delta) <= gain
bound (UU: 1 + 2|d|; RU at d>=0 and UR at d<=0: log3 12; RU at d<0 and UR at d>0: 2 log3(1+3^|d|) - 1);
(iv) a <= (b + r - 2)(2D + 1) + r - 1  (r = #RU = #UR, D = max|gap|), and a <= 4b^2 - b - 3.
Also reports how tight (iv) is and the atom count by length (vs 342 atoms with T = n + 1 <= 15 in the course).
WRONG VARIANT: the same telescoping with the far-out gain 1 per non-RR step, a <= (b + r - 2) + r - 1, must fail.
Usage: python3 check_bound.py NMAX"""
import sys, math
from collections import Counter
from sm import step, Z, STEPS, pos, neg, norm

NMAX = int(sys.argv[1])


def mul(a, b):
    p, q = a; r, s = b
    return (p * r - 3 * q * s, p * s + q * r - q * s)


def c(d): return 3 ** pos(d) - 3 ** neg(d)


def delta(s):
    d, p, q = s
    x = mul((3, -1), (p, q))
    return (x[0] - 3 * c(d), x[1])


def gainbound(d, e, ep):
    if (e, ep) == (0, 0): return 1 + 2 * abs(d)
    if (e, ep) == (1, 0): return math.log(12, 3) if d >= 0 else 2 * math.log(1 + 3 ** abs(d), 3) - 1
    if (e, ep) == (0, 1): return math.log(12, 3) if d <= 0 else 2 * math.log(1 + 3 ** abs(d), 3) - 1


atoms = []


def dfs(s, w, n):
    if len(w) >= NMAX: return
    for e, ep in STEPS:
        t = step(s, e, ep)
        if t is None: continue
        if t == Z:
            if len(w) >= 1: atoms.append(w + [(e, ep)])
            continue
        dfs(t, w + [(e, ep)], n)


for e, ep in ((1, 0), (0, 1)):
    dfs(step(Z, e, ep), [(e, ep)], 0)
print("atoms with n <=", NMAX, ":", len(atoms), " by n:", sorted(Counter(len(w) for w in atoms).items()))
bad = 0; worst = 0.0; naive_fail = 0; cnt_T15 = 0
for w in atoms:
    n = len(w)
    if n + 1 <= 15: cnt_T15 += 1
    st = Z; traj = [Z]
    for e, ep in w: st = step(st, e, ep); traj.append(st)
    assert traj[-1] == Z and all(t != Z for t in traj[1:-1])
    a = sum(e for e, ep in w); b = n - a
    r = sum(1 for x in w if x == (1, 0)); assert r == sum(1 for x in w if x == (0, 1))
    D = max(abs(t[0]) for t in traj)
    for j in range(1, n):
        dl = delta(traj[j]); N0 = norm(*dl)
        if N0 == 0 or dl[0] % 2 or dl[1] % 2: bad += 1
        if j < n - 1:
            e, ep = w[j]; dl2 = delta(traj[j + 1]); N1 = norm(*dl2)
            if (e, ep) == (1, 1):
                if N1 * 3 != N0: bad += 1
            else:
                gb = gainbound(traj[j][0], e, ep)
                if math.log(N1 / N0, 3) > gb + 1e-12: bad += 1
    bound = (b + r - 2) * (2 * D + 1) + r - 1
    if a > bound or a > 4 * b * b - b - 3: bad += 1
    worst = max(worst, a / bound)
    if a > (b + r - 2) + r - 1: naive_fail += 1   # wrong variant: far-out gain 1 per non-RR step
print("violations of (i)-(iv):", bad, "   max a/bound:", round(worst, 4))
print("atoms with T <= 15:", cnt_T15, "(course: 342)")
print("WRONG VARIANT (gain 1) violated by", naive_fail, "atoms (must be > 0)")
