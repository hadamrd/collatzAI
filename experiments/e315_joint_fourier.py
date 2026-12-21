"""e315: joint (real x 3-adic) Fourier transform of the Syracuse law along rays (orders 22, JT step 2).

mu_hat(s, x) = E[ e_R(s Y_R) e_3(x Y_3) ],  Tate conventions e_R(t) = exp(-2 pi i t), e_3(t) = exp(2 pi i {t}_3).
Y_R = sum_i 3^i 2^{-A_{i+1}} (real, a.s. convergent for E a > log2 3), Y_3 the same series in Z_3; letters geometric(theta).

Claim tested (the "product-formula ray"): for the GLOBAL rational r = 2^m / 3^k (so |x|_3 = 3^k, |s| = 2^m/3^k),
  e_R(r q) e_3(r q) = conj e_2(r q) for every q in Z[1/6]   (product formula; other places trivial),
so with q_k = sum_{i<k} 3^i 2^{-A_{i+1}} and the tail 3^k 2^{-A_k} Y'  (Y' independent copy):
  mu_hat(r, r) = E[ conj e_2(r q_k) * e_R(r 3^k 2^{-A_k} Y'_R) ]          (exact, per sample)
The 2-adic factor is 1 whenever A_k <= m, and the real factor is ~1 when A_k >= m + O(1); only the local-CLT window
|A_k - m| = O(1) cancels, so the prediction (INFERENCE) is |mu_hat(r_k, r_k)| ~ C / sqrt(k) with m = round(k E a):
joint decay at most k^{-1/2} along this ray (Tao strength k^{-A} for all A fails here).

Checks: (1) per-sample identity direct vs reduced (product formula), error ~1e-10;
        (2) wrong variant: real sign flipped (e_R(+t)) must NOT match;
        (3) controls: (-r, r) (not a global character) and generic rays s = c 3^k, x = 3^{-k}.
Usage: python e315_joint_fourier.py [--N 2000000] [--kmax 14] [--thetas 0.5,0.45,0.6]
"""
import argparse
import numpy as np

TWO_PI = 2 * np.pi


def sample(N, theta, k, nterms, rng):
    """letters, partial sums A (N x nterms), Y_R, Y_3 mod 3^k (int), A_k."""
    a = rng.geometric(1 - theta, size=(N, nterms)).astype(np.int64)
    A = np.cumsum(a, axis=1)  # A[:, i] = A_{i+1}
    YR = np.zeros(N)
    p3 = 1.0
    for i in range(nterms):
        YR += p3 * np.exp2(-A[:, i].astype(np.float64))
        p3 *= 3.0
    M = 3 ** k
    assert k <= 19, "int64 overflow in 3-adic products for k >= 20 (use the reduced form, e321)"
    inv2 = pow(2, -1, M)
    Y3 = np.zeros(N, dtype=np.int64)
    for i in range(k):
        # 3^i * 2^{-A_{i+1}} mod 3^k
        t = np.array([pow(inv2, int(v), M) for v in range(0, int(A[:, i].max()) + 1)], dtype=np.int64)
        Y3 = (Y3 + (3 ** i) * t[A[:, i]]) % M
    return A, YR, Y3


def joint_char(s, xnum, k, YR, Y3, sign=-1):
    """E e_R(s Y_R) e_3(x Y_3) with x = xnum / 3^k (xnum integer); per-sample values."""
    M = 3 ** k
    frac3 = ((xnum % M) * Y3 % M) / M  # {x Y_3}_3 in [0,1); Y3 already mod 3^k
    return np.exp(1j * TWO_PI * (sign * s * YR + frac3))


def reduced(m, k, A, YR_tail):
    """conj e_2(r q_k) * e_R(r 3^k 2^{-A_k} Y'_R), r = 2^m/3^k; YR_tail = tail series (from index k)."""
    N = A.shape[0]
    Ak = A[:, k - 1]
    E = np.maximum(Ak - m, 0)
    assert E.max() < 63
    # value V = sum_{i<k} 3^{i-k} 2^{E-(A_{i+1}-m)} mod 2^E, only terms with A_{i+1} > m matter
    V = np.zeros(N, dtype=np.uint64)
    mod64 = np.uint64(0)  # natural uint64 overflow = arithmetic mod 2^64
    inv3 = pow(3, -1, 2 ** 64)
    for i in range(k):
        e = A[:, i] - m
        mask = e > 0
        if not mask.any():
            continue
        c = np.uint64(pow(inv3, k - i, 2 ** 64))
        sh = (E - e).astype(np.uint64)
        term = (c * (np.uint64(1) << sh)) * mask.astype(np.uint64)
        V = V + term
    maskE = (np.uint64(1) << E.astype(np.uint64)) - np.uint64(1)
    frac2 = (V & maskE).astype(np.float64) / np.exp2(E.astype(np.float64))
    r = 2.0 ** m / 3.0 ** k
    real_tail = r * YR_tail  # r * 3^k 2^{-A_k} Y'_R expressed directly as r * (Y_R - q_k)
    return np.exp(-1j * TWO_PI * frac2) * np.exp(-1j * TWO_PI * real_tail)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--N", type=int, default=2_000_000)
    ap.add_argument("--kmax", type=int, default=14)
    ap.add_argument("--thetas", default="0.5,0.45,0.6")
    ap.add_argument("--nterms", type=int, default=0)
    args = ap.parse_args()
    rng = np.random.default_rng(315)
    for theta in [float(t) for t in args.thetas.split(",")]:
        Ea = 1 / (1 - theta)
        nterms = args.nterms or int(60 / (Ea - np.log2(3))) + 40
        print(f"\n=== theta={theta}  E a={Ea:.4f}  nterms={nterms}  N={args.N}")
        print(" k   m  |s|=2^m/3^k   |mu(r,r)|  sqrt(k)|mu|  |mu(-r,r)|  |mu(c3^k,3^-k)| c=0,.37,1   s.e.")
        for k in range(2, args.kmax + 1, 2 if args.kmax > 10 else 1):
            m = int(round(k * Ea))
            A, YR, Y3 = sample(args.N, theta, k, nterms, rng)
            r = 2.0 ** m / 3.0 ** k
            xnum = (2 ** m) % (3 ** k)
            d = joint_char(r, xnum, k, YR, Y3)
            if k <= 8:  # identity check on a subsample
                n0 = min(200_000, args.N)
                qk = np.zeros(n0)
                for i in range(k):
                    qk += 3.0 ** i * np.exp2(-A[:n0, i].astype(np.float64))
                red = reduced(m, k, A[:n0], YR[:n0] - qk)
                err = np.max(np.abs(d[:n0] - red))
                wrong = joint_char(r, xnum, k, YR[:n0], Y3[:n0], sign=+1)
                werr = np.abs(wrong.mean() - red.mean())
                print(f"   [check k={k}: per-sample |direct-reduced| max {err:.1e}; wrong-sign mean gap {werr:.3f}]")
            mu = abs(d.mean())
            anti = abs(joint_char(-r, xnum, k, YR, Y3).mean())
            gen = [abs(joint_char(c * 3.0 ** k, 1, k, YR, Y3).mean()) for c in (0.0, 0.37, 1.0)]
            se = 1 / np.sqrt(args.N)
            print(f"{k:2d} {m:3d}  {r:10.3e}   {mu:.4f}    {np.sqrt(k)*mu:.4f}    {anti:.4f}    "
                  + "  ".join(f"{g:.4f}" for g in gen) + f"   {se:.1e}")
            del A, YR, Y3, d


if __name__ == "__main__":
    main()
