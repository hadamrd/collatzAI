"""e171 (item 148): multi-state digit-level closure of the affine pair-state graph around 2Z+1.
States psi(z) = m z + a (3-adic). Exact predecessor rule (e169): target (mT, aT), branches (b, b'):
  psi_P = (2^{b'-b} mT, (2^{b'-b} mT + 2^{b'} aT - 1)/3) if integral;  G^T_w(2^{-b}(3W+1), d) += p_b p_b' G^P_{w-1}(W, 2^{b'} d).
BFS from 2Z+1 keeps states with path weight >= EPS (relative to the loop), up to NS states. Class-level operators as in e165.
Identity sector: X_v = Tower B (theta * H V^{2Z+1}_{v-1}), H = refined halving class map (y -> y/2), and W_v = D W_{v-1} + X_v.
Phase 1: one-step closure quality per state (restricted sum from TRUE states at w-1 vs true at w; non-constant norm ratio, cos).
Phase 2: closed iteration from truth at v0; d=L twisted rate vs truth.  usage: law.bin N theta L NS EPS v0 vmax [truth_max]"""
import sys, os, numpy as np
path, N, th, L = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
NS, EPS, v0, vmax = int(sys.argv[5]), float(sys.argv[6]), int(sys.argv[7]), int(sys.argv[8])
tmax = int(sys.argv[9]) if len(sys.argv) > 9 else vmax
mu = np.fromfile(path, dtype=np.float32); mu = mu/np.float32(np.sum(mu, dtype=np.float64))
lv = {N: mu}
for k in range(N-1, 0, -1): lv[k] = lv[k+1].reshape(3, -1).sum(axis=0)
B = 3**L; U0 = [u for u in range(B) if u % 3 == 1]; iu = {u: i for i, u in enumerate(U0)}; nU = len(U0); R = [r for r in range(B) if r % 3]
pa = lambda a: (1-th)*th**(a-1); K3 = 3**40; BMAX = 7
vk = np.array([L if k == 0 else next(e for e in range(L) if k % 3**(e+1)) for k in range(B)])
def Nproj(V):
    out = V.copy()
    for e in range(L+1):
        S = vk == e; out[:, S] -= out[:, S].mean(axis=1, keepdims=True)
    return out
def Gstate(ww, mult, add):
    m = ww + L; M = 3**m; P = 3**ww; mm = lv[m].astype(np.float64); z = np.arange(M, dtype=np.int64)
    ps = ((mult % M)*z + (add % M)) % M; G = np.zeros((P, B))
    for d in range(B): G[:, d] = (mm*mm[(ps + P*d) % M]).reshape(B, P).sum(axis=0)
    return G
def spec(G, ww):
    P = 3**ww; F = np.fft.ifft(G, axis=1)*B; u0 = (1 + 3*np.arange(P)) % B
    return np.array([F[u0 == u].sum(axis=0) for u in U0])
def classop(f, s, c):
    Mx = np.zeros((nU*B, nU*B)); sinv = pow(s % B, -1, B)
    for u in U0:
        y = (u - 1)//3; yo = f(y) % 3**(L-1); uo = (1 + 3*yo) % B
        for k in range(B): Mx[iu[uo]*B + k, iu[u]*B + (sinv*k) % B] += c
    return Mx
