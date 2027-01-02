"""Potential test on the interior box graph.  delta = (3 - g) H - 3 c_d, c_d = 3^{d+} - 3^{d-}.
RR: delta' = delta / gbar exactly (v_p drops by 1).  Report, per step type and gap sign, the max gain of v_p(delta)
and of log_3 N(delta) over interior edges."""
import sys, math
from collections import defaultdict
from sm import *
D = int(sys.argv[1]); R2 = int(sys.argv[2])


def mul(a, b):
    p, q = a; r, s = b
    return (p * r - 3 * q * s, p * s + q * r - q * s)


def c(d): return 3 ** pos(d) - 3 ** neg(d)


def delta(s):
    d, p, q = s
    x = mul((3, -1), (p, q))
    return (x[0] - 3 * c(d), x[1])


def vp(z):
    if z == (0, 0): return 99
    v = 0
    while True:
        x, y = mulg(*z)
        if x % 3 or y % 3: return v
        z = (x // 3, y // 3); v += 1


df, pf = bfs(D, R2, True); db, pb = bfs(D, R2, False)
I = set(s for s in df if s in db and s != Z)
print("interior", len(I))
gv = defaultdict(lambda: -99); gn = defaultdict(lambda: -99.0); ex = {}
for s in I:
    ds = delta(s); v0 = vp(ds); n0 = norm(*ds)
    assert n0 > 0
    for e, ep in STEPS:
        t = step(s, e, ep)
        if t is None or t not in I: continue
        dt = delta(t); v1 = vp(dt); n1 = norm(*dt)
        key = ({(1, 1): 'RR', (0, 0): 'UU', (1, 0): 'RU', (0, 1): 'UR'}[(e, ep)], 'd>0' if s[0] > 0 else ('d=0' if s[0] == 0 else 'd<0'))
        if v1 - v0 > gv[key]: gv[key] = v1 - v0; ex[key] = (s, t)
        gn[key] = max(gn[key], math.log(n1 / n0, 3))
for k in sorted(gv): print(k, "max dv_p", gv[k], "max dlog3N", round(gn[k], 3), "example", ex[k])
