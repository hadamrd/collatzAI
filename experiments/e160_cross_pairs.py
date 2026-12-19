"""e160 (item 131, scoped): which branch pairs (a, a') carry the cross-branch inflow X_v of the digit-side spectrum?
mu = sum_a beta_a (stationary), W_v = sum_{a,a'} Re sum_{y in u0} bhat^(a)_k(y) conj bhat^(a')_k(y); X_v = the a != a' part.
For each pair (a < a', same parity) report |N X^(a,a')_v| / |N W_v| and its mass-normalized rate in v; compare rates with 1 - theta^2.
usage: law.bin N theta L vmin vmax A"""
import sys, numpy as np
path, N, th, L, vmin, vmax, A = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7])
mu = np.fromfile(path, dtype=np.float32); mu = mu/np.float32(np.sum(mu, dtype=np.float64))
lv = {N: mu}
for k in range(N-1, 0, -1): lv[k] = lv[k+1].reshape(3, -1).sum(axis=0, dtype=np.float64).astype(np.float32)
B = 3**L; U0 = [u for u in range(B) if u % 3 == 1]; nU = len(U0)
vk = np.array([L if k == 0 else next(e for e in range(L) if k % 3**(e+1)) for k in range(B)])
def Nproj(Wm):                                           # remove per-(u0, v3-class) mean
    out = Wm.copy()
    for e in range(L+1):
        S = vk == e; out[:, S] -= out[:, S].mean(axis=1, keepdims=True)
    return out
prevn, prevmass = {}, None
for v in range(vmin, vmax+1):
    m = v + L; M = 3**m; P = 3**v; z = np.arange(M, dtype=np.int64); prev = lv[m-1].astype(np.float64)
    u0 = (1 + 3*np.arange(P)) % B; cls = [u0 == u for u in U0]
    F = {}
    for a in range(1, A+1):
        pa = (1-th)*th**(a-1); ok = (pow(2, a, 3)*z) % 3 == 1
        ya = ((pow(2, a, 3*M)*z - 1) % (3*M))//3 % 3**(m-1)
        F[a] = np.fft.fft(np.where(ok, pa*prev[ya], 0.0).reshape(B, P), axis=0)    # [k, y]
    tot = sum(F.values()); Wv = np.array([(np.abs(tot[:, c])**2).sum(axis=1) for c in cls])
    mass = Wv[:, 1:].sum(); nW = np.linalg.norm(Nproj(Wv))
    rows = []
    for a in range(1, A+1):
        for a2 in range(a+2, A+1, 2):
            Xp = np.array([2*np.real(F[a][:, c]*np.conj(F[a2][:, c])).sum(axis=1) for c in cls])
            n = np.linalg.norm(Nproj(Xp)); key = (a, a2)
            rate = (n/prevn[key])/(mass/prevmass) if key in prevn and prevn[key] > 0 else float('nan')
            prevn[key] = n; rows.append((n/nW, key, rate))
    rows.sort(reverse=True)
    Xall = Wv - sum(np.array([(np.abs(F[a][:, c])**2).sum(axis=1) for c in cls]) for a in F)
    print(f"v={v}: |N X|/|N W| = {np.linalg.norm(Nproj(Xall))/nW:.4f}; top pairs (a,a'): share, rate: " +
          '; '.join(f"{k}: {s:.4f}, {r:.3f}" for s, k, r in rows[:5]), flush=True)
    prevmass = mass
print(f"1 - theta^2 = {1-th*th:.4f}")
