"""e166 (item 139): spectrum of the class-level 2Z+1 self-loop operator LOOP (e165) on k-even, orbit-non-constant functions,
relative to the identity-sector mass growth lam0 = sum p_a^2 = (1-theta)/(1+theta).  No law needed.  usage: theta L"""
import sys, numpy as np
th, L = float(sys.argv[1]), int(sys.argv[2])
B = 3**L; U0 = [u for u in range(B) if u % 3 == 1]; iu = {u: i for i, u in enumerate(U0)}; nU = len(U0)
mod = 3**(L+2); i2 = pow(2, -1, mod)
Mx = np.zeros((nU*B, nU*B)); s_inv = pow(2, -1, B)
for u in U0:
    y = (u - 1)//3; yo = (i2*(3*y + 1)) % 3**(L-1); uo = (1 + 3*yo) % B
    for k in range(B): Mx[iu[uo]*B + k, iu[u]*B + (s_inv*k) % B] += (1-th)**2
vk = np.array([L if k == 0 else next(e for e in range(L) if k % 3**(e+1)) for k in range(B)])
Porb = np.zeros((B, B))
for e in range(L+1):
    S = np.where(vk == e)[0]; Porb[np.ix_(S, S)] = 1.0/len(S)
Ev = np.zeros((B, B))
for k in range(B): Ev[k, k] += 0.5; Ev[k, (-k) % B] += 0.5
P = np.kron(np.eye(nU), Ev) @ (np.eye(nU*B) - np.kron(np.eye(nU), Porb))
lam0 = (1-th)/(1+th)
ev = sorted(np.linalg.eigvals(P@Mx@P), key=lambda x: -abs(x))[:6]
evc = sorted(np.linalg.eigvals(Mx), key=lambda x: -abs(x))[:3]
print(f"theta={th} L={L}: LOOP rel. |eig| (even, non-const): " + ' '.join(f"{abs(x)/lam0:.4f}@{np.angle(x)/2/np.pi:+.3f}" for x in ev)
      + f";  all: " + ' '.join(f"{abs(x)/lam0:.4f}" for x in evc) + f";  1-theta^2 = {1-th*th:.4f}")
