"""e155 (item 124): fine-resolution test of the x2 frequency rotation between conductor shells.
Shell measure P^(c) on units k' mod 3^c (level-independent, item 123).  For resolution d <= c-1:
   A = push of P^(c) to k' mod 3^d,   B = push of P^(c-1) to k' mod 3^d;  normalized.
Test TV(A(a.), B) for a = -1/2, 1/2, 2, -2, 1 mod 3^d (a = -1/2 found at coarse d in item 122).
usage: law.bin N theta m"""
import sys, numpy as np
path, N, th, m = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
mu = np.fromfile(path, dtype=np.float32); mu = mu/np.float32(np.sum(mu, dtype=np.float64))
lv = {N: mu}
for k in range(N-1, 0, -1): lv[k] = lv[k+1].reshape(3, -1).sum(axis=0)
M = 3**m; mod = 3*M
p4 = np.empty(M, dtype=np.int64); p4[0] = 1; f = 1
while f < M:
    n = min(f, M-f); p4[f:f+n] = (p4[:n]*pow(4, f, mod)) % mod; f += n
nu = lv[m].astype(np.float64)[(p4 - 1)//3 % M]; del p4
P = np.abs(np.fft.fft(nu))**2; del nu
def shell(c):
    kp = np.arange(1, 3**c); kp = kp[kp % 3 != 0]
    return kp, P[kp*3**(m-c)]
def push(kp, w, d):
    g = np.bincount(kp % 3**d, weights=w, minlength=3**d); return g/g.sum()
print(f"theta={th} m={m}: TV(push_d P^(c) o (a.), push_d P^(c-1)) for a in (-1/2, 1/2, 2, -2, 1)")
for c in range(6, m+1):
    k1, w1 = shell(c); k0, w0 = shell(c-1)
    out = []
    for d in sorted({4, c-3, c-2, c-1}):
        if d < 2 or d > c-1: continue
        D = 3**d; A = push(k1, w1, d); B = push(k0, w0, d)
        inv2 = pow(2, -1, D)
        tvs = []
        for name, a in (("-1/2", (-inv2) % D), ("1/2", inv2), ("2", 2), ("-2", D-2), ("1", 1)):
            r = np.arange(D); Aa = A[(a*r) % D]          # (A o a)(r) = A(a r)
            tvs.append(f"{name}:{0.5*np.abs(Aa - B).sum():.4f}")
        out.append(f"d={d} " + ' '.join(tvs))
    print(f"c={c:2d}: " + ' | '.join(out), flush=True)
