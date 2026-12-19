"""e146 (item 109): general clean-regime decomposition, v3(j) = v, L = m - v, 1 <= L <= v+1 (i.e. m <= 2v+1).
mod 3^m: T_j(z) = y + 3^v (t + s(y)),  z = y + 3^v t,  t in Z/3^L,  s(y) = eps (1 + 3y) mod 3^L,  eps = (4^j-1)/3^(v+1).
DFT on Z/3^L:  K_m(T_j) = 3^v sum_y sum_k |bhat_k(y)|^2 cos(2 pi k s(y)/3^L).   Modes k = 0 and v3(k) = L-1 give exactly
(3 Q_v - Q_{v+1})/2 (the first-separation value); modes with v3(k) < L-1 average to 0 over cosets of 1+3Z unless the
top-block spectrum correlates with the low digits y mod 3^(L-1-v3(k)):   K_m(T_j) = (3Q_v - Q_{v+1})/2 + C_j^(m).
usage: law.bin N theta VMAX"""
import sys, numpy as np
path, N, th, VMAX = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
mu = np.fromfile(path, dtype=np.float32); mu = mu/np.float32(np.sum(mu, dtype=np.float64))
lv = {N: mu.astype(np.float64)}
for m in range(N-1, 0, -1): lv[m] = lv[m+1].reshape(3, -1).sum(axis=0)
def K(m, A, C):
    v = lv[m]; M = len(v); x = np.arange(M, dtype=np.int64)
    return M*np.dot(v, v[(A*x + C) % M])
def v3(n):
    k = 0
    while n % 3 == 0 and n: n //= 3; k += 1
    return k
Q = {0: 1.0}; Q.update({m: K(m, 1, 0) for m in range(1, N+1)})
worst = 0.0
for v in range(1, VMAX+1):
    for L in range(2, v+2):
        m = v + L
        if m > N: continue
        P, B = 3**v, 3**L
        b = lv[m].reshape(B, P).T
        bh2 = np.abs(np.fft.fft(b, axis=1))**2
        ks = np.array([k for k in range(1, B) if v3(k) < L-1])
        y = np.arange(P)
        line = []
        for j in (3**v, 2*3**v, 4*3**v, 5*3**v, 7*3**v):
            eps = ((pow(4, j, 3**(v+1)*B) - 1)//3**(v+1)) % B
            s = (eps*(1 + 3*y)) % B
            Cj = P*np.sum(bh2[:, ks]*np.cos(2*np.pi*np.outer(s, ks)/B))
            Mm = 3**m; A = pow(4, j, Mm); Cc = ((pow(4, j, 3*Mm) - 1)//3) % Mm
            Kd = K(m, A, Cc); err = abs(Kd - (3*Q[v] - Q[v+1])/2 - Cj)
            thr = (Q[v+1] - Q[v])/2; worst = max(worst, Cj/thr)
            line.append(f"j={j}: C/thr={Cj/thr:+.3f} err={err:.0e}")
        print(f"theta={th} v={v} m={m} (L={L}): " + '; '.join(line), flush=True)
print(f"theta={th}: max C/threshold over clean regime = {worst:.3f}  (comparison K_m <= Q_v  <=>  C/thr <= 1)")
