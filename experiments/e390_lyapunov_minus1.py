"""e390: Lyapunov (sub-invariant potential) attempt for the untied -1 chain, and its exact obstruction (I42 P1).

Chain and coordinates: e389 (passing states (k, D) in V = {D even, 3k = D mod 4}, tied (0,0) absorbed).
(L) Landing-depth lemma (PROVED, two lines; checked here): for EVERY transition s -> s' (any letter pair, either
    parity), m(s') <= v3(k + D) where m = min(v3(k), v3(k - D)).
    Proof (odd branch): m(s') >= t means d = k (mod 3^(t+1)) and 2d + k + 3D = 0 (mod 3^(t+1)); subtracting twice the
    first gives 3(k + D) = 0 (mod 3^(t+1)).  Even branch: d = -(k + 2D) and 2d = k - D (mod 3^(t+1)) give the same.
(P) Potential omega = beta^m.  Claim checked: sup over the box of row(s) = sum_{passing pairs} 3 w(pair)
    beta^(m(s') - m(s)) (tied landings dropped).  If sup row < 1 on ALL states, the untied mass decays at that rate.
(O) Obstruction (PROVED): the reachable states s_u = (2, -2 + 8*3^u) (c = (3k-D)/4 even; CORRECTION 2026-12-25:
    the first version used 4*3^u, which has c odd, an unreachable sector) have m = 0, v3(k + D) = u, and the odd pair with
    d = k = 2 (weight 3 w_odd(2) = kappa0 theta^2) lands on the lock (0, 8*3^u), depth u.  So
    row(s_u) >= kappa0 theta^2 beta^u, unbounded in u for every beta > 1: no potential of the form beta^m (or any
    function of m alone that grows) certifies the rate on the infinite chain.  Such states need |D| ~ 3^u, i.e. a
    3-adic coincidence k + D = 0 mod 3^u at large size: the miniature form of W_D (near-tied pairs).
Usage: python e390_lyapunov_minus1.py [theta=0.501] [R=300]
"""
import sys
import numpy as np

TH = float(sys.argv[1]) if len(sys.argv) > 1 else 0.501
R = int(sys.argv[2]) if len(sys.argv) > 2 else 300
L = 40
p = [(1 - TH) * TH ** (x - 1) for x in range(1, L + 1)]
wo, we = {}, {}
for x in range(1, L + 1):
    for y in range(1, L + 1):
        if (x - y) % 2:
            continue
        t = wo if x % 2 else we
        t[y - x] = t.get(y - x, 0.0) + p[x - 1] * p[y - 1]
wo = {d: w for d, w in wo.items() if w > 1e-16}
we = {d: w for d, w in we.items() if w > 1e-16}
CAP = 40


def v3a(x):
    x = np.abs(np.asarray(x)).astype(np.int64); v = np.zeros(x.shape, np.int64); y = x.copy(); live = x != 0
    for _ in range(CAP):
        s = live & (y % 3 == 0); v += s; y = np.where(s, y // 3, y); live = s
    v[x == 0] = CAP
    return v


def depth(K, D):
    return np.minimum(v3a(K), v3a(K - D))


def rows(K, D, beta):
    m0 = depth(K, D); row = np.zeros(K.shape); lemma_bad = 0
    u = v3a(K + D)
    for dct, odd in ((wo, 1), (we, 0)):
        for d, w in dct.items():
            if odd:
                ok = (d - K) % 3 == 0; k2 = (d - K) // 3
            else:
                ok = (K + 2 * D + d) % 3 == 0; k2 = (K + 2 * D + d) // 3
            D2 = D + d; ok = ok & ~((k2 == 0) & (D2 == 0))
            m2 = depth(k2, D2)
            lemma_bad += int((ok & (m2 > u) & (u < CAP)).sum())
            row += np.where(ok, 3 * w * beta ** (np.minimum(m2, CAP) - np.minimum(m0, CAP)).astype(float), 0)
    return row, lemma_bad


def main():
    ks = np.arange(-R, R + 1); K, D = np.meshgrid(ks, ks, indexing='ij')
    V = (D % 2 == 0) & ((3 * K - D) % 4 == 0) & ~((K == 0) & (D == 0))
    K = K[V]; D = D[V]
    print(f"e390  theta={TH}, box |k|,|D| <= {R}, {K.size} valid states")
    for beta in (1.2, 1.3, 1.4, 1.5):
        row, bad = rows(K, D, beta)
        i = np.argmax(row)
        print(f"(P) beta={beta}: sup row on box = {row.max():.4f} at (k,D)=({K[i]},{D[i]}), depth {depth(K[i], D[i])}, "
              f"v3(k+D) {v3a(K[i] + D[i])};  landing-depth lemma violations: {bad} (must be 0)")
    k0 = 3 * (1 - TH) ** 2 / (1 - TH ** 4)
    print(f"(O) obstruction family s_u = (2, -2 + 8*3^u), beta = 1.4: kappa0 theta^2 = {k0 * TH ** 2:.4f}")
    for uu in range(1, 13):
        Ku = np.array([2]); Du = np.array([-2 + 8 * 3 ** uu])
        assert (3 * Ku - Du) % 8 == 0     # c even: reachable sector
        r, _ = rows(Ku, Du, 1.4)
        print(f"    u={uu:2d}: row = {r[0]:10.4f}   (lower bound kappa0 theta^2 beta^u = {k0 * TH ** 2 * 1.4 ** uu:10.4f})")


if __name__ == '__main__':
    main()