def preds(st):
    mT, aT = st; out = []
    for b in range(1, BMAX+1):
        for b2 in range(1, BMAX+1):
            a2 = pow(2, b2 - b, K3) if b2 >= b else pow(pow(2, b - b2, K3), -1, K3)
            num = (a2*mT + pow(2, b2, K3)*aT - 1) % K3
            if num % 3 == 0: out.append((pa(b)*pa(b2), b, b2, (a2*mT % K3, (num//3) % K3)))
    return out
root = (2, 1); w_loop = pa(1)**2
states = {root: 1.0}; frontier = [root]
while frontier and len(states) < NS:
    nxt = []
    for st in frontier:
        for wt, b, b2, P in preds(st):
            pw = states[st]*wt/w_loop
            if pw >= EPS and P not in states and len(states) < NS: states[P] = pw; nxt.append(P)
    frontier = nxt
S = list(states); idx = {s: i for i, s in enumerate(S)}
fmt = lambda s: f"{s[0] if s[0] < 10**6 else '~'}z+{s[1] if s[1] < 10**6 else '~'}"
print(f"theta={th} L={L}: {len(S)} states: " + ', '.join(f"{fmt(s)}(w{states[s]:.2g})" for s in S))
mod = 3**(L+3)
LINK = {}                                                    # (target, source) -> operator
for T in S:
    for wt, b, b2, P in preds(T):
        if P in idx:
            ib = pow(pow(2, b, mod), -1, mod)
            op = classop(lambda W, ib=ib: ib*(3*W + 1), pow(2, b2, B), wt)
            LINK[(T, P)] = LINK.get((T, P), 0) + op
i2 = pow(2, -1, mod)
H = classop(lambda y: i2*y, 1, th)                            # T1 = theta * halved 2Z+1 (refined halving)
OPB = classop(lambda Y: i2*(3*Y + 1), 8, pa(1)*pa(3)) + classop(lambda Y: i2*(3*Y + 1), -8, pa(1)*pa(3))
STEP = classop(lambda y: i2*y, 2, th**2); TW = np.eye(nU*B); Pw = np.eye(nU*B)
for a in range(2, 31): Pw = STEP@Pw; TW = TW + Pw
ordr = 2*3**(L-1); wgt = np.array([(1-th)**2*th**(2*(r-1))/(1 - th**(2*ordr)) for r in range(1, ordr+1)]); inv2 = pow(2, -1, B)
D = np.zeros((nU*B, nU*B))
for u in U0:
    y0 = (u - 1)//3
    for e in range(3):
        y = (y0 + 3**(L-1)*e) % B
        for r in range(1, ordr+1):
            if (pow(2, r, 3)*y) % 3 != 1: continue
            uy = (pow(2, r, B)*y) % B; ia = pow(inv2, r, B)
            for k in range(B): D[iu[u]*B + k, iu[uy]*B + (ia*k) % B] += wgt[r-1]
def step(Vs):
    return {T: sum((LINK[(T, P)]@Vs[P] for P in S if (T, P) in LINK), np.zeros(nU*B, complex)) for T in S}
# phase 1: one-step closure quality at w = v0
w = v0; tru_prev = {s: spec(Gstate(w-1, *s), w-1).ravel() for s in S}; tru = {s: spec(Gstate(w, *s), w).ravel() for s in S}
pred = step(tru_prev)
for s in S:
    a, t = Nproj(pred[s].reshape(nU, B)), Nproj(tru[s].reshape(nU, B))
    cs = float(np.vdot(a.ravel(), t.ravel()).real/(np.linalg.norm(a)*np.linalg.norm(t)))
    print(f"  one-step w={w} {fmt(s)}: non-const |pred|/|true| {np.linalg.norm(a)/np.linalg.norm(t):.4f} cos {cs:+.4f}")
# phase 2: closed iteration
eps = lambda v: ((pow(4, 3**v, 3**(v+1+L)) - 1)//3**(v+1)) % B
def twist_nonu(Wm, v):
    C = pow(eps(v), -1, B); g = np.array([sum(Wm[iu[u], (C*r*pow(u, -1, B)) % B] for u in U0) for r in R]).real
    return np.linalg.norm(g - g.mean()), g.sum()
Vs = {s: spec(Gstate(v0-1, *s), v0-1).ravel() for s in S}       # states at depth v0-1
Wm = spec(Gstate(v0, 1, 0), v0).real.ravel()
prm, prt = None, None
truthW = {v: spec(Gstate(v, 1, 0), v).real for v in range(v0, min(vmax, tmax)+1)}
for v in range(v0+1, vmax+1):
    X = (TW@(OPB@(H@Vs[root]))).real                           # T1 at depth v-1 from 2Z+1 at depth v-1
    Wm = D@Wm + X; Vs = step(Vs)
    nm, mm = twist_nonu(Wm.reshape(nU, B), v); line = f" v={v}: model rate " + (f"{nm/prm[0]/(mm/prm[1]):.4f}" if prm else "  -   ")
    if v in truthW:
        nt, mt = twist_nonu(truthW[v], v); line += (f"; truth {nt/prt[0]/(mt/prt[1]):.4f}" if prt else "") + f"; nonu model/truth {nm/mm/(nt/mt):.3f}"; prt = (nt, mt)
    prm = (nm, mm); print(line, flush=True)
