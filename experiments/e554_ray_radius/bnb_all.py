"""Float branch-and-bound for all d at one point s = R e^{i pi p/q}: prints per d 'sep' (all nodes pruned by depth M),
'cap' (node cap hit), or 'survive' (leaves at depth M, min |Delta|).  Usage: python3 bnb_all.py p q R M cap"""
import sys, math, cmath
import numpy as np
p, q, R, M, CAP = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
phi = math.pi * p / q; N = 2 * q; s = R * cmath.exp(1j * phi)
NA = 720
alphas = np.linspace(0, 2 * math.pi, NA, endpoint=False)
def Vsup(f, iters=80):
    A = f.shape[0]; V = np.zeros((A, N)); RN = R ** N
    for _ in range(iters):
        W = np.zeros((A, N))
        for t in range(N):
            best = np.zeros(A)
            for r in range(t + 1, t + N + 1):
                vr = V[:, r] if r < N else RN * V[:, r - N]
                best = np.maximum(best, (R ** r * f[:, r % N] + vr) / 3)
            W[:, t] = best
        V = W
    return V[:, 0]
rr = np.arange(N)
H = Vsup(np.maximum(0.0, np.cos(rr[None, :] * phi - alphas[:, None])))
slack = (R / (3 - R)) * (math.pi / NA)
E = np.exp(-1j * alphas)
def Hdir(lam):
    a = abs(lam)
    if a == 0: return np.zeros(NA)
    idx = np.round((alphas - cmath.phase(lam)) / (2 * math.pi / NA)).astype(int) % NA
    return a * (H[idx] + 2 * slack)
def run(d):
    st = {'n': 0, 'leaves': 0, 'best': 9.0}
    stack = [(0, 1 - s ** d, 0, 0)]
    while stack:
        t, Du, ku, kv = stack.pop()
        st['n'] += 1
        if st['n'] > CAP: return 'cap', st
        sup = np.real(E * Du) + Hdir(s ** t / 3 ** ku) + Hdir(-(s ** d) * s ** t / 3 ** kv)
        if np.min(sup) < 0: continue
        if t == M:
            st['leaves'] += 1; st['best'] = min(st['best'], abs(Du)); continue
        z = s ** (t + 1)
        for a in (0, 1):
            for b in (0, 1):
                stack.append((t + 1, Du + a * z / 3 ** (ku + 1) - b * (s ** d) * z / 3 ** (kv + 1), ku + a, kv + b))
    return ('sep' if st['leaves'] == 0 else 'survive'), st
# d beyond which |s^d (1+G_v)| <= R^d 3/(3-R) < min Re(1+G_u) = 1 - H(pi)
lo = 1 - Vsup(np.maximum(0.0, -np.cos(rr[None, :] * phi)))[0]
out = []
d = 1
while not (R ** d * 3 / (3 - R) < lo):
    res, st = run(d)
    out.append(f"d={d}:{res}({st['n']}" + (f",min|D|={st['best']:.1e}" if res == 'survive' else "") + ")")
    d += 1
print(f"{p}pi/{q} R={R} M={M}: " + " ".join(out) + f"  [d>={d} by modulus]", flush=True)
