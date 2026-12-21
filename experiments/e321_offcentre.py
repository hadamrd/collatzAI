"""e321: does the resonance survive OFF centre?  mu_hat(r_k + delta, r_k) vs k, r_k = 2^{2k}/3^k, theta = 1/2.

At delta = 0 the leading local-CLT term cancels exactly (C* = 0, e320) and |mu_hat| ~ 0.72 k^{-3/2}.
For fixed delta != 0 the leading term is phi_R(delta) * C* = 0 by asymptotic independence (INFERENCE), so the
prediction is again ~k^{-3/2}. If instead |mu_hat(r_k + delta)| ~ c/sqrt(k), each resonance carries O(1/k) of L^2
mass over an O(1) window in s and sum_k 1/k = infinity (no L^2 density => no tile). This decides between the two.
Chunked MC via the product-formula reduced form (exact per sample, e315 check; avoids int64 3-adic overflow
which corrupted a first run at k >= 20): chi_{r+delta, r}(Y) = chi_{r,r}(Y) * e_R(delta Y_R). Control delta = 0 vs exact e320.
Usage: python e321_offcentre.py [--chunks 8] [--ks 8,16,24,32]
"""
import argparse
import numpy as np
from e315_joint_fourier import reduced


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--chunks", type=int, default=8)
    ap.add_argument("--ks", default="8,16,24,32")
    a = ap.parse_args()
    rng = np.random.default_rng(321)
    deltas = (0.0, 0.05, 0.15, 0.4)
    print(f"theta=0.5, N={a.chunks}e6, s.e.~{1/np.sqrt(a.chunks*1e6):.1e}")
    print(" k   " + "  ".join(f"|mu(r+{d})|  sqrt(k)|.|  k^1.5|.|" for d in deltas))
    for k in [int(x) for x in a.ks.split(",")]:
        m = 2 * k
        r = 2.0 ** m / 3.0 ** k
        xr = (2 ** m) % (3 ** k)
        acc = np.zeros(len(deltas), complex)
        for _ in range(a.chunks):
            N = 1_000_000
            A = np.cumsum(rng.geometric(0.5, size=(N, 184)), axis=1)
            YR = np.zeros(N); qk = np.zeros(N); p3 = 1.0
            for i in range(184):
                t = p3 * np.exp2(-A[:, i].astype(float))
                YR += t
                if i < k:
                    qk += t
                p3 *= 3.0
            base = reduced(m, k, A, YR - qk)
            for i, d in enumerate(deltas):
                acc[i] += (base * np.exp(-2j * np.pi * d * YR)).sum()
            del A, YR, qk, base
        mu = np.abs(acc / (a.chunks * 1e6))
        print(f"{k:2d}  " + "  ".join(f"{v:.5f}   {np.sqrt(k)*v:.4f}   {k**1.5*v:.3f}" for v in mu), flush=True)


if __name__ == "__main__":
    main()
