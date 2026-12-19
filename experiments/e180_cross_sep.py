"""e180 (item 167): structure of the near-T1 first separation, theta from the law file.
(1) group law T_a o T_b = T_{a+b} (checked mod 3^12);  (2) sibling zero-sum for the cross pair:
    K_{k+1}(T_{1+3^k}) + K_{k+1}(T_{1+2*3^k}) = 3 K_k(T_1) - K_{k+1}(T_1)   [any measure];
(3) symmetric part of the two jumps = -S_{k+1}(T_1)/2, antisymmetric part J_k = (K(T_{1+3^k}) - K(T_{1+2*3^k}))/2;
(4) eps(u) = (4^{3^k u}-1)/3^{k+1}: additive mod 3^{k+1}, not mod 3^{k+2}  (boundary c = 2k+1).
usage: law.bin N kmax"""
import sys, numpy as np
path, N, kmax = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
mu = np.fromfile(path, dtype=np.float32).astype(np.float64); mu /= mu.sum()
lv = {N: mu}
for k in range(N-1, 0, -1): lv[k] = lv[k+1].reshape(3, -1).sum(axis=0)
def T(j, z, M): return (pow(4, j, 3*M)*z + (pow(4, j, 3*M) - 1)//3) % M
M = 3**12; z = np.arange(0, M, 997)
ok = all(np.array_equal(T(a, T(b, z, M), M), T(a+b, z, M)) for a in (1, 5, 40, 3**5) for b in (2, 7, 81, 1000))
print("(1) group law T_a∘T_b = T_{a+b} mod 3^12 on samples:", ok)
def K(m, j):
    Mm = 3**m; x = np.arange(Mm); v = lv[m]
    return Mm*float(v @ v[T(j, x, Mm)])
for k in range(2, kmax+1):
    a, b = K(k+1, 1 + 3**k), K(k+1, 1 + 2*3**k); p0, p1 = K(k, 1), K(k+1, 1)
    zs = a + b - (3*p0 - p1); sym = (a + b)/2 - p0; J = (a - b)/2
    sk1 = 3**(k+1)*float(lv[k+1] @ lv[k+1]) - 3**k*float(lv[k] @ lv[k]); Jn = J/sk1
    rr = '' if k == 2 else f"  raw ratio {J/Jprev:+.4f}  normalized ratio {Jn/Jnprev:+.4f}"
    Jprev, Jnprev = J, Jn
    print(f"(2,3) k={k}: zero-sum residual {zs:+.1e}; symmetric part {sym:+.5f} vs -S_(k+1)(T1)/2 = {-(p1-p0)/2:+.5f}; antisymmetric J_k = {J:+.5f}  J/s_(k+1) = {Jn:+.5f}{rr}")
for k in range(1, 7):
    P = 3**(k+1); eps = lambda u: (pow(4, 3**k*u, P*3**(k+2)) - 1)//P
    add1 = all((eps(u1+u2) - eps(u1) - eps(u2)) % 3**(k+1) == 0 for u1 in range(1, 30) for u2 in range(1, 30))
    add2 = all((eps(u1+u2) - eps(u1) - eps(u2)) % 3**(k+2) == 0 for u1 in range(1, 30) for u2 in range(1, 30))
    print(f"(4) k={k}: eps additive mod 3^(k+1) [c<=2k+1]: {add1};  mod 3^(k+2) [c=2k+2]: {add2}")
