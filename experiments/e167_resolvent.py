"""e167 (item 141): resolvent prediction of the forced (asymptotic) regime of the closed model (e165), L=2.
LOOP's non-nilpotent part has eigenpairs (lam, e); with V_w = sum c_i lam_i^w e_i, the forced solution of W_v = D W_{v-1} + X_v,
X_v = M V_{v-2} (M = TW B A), is W_v = sum_i c_i lam_i^(v-2) (I - D/lam_i)^{-1} M e_i.  Compare the twisted non-uniformity
ratio  nonu(W_v)/|N V_{v-2}|  from this formula with the iterated model at large v (v = 40..45).  usage: law.bin N theta"""
import sys, os, numpy as np
sys.argv = [sys.argv[0], sys.argv[1], sys.argv[2], sys.argv[3], '2', '6', '6']
src = open('e165_closed_model.py').read().split("v0, vmax = vmin, vmax")[0]; exec(src.split('"""', 2)[2])
eps = lambda v: ((pow(4, 3**v, 3**(v+1+L)) - 1)//3**(v+1)) % B
M = TW@OPB@OPA
lam, Ev = np.linalg.eig(LOOP); keep = np.abs(lam) > 1e-12
V = spec(Gstate(4, 2, 1), 4).ravel(); c = np.linalg.solve(Ev, V)
Wm = spec(Gstate(6, 1, 0), 6).real.ravel(); Vit = LOOP@V                  # iterate the model exactly as e165 (v0 = 6)
I = np.eye(nU*B)
def forced(v):                                                          # forced W_v using V_{v-2} = LOOP^(v-6) V_4 ... in modes
    out = np.zeros(nU*B, complex)
    for i in np.where(keep)[0]:
        out += c[i]*lam[i]**(v-2-4)*np.linalg.solve(I - D/lam[i], M@Ev[:, i])
    return out.real
def tw(Wv, v):
    C = pow(eps(v), -1, B); g = np.array([sum(Wv.reshape(nU, B)[iu[u], (C*r*pow(u, -1, B)) % B] for u in U0) for r in R])
    return np.linalg.norm(g - g.mean())
for v in range(7, 46):
    X = (M@Vit).real; Wm = D@Wm + X; Vit = LOOP@Vit
    if v >= 40:
        f = forced(v); print(f" v={v}: model nonu {tw(Wm, v):.6e}  forced-formula nonu {tw(f, v):.6e}  ratio {tw(Wm, v)/tw(f, v):.5f}")
