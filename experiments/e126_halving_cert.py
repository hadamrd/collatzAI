"""e126: pair-operator growth certificate (e98/e101) sharpened by exact pair identities (item 69).
State psi(z) = al*z + be, K_m(psi) = 3^m P(Z' = psi(Z) mod 3^m), K_m = L K_{m-1}, K_0 = 1.
Exact identities on K_m for m >= 1 (two-map form mu = (1-th) phi1_* mu + th h_* mu, h(z) = z/2):
  right halving:  be = al (mod 3)  =>  K_m(al z + be) = th * K_m((al/2) z + be)     [phi1 branch of Z lands in 3Z_3 under psi]
  left halving:   be = 2  (mod 3)  =>  K_m(al z + be) = th * K_m(2al z + 2be)       [phi1 branch of Z' is = 2 mod 3, psi(Z) is not]
  inversion:      K_m(psi) = K_m(psi^{-1}),  psi^{-1} = al^{-1} z - be/al
So K_m = M K_{m-1} with M k = min(L k, th*(L k)o(right), th*(L k)o(left), (L k)o(inv)) (each where valid).
M is monotone and positively homogeneous, so a positive cell-constant h with C_M h <= rho h gives
K_m <= rho^m h / min h, hence dim_2 >= 1 - log_3 rho, exactly as for L. Since M <= L, rho_M <= rho_L for the same h.
usage: e126_halving_cert.py theta j iters mode   (mode in none, right, left, halve, inv, all)   float64, not rigorous"""
import sys, numpy as np
theta, j, iters, mode = float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
Mj, Mj1 = 3**j, 3**(j+1); L = 2*3**j
units_j = [a for a in range(Mj) if a % 3]; uidx = {a: i for i, a in enumerate(units_j)}
units_j1 = [a for a in range(Mj1) if a % 3]; uidx1 = np.full(Mj1, -1); uidx1[units_j1] = np.arange(len(units_j1))
P = np.array([(1-theta)*theta**(r-1)/(1-theta**L) for r in range(1, L+1)])
inv2 = pow(2, -1, Mj1)
A = np.repeat(np.array(units_j1), Mj1); B = np.tile(np.arange(Mj1), len(units_j1))
ridx = lambda a, b: uidx1[a % Mj1]*Mj1 + (b % Mj1)
parent = np.vectorize(uidx.get)(A % Mj)*Mj + (B % Mj)
nS = len(units_j)*Mj
rows, imgs, ws = [], [], []
for r in range(1, L+1):
    t, e = pow(inv2, r, Mj1), pow(2, r, Mj)
    for r2 in range(1, L+1):
        num = (B - t + A*pow(inv2, r2, Mj1)) % Mj1
        ok = np.nonzero(num % 3 == 0)[0]
        al2 = (A[ok]*pow(2, r - r2, Mj1)) % Mj
        rows.append(ok); imgs.append(np.vectorize(uidx.get)(al2)*Mj + (e*(num[ok]//3)) % Mj); ws.append(3*P[r-1]*P[r2-1])
subs = []   # (mask of refinements where valid, index of partner refinement, factor)
if mode in ('right', 'halve', 'all'):
    m = (B - A) % 3 == 0; subs.append((m, ridx(A*inv2, B), theta))
if mode in ('left', 'halve', 'all'):
    m = B % 3 == 2; subs.append((m, ridx(2*A, 2*B), theta))
if mode in ('inv', 'all'):
    ai = np.array([pow(int(a), -1, Mj1) for a in A]); subs.append((np.ones(len(A), bool), ridx(ai, -B*ai), 1.0))
def C(h):
    g = np.zeros(len(A))
    for ok, im, w in zip(rows, imgs, ws): np.add.at(g, ok, w*h[im])
    gm = g.copy()
    for m, part, f in subs: gm[m] = np.minimum(gm[m], f*g[part[m]])
    out = np.zeros(nS); np.maximum.at(out, parent, gm); return out
h = np.ones(nS); best = np.inf; start = uidx[1]*Mj
for it in range(iters):
    ch = C(h); rho = np.max(ch/h); best = min(best, rho)
    if it % 20 == 0 or it == iters-1:
        print(f"it={it} rho_hat={rho:.9f} best={best:.9f} dim2>={1-np.log(best)/np.log(3):.7f} h(1,0)/max={h[start]:.4f} min h/max={h.min():.3e}", flush=True)
    h = ch/ch.max()
print(f"CERT theta={theta} j={j} mode={mode}: best rho_hat={best:.9f} => dim_2 >= {1-np.log(best)/np.log(3):.7f}")
