"""e317: ghost copies at the resonant global rationals (follow-up of e315/e316).

Claim (INFERENCE, to test): for r_k = 2^m/3^k (m ~ k E a) and a FIXED dual offset eta = (delta, y) (delta real,
y in 3^{-j}Z_3 with j << k), mu_hat(r_k + eta) ~ mu_hat(eta) * mu_hat(r_k): eta sees the early letters, the
resonant factor sees A_k's local-CLT window and the last letters (asymptotic independence).
If true, each resonance carries a scaled copy of |mu_hat|^2 of positive mass; with |mu_hat(r_k)| ~ c/sqrt(k) for
~sqrt(k) values of m per level, int |mu_hat|^2 = infinity => no L^2 density => (a.c. <=> tile) no tile.
Check: ratio mu_hat(r+eta) / (mu_hat(eta) mu_hat(r)) ~ 1; control: same eta at a non-resonant (-r, r).
Usage: python e317_ghost.py [--N 2000000] [--ks 6,10,14]
"""
import argparse
import numpy as np
from e315_joint_fourier import sample, joint_char


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--N", type=int, default=2_000_000)
    ap.add_argument("--ks", default="6,10,14")
    ap.add_argument("--theta", type=float, default=0.5)
    args = ap.parse_args()
    rng = np.random.default_rng(317)
    th = args.theta
    Ea = 1 / (1 - th)
    nterms = int(60 / (Ea - np.log2(3))) + 40
    etas = [(0.15, 0), (0.4, 0), (0.0, 1), (0.15, 1), (0.3, 2)]  # (delta, y numerator over 3^1)
    for k in [int(x) for x in args.ks.split(",")]:
        m = int(round(k * Ea))
        A, YR, Y3 = sample(args.N, th, k, nterms, rng)
        r = 2.0 ** m / 3.0 ** k
        M = 3 ** k
        xr = (2 ** m) % M
        mur = joint_char(r, xr, k, YR, Y3).mean()
        print(f"k={k} m={m}  mu(r)={mur:.5f} |{abs(mur):.5f}|  s.e.={1/np.sqrt(args.N):.1e}")
        for dl, yn in etas:
            # eta = (delta, yn/3): 3-adic offset yn/3 = yn*3^{k-1}/3^k
            xe = (yn * 3 ** (k - 1)) % M
            mue = joint_char(dl, xe, k, YR, Y3).mean()
            both = joint_char(r + dl, (xr + xe) % M, k, YR, Y3).mean()
            anti = joint_char(-r + dl, (xr + xe) % M, k, YR, Y3).mean()
            pred = mue * mur
            print(f"   eta=({dl},{yn}/3)  mu(eta)={abs(mue):.4f}  |mu(r+eta)|={abs(both):.5f}  "
                  f"pred={abs(pred):.5f}  ratio={both/pred if abs(pred)>0 else np.nan:.3f}  anti={abs(anti):.5f}")
        del A, YR, Y3


if __name__ == "__main__":
    main()
