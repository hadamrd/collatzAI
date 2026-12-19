"""e165 (item 139): CLOSED three-sector model at class level, iterated from truth at a single v0.
Class-level form of a G-level map  G_out(f(y), d) += c * G_in(y, s d):   S_out(u_out, k) += c * sum_{u_in -> u_out} S_in(u_in, s^{-1} k).
  loop (2Z+1 self-loop): f(Y) = 2^{-1}(3Y+1), s = 2, c = p1^2
  A (2Z+1 -> T1):        f(W) = 4^{-1}(3W+1), s = 2, c = p2 p1
  B (T1 -> id):          f(Y) = 2^{-1}(3Y+1), s = +-8, c = p1 p3   (both signs)
  tower step:            f(y) = 2^{-1} y,     s = 2, c = theta^2  (summed geometric series, a <= 30)
Model:  V_{w+1} = loop V_w ;  X_v = Tower B A V_{v-2} ;  W_v = D W_{v-1} + X_v      (V_{v0-2}, W_{v0} from truth; then no data)
Reports the d=L twisted L2 non-uniform rate of model W vs truth (truth from this law), and cos(N X_model, N X_true).
usage: law.bin N theta L v0 vmax  [E165_TRUTH_MAX=v to stop computing truth beyond v (memory)]"""
import sys, os, numpy as np
src = open('e164_three_sector.py').read(); exec(src.split("cosn = lambda")[0].split('"""', 2)[2])
R = [r for r in range(B) if r % 3]
def classop(f, s, c):
    """matrix on vec(S) (rows: classes u in U0 x k) for G_out(f(y), d) += c G_in(y, s d)."""
    Mx = np.zeros((nU*B, nU*B)); sinv = pow(s % B, -1, B)
    for u in U0:
        y = (u - 1)//3                                      # class representative y mod 3^(L-1)
        yo = f(y) % 3**(L-1); uo = (1 + 3*yo) % B
        for k in range(B): Mx[iu[uo]*B + k, iu[u]*B + (sinv*k) % B] += c
    return Mx
mod = 3**(L+2)
i2, i4 = pow(2, -1, mod), pow(4, -1, mod)
LOOP = classop(lambda Y: i2*(3*Y + 1), 2, pa(1)**2)
OPA = classop(lambda W: i4*(3*W + 1), 2, pa(2)*pa(1))
OPB = classop(lambda Y: i2*(3*Y + 1), 8, pa(1)*pa(3)) + classop(lambda Y: i2*(3*Y + 1), -8, pa(1)*pa(3))
STEP = classop(lambda y: i2*y, 2, th**2); TW = np.eye(nU*B); Pw = np.eye(nU*B)
for a in range(2, 31): Pw = STEP@Pw; TW = TW + Pw
v0, vmax = vmin, vmax
tmax = int(os.environ.get('E165_TRUTH_MAX', vmax))
eps = lambda v: ((pow(4, 3**v, 3**(v+1+L)) - 1)//3**(v+1)) % B
def twist_nonu(Wm, v):
    C = pow(eps(v), -1, B); g = np.array([sum(Wm[iu[u], (C*r*pow(u, -1, B)) % B] for u in U0) for r in R]).real
    return np.linalg.norm(g - g.mean()), g.sum()
V = spec(Gstate(v0-2, 2, 1), v0-2).ravel()
Wm = spec(Gstate(v0, 1, 0), v0).real.ravel()
V = LOOP@V                                                   # V_{v0-1}
truthW = {v: spec(Gstate(v, 1, 0), v).real for v in range(v0-1, min(vmax, tmax)+1)}
print(f"theta={th} L={L} v0={v0}")
prm, prt = None, None
for v in range(v0+1, vmax+1):
    if os.environ.get('E165_TRUEV'):                          # diagnosis: true 2Z+1 sector each level (inflow included)
        V = spec(Gstate(v-2, 2, 1), v-2).ravel()
    X = (TW@(OPB@(OPA@V))).real                              # uses V_{v-2}
    if os.environ.get('E165_TRUET1'):                         # diagnosis: true T1 sector at v-1 (bypasses A)
        X = (TW@(OPB@spec(Gstate(v-1, 4, 1), v-1).ravel())).real
    if os.environ.get('E165_ADD15'):                          # diagnosis: add the TRUE (a, a+4) cross-term tower (T2 sector)
        X = X + spec(cross13_true(v, A=24, off=4), v).real.ravel()
    Wm = D@Wm + X; V = LOOP@V
    nm, mm = twist_nonu(Wm.reshape(nU, B), v); line = f" v={v}: model twisted rate "
    line += f"{nm/prm[0]/(mm/prm[1]):.4f}" if prm else "  -   "
    if v in truthW:
        nt, mt = twist_nonu(truthW[v], v)
        Xt = Nproj(truthW[v] - (D@truthW[v-1].ravel()).reshape(nU, B))
        Xm = Nproj(X.reshape(nU, B))
        cs = float(np.vdot(Xm.ravel(), Xt.ravel()).real/(np.linalg.norm(Xm)*np.linalg.norm(Xt)))
        line += f"; truth {nt/prt[0]/(mt/prt[1]):.4f}" if prt else "; truth   -   "
        line += f"; |N X_model|/|N X_true| {np.linalg.norm(Xm)/np.linalg.norm(Xt):.3f} cos {cs:+.3f}; twisted nonu model/truth {nm/mm/(nt/mt):.3f}"
        prt = (nt, mt)
    prm = (nm, mm); print(line, flush=True)
