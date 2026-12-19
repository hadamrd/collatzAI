"""e194 (item 205a): verify the affine-average representation
   f_{2k}(x) = 3^{2k} * sum_{words w valid for x} p(w) * nu_k(y_w(x)),  y_w(x) = (2^{A_w} x - c_w)/3^k mod 3^k,
   F_w(y) = (3^k y + c_w)/2^{A_w},  c_{w a} = 3 c_w + 2^{A_w},  A_{w a} = A_w + a.
Equivalently R_k(x) = f_{2k}(x)/f_k(x mod 3^k) = sum_w ptilde_w f_k(2^{A_w} t + tau_w)  (x = xbar + 3^k t).
usage: law.bin N theta k AMAX"""
import sys, numpy as np, itertools
path, N, th, k, AMAX = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
mu = np.fromfile(path, dtype=np.float32).astype(np.float64); mu /= mu.sum()
lv = {N: mu}
for j in range(N-1, 0, -1): lv[j] = lv[j+1].reshape(3, -1).sum(axis=0)
M2, M1 = 3**(2*k), 3**k; x = np.arange(M2, dtype=np.int64)
acc = np.zeros(M2); wsum = 0.0; nw = 0
def rec(depth, A, c, p):
    global acc, wsum, nw
    if depth == k:
        t = (pow(2, A, M2)*x - (c % M2)) % M2; ok = t % M1 == 0
        acc[ok] += p*lv[k][(t[ok]//M1) % M1]; wsum += p; nw += 1; return
    for a in range(1, AMAX - A - (k - depth - 1) + 1):
        rec(depth+1, A+a, 3*c + 2**A, p*(1-th)*th**(a-1))
rec(0, 0, 0, 1.0)
f2k = M2*acc; ref = M2*lv[2*k]
print(f"k={k}: {nw} words, total word weight {wsum:.12f} (truncation {1-wsum:.2e}); max |f_2k(formula) - f_2k(law)| = {np.abs(f2k-ref).max():.3e} (max f {ref.max():.3f})")
