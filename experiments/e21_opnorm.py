"""Exp 21: exact operator norms of the level map R_n : detail_{n-1} -> detail_n,
   R_n D = (I - p1 T)^{-1} (3 p2 S2 D + 3 p3 S3 D),  (T u)(x) = u(4x+2),  (S2 D)(x) = D(4x/3)[x=0 mod 3],
   (S3 D)(x) = D((2x-1)/3)[x=2 mod 3].  Inner products = means (Haar).  Adjoints:
   T* v(z) = v((z-2)/4),  S2* v(y) = v(3y/4)/3,  S3* v(y) = v((3y+1)/2)/3.
Reports ||R_n|| and ||R_n ... R_{n-k+1}||^(1/k) (k = 1..4) by power iteration on the detail spaces.
If the k-level norms drop below 1 for lambda < 2, the coherent worst case cannot persist across levels.
Validation: R applied to the true detail h_{n-1} must give h_n (from Exp 19).
"""
import sys, math
import numpy as np

ALPHA = math.log2(3)


def probs(lam):
    g = lam ** -2 + (lam ** (ALPHA - 2) + lam ** (ALPHA - 1)) / 3
    return lam ** -2 / g, lam ** (ALPHA - 2) / (3 * g), lam ** (ALPHA - 1) / (3 * g)


def ops(n, p):
    p1, p2, p3 = p; m = 3 ** n; m1 = m // 3; y = np.arange(m, dtype=np.int64)
    fwd = (4 * y + 2) % m; inv4 = pow(4, -1, m); bwd = ((y - 2) * inv4) % m
    c0, c2 = y % 3 == 0, y % 3 == 2
    s2 = ((4 * y[c0]) // 3) % m1; s3 = ((2 * y[c2] - 1) // 3) % m1
    z = np.arange(m1, dtype=np.int64)
    s2a = (3 * z * pow(4, -1, m)) % m; s3a = ((3 * z + 1) * pow(2, -1, m)) % m

    def solve(b, idx):                      # (I - p1 P)^{-1} b, P u = u[idx]
        a = b.copy()
        for _ in range(200):
            a_new = b + p1 * a[idx]
            if np.abs(a_new - a).max() < 1e-15 * (1 + np.abs(a).max()): return a_new
            a = a_new
        return a

    def R(D):
        B = np.zeros(m); B[c0] = 3 * p2 * D[s2]; B[c2] = 3 * p3 * D[s3]
        return solve(B, fwd)

    def Rt(v):
        w = solve(v, bwd)
        return p2 * w[s2a] + p3 * w[s3a]     # 3 p_i * (1/3) v(...)
    return R, Rt


def proj(u, n):                              # project onto level-n details (zero mean over lift fibres)
    m1 = 3 ** (n - 1)
    mean = u.reshape(3, m1).mean(axis=0)
    return u - np.tile(mean, 3)


def norm_chain(n, k, p, iters=150, seed=0):
    Rs = {j: ops(j, p) for j in range(n - k + 1, n + 1)}
    rng = np.random.default_rng(seed)
    v = proj(rng.standard_normal(3 ** (n - k)), n - k); v /= np.sqrt(np.mean(v * v))
    val = 0
    for _ in range(iters):
        w = v
        for j in range(n - k + 1, n + 1): w = proj(Rs[j][0](w), j)
        for j in range(n, n - k, -1): w = proj(Rs[j][1](w), j - 1)
        val = np.sqrt(np.mean(w * w)); v = w / val
    return math.sqrt(val) ** (1 / k)


lams = [float(a) for a in sys.argv[1:]] or [2.0, 1.8, 1.5]
for lam in lams:
    p = probs(lam)
    # validation against true detail
    n = 8; M = 3 ** n; x = np.arange(M, dtype=np.int64)
    i4, i2 = pow(4, -1, M), pow(2, -1, M)
    g1, g2, g3 = ((x - 2) * i4) % M, (3 * x * i4) % M, ((3 * x + 1) * i2) % M
    rho = np.full(M, 1.0 / M)
    for _ in range(3000):
        new = np.zeros(M); np.add.at(new, g1, p[0] * rho); np.add.at(new, g2, p[1] * rho); np.add.at(new, g3, p[2] * rho)
        if np.abs(new - rho).sum() < 1e-15: rho = new; break
        rho = new
    f = lambda k: 3 ** k * np.bincount(x % 3 ** k, weights=rho, minlength=3 ** k)
    h = lambda k: f(k) - f(k - 1)[np.arange(3 ** k) % 3 ** (k - 1)]
    R, _ = ops(n, p)
    print(f"lam={lam} p={tuple(round(q, 4) for q in p)}  validation |R h_(n-1) - h_n| = {np.abs(R(h(n - 1)) - h(n)).max():.1e}")
    for k in (1, 2, 3, 4):
        print(f"   ||R_9 ... R_{10 - k}||^(1/{k}) = {norm_chain(9, k, p):.4f}", flush=True)
