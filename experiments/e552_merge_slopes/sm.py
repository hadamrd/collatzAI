"""exact step machine at E1 (g^2 = -g - 3), states (d, p, q) with H = 3^{d+} G = p + q g in Z[g]."""
from collections import deque
pos = lambda d: d if d > 0 else 0
neg = lambda d: -d if d < 0 else 0
STEPS = ((1, 1), (0, 0), (1, 0), (0, 1))   # RR UU RU UR  (e = 1 iff p steps R)


def mulg(p, q): return (-3 * q, p - q)


def divg(p, q):  # 3*(p+qg)/g as integer pair
    return (3 * q - p, -p)


def norm(p, q): return p * p - p * q + 3 * q * q


def step(s, e, ep):
    d, p, q = s; d2 = d + e - ep
    x, y = mulg(p, q); sh = pos(d2) - pos(d) - e
    if sh < 0:
        m = 3 ** (-sh)
        if x % m or y % m: return None
        x //= m; y //= m
    elif sh > 0:
        x *= 3 ** sh; y *= 3 ** sh
    return (d2, x + 3 ** pos(d2) - 3 ** neg(d2), y)


def back(t, e, ep):
    d2, x, y = t; d = d2 - e + ep
    x -= 3 ** pos(d2) - 3 ** neg(d2)
    sh = pos(d2) - pos(d) - e
    nx, ny = divg(x, y); ex = 1 + sh
    if ex > 0:
        m = 3 ** ex
        if nx % m or ny % m: return None
        nx //= m; ny //= m
    elif ex < 0:
        nx *= 3 ** (-ex); ny *= 3 ** (-ex)
    return (d, nx, ny)


def inbox(s, D, R2):
    return abs(s[0]) <= D and norm(s[1], s[2]) <= R2 * 9 ** abs(s[0])


Z = (0, 0, 0)


def bfs(D, R2, fwd=True):
    dist = {Z: 0}; par = {Z: None}; qu = deque([Z])
    while qu:
        s = qu.popleft()
        for e, ep in STEPS:
            t = step(s, e, ep) if fwd else back(s, e, ep)
            if t is None or t == Z or not inbox(t, D, R2): continue
            if t not in dist:
                dist[t] = dist[s] + 1; par[t] = (s, e, ep); qu.append(t)
    return dist, par


def trace(par, s):
    out = []
    while par[s] is not None:
        s0, e, ep = par[s]; out.append((e, ep)); s = s0
    return out


def run(w, s=Z):
    traj = [s]
    for e, ep in w:
        s = step(s, e, ep)
        if s is None: return None
        traj.append(s)
    return traj


def paths(w):
    return ''.join('R' if e else 'U' for e, ep in w), ''.join('R' if ep else 'U' for e, ep in w)
