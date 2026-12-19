"""e161 (item 132): spectrum of the exact diagonal operator D (e158) on k-EVEN, orbit-non-constant functions,
split into u0-marginal (characters, |g(2 pi r/ord)|) and u0-dependent modes.  No law needed.  usage: theta L"""
import sys, numpy as np
th, L = float(sys.argv[1]), int(sys.argv[2])
B = 3**L; U0 = [u for u in range(B) if u % 3 == 1]; iu = {u: i for i, u in enumerate(U0)}; nU = len(U0)
ordr = 2*3**(L-1); w = np.array([(1-th)**2*th**(2*(r-1))/(1 - th**(2*ordr)) for r in range(1, ordr+1)]); inv2 = pow(2, -1, B)
D = np.zeros((nU*B, nU*B))
for u in U0:
    y0 = (u - 1)//3
    for e in range(3):
        y = (y0 + 3**(L-1)*e) % B
        for r in range(1, ordr+1):
            if (pow(2, r, 3)*y) % 3 != 1: continue
            uy = (pow(2, r, B)*y) % B; ia = pow(inv2, r, B)
            for k in range(B): D[iu[u]*B + k, iu[uy]*B + (ia*k) % B] += w[r-1]
lam0 = (1-th)/(1+th)
vk = np.array([L if k == 0 else next(e for e in range(L) if k % 3**(e+1)) for k in range(B)])
Porb = np.zeros((B, B))
for e in range(L+1):
    S = np.where(vk == e)[0]; Porb[np.ix_(S, S)] = 1.0/len(S)
Ev = np.zeros((B, B))
for k in range(B): Ev[k, k] += 0.5; Ev[k, (-k) % B] += 0.5                 # k-even projector
Mg = np.kron(np.ones((1, nU))/nU, np.eye(B)); Mg = np.kron(np.ones((nU, 1)), Mg)  # u0-average (marginal) projector
I = np.eye(nU*B); Pe = np.kron(np.eye(nU), Ev); Pn = I - np.kron(np.eye(nU), Porb)
for name, Pj in (("even, non-constant (all)", Pe@Pn), ("even, non-constant, u0-marginal", Pe@Pn@Mg), ("even, non-constant, u0-dependent", Pe@Pn@(I - Mg))):
    ev = np.linalg.eigvals(Pj@D@Pj); ev = sorted(ev, key=lambda x: -abs(x))[:6]
    print(f"theta={th} L={L} {name}: relative |eig| " + ' '.join(f"{abs(x)/lam0:.4f}" for x in ev))
print("  check |DMg - MgD| =", f"{np.abs(D@Mg - Mg@D).max():.2e}", "(marginal subspace invariant only if ~0)")
