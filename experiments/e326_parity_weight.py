"""e326: parity weight rho on the solenoid (orders 26, T; adelic 15).

S = (R x Q3)/Z[1/3]; fundamental domain [0,1) x Z3 via z = (frac Y_R, Y_3 - floor Y_R).  The two lifts to
S2 = (R x Q3)/2Z[1/3] differ by the parity bit b = floor(Y_R) mod 2.  rho(cell) = P(b = 0 | z in cell).
Lemma T1 (paper): if rho in (0,1) a.e. on {g_S > 0} then g_S > 0 a.e. (P).  A tile forces rho in {0,1} on a set of
positive measure (Lemma Z + T1).  Probe: cells = real bins of width 2^-R x 3-adic classes mod 3^J; report the
fraction of cells (and of mass) with rho = 0 or 1 among cells with >= nmin samples, vs a binomial null.
Mode --scan: one sample, many resolutions; prints the bias-corrected mass-weighted mixing
  H = sum_cells n * c0 c1/(n(n-1)) / N  (estimates E[rho(1-rho)]); H -> 0 under refinement <=> parity is a function of z.
Usage: python e326_parity_weight.py [--chunks 50] [--R 8] [--J 6] [--scan]
"""
import argparse
import numpy as np
from scipy.stats import binom


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--chunks", type=int, default=50)
    ap.add_argument("--R", type=int, default=8)
    ap.add_argument("--J", type=int, default=6)
    ap.add_argument("--theta", type=float, default=0.5)
    ap.add_argument("--scan", action="store_true")
    a = ap.parse_args()
    rng = np.random.default_rng(326)
    nterms = int(60 / (1 / (1 - a.theta) - np.log2(3))) + 40
    if a.scan:
        return scan(a, rng, nterms)
    M = 3 ** a.J
    inv2 = pow(2, -1, M)
    ncell = (2 ** a.R) * M
    c0 = np.zeros(ncell, np.int64); c1 = np.zeros(ncell, np.int64)
    for _ in range(a.chunks):
        N = 1_000_000
        A = np.cumsum(rng.geometric(1 - a.theta, size=(N, nterms)), axis=1)
        YR = np.zeros(N); p3 = 1.0
        for i in range(nterms):
            YR += p3 * np.exp2(-A[:, i].astype(float)); p3 *= 3.0
        Y3 = np.zeros(N, np.int64)
        tab = {}
        for i in range(a.J):
            t = np.array([pow(inv2, int(v), M) for v in range(int(A[:, i].max()) + 1)], np.int64)
            Y3 = (Y3 + (3 ** i) * t[A[:, i]]) % M
        fl = np.floor(YR).astype(np.int64)
        zr = np.minimum(((YR - fl) * 2 ** a.R).astype(np.int64), 2 ** a.R - 1)
        z3 = (Y3 - fl) % M
        cell = zr * M + z3
        b = fl % 2
        c0 += np.bincount(cell[b == 0], minlength=ncell); c1 += np.bincount(cell[b == 1], minlength=ncell)
    n = c0 + c1
    print(f"theta={a.theta} N={a.chunks}e6 cells={ncell} (2^{a.R} x 3^{a.J}); empty g_S cells: {(n == 0).sum()}")
    for nmin in (50, 200, 1000):
        sel = n >= nmin
        if not sel.any(): continue
        ext = sel & ((c0 == 0) | (c1 == 0))
        rho = c0[sel] / n[sel]
        # expected number of extreme cells under a null with the cell's own rho clipped away from {0,1}: compare to
        # binomial with p = global mean
        pbar = c0.sum() / n.sum()
        exp_ext = (binom.pmf(0, n[sel], pbar) + binom.pmf(n[sel], n[sel], pbar)).sum()
        print(f"  n>={nmin:5d}: cells {sel.sum():7d}  rho mean {rho.mean():.4f} sd {rho.std():.4f}  min {rho.min():.4f} max {rho.max():.4f}"
              f"  extreme(rho in {{0,1}}) {ext.sum()} (null at pbar {exp_ext:.2e}),  mass share of extreme {n[ext].sum()/n.sum():.2e}")
    q = np.quantile(c0[n >= 200] / n[n >= 200], [0.001, 0.01, 0.1, 0.5, 0.9, 0.99, 0.999])
    print("  rho quantiles (n>=200):", " ".join(f"{x:.3f}" for x in q))


def scan(a, rng, nterms):
    RES = [(3, 2), (4, 3), (5, 3), (6, 4), (7, 5), (8, 5), (9, 6), (10, 7), (11, 7), (12, 8)]
    Jmax = max(j for _, j in RES); M = 3 ** Jmax; inv2 = pow(2, -1, M)
    acc = {r: (np.zeros((2 ** r[0]) * 3 ** r[1], np.int64), np.zeros((2 ** r[0]) * 3 ** r[1], np.int64)) for r in RES}
    Ntot = 0
    for _ in range(a.chunks):
        N = 1_000_000
        A = np.cumsum(rng.geometric(1 - a.theta, size=(N, nterms)), axis=1)
        YR = np.zeros(N); p3 = 1.0
        for i in range(nterms):
            YR += p3 * np.exp2(-A[:, i].astype(float)); p3 *= 3.0
        Y3 = np.zeros(N, np.int64)
        for i in range(Jmax):
            t = np.array([pow(inv2, int(v), M) for v in range(int(A[:, i].max()) + 1)], np.int64)
            Y3 = (Y3 + (3 ** i) * t[A[:, i]]) % M
        fl = np.floor(YR).astype(np.int64); b = fl % 2; fr = YR - fl; z3full = (Y3 - fl) % M
        for (R, J) in RES:
            zr = np.minimum((fr * 2 ** R).astype(np.int64), 2 ** R - 1)
            cell = zr * 3 ** J + z3full % 3 ** J
            c0, c1 = acc[(R, J)]
            c0 += np.bincount(cell[b == 0], minlength=len(c0)); c1 += np.bincount(cell[b == 1], minlength=len(c1))
        Ntot += N
    print(f"theta={a.theta} N={Ntot:.0e}: mixing H = E[rho(1-rho)] (bias-corrected) vs resolution; cell volume = 2^-R 3^-J")
    for (R, J) in RES:
        c0, c1 = acc[(R, J)]; n = c0 + c1; ok = n >= 2
        H = (n[ok] * c0[ok] * c1[ok] / (n[ok] * (n[ok] - 1))).sum() / Ntot
        print(f"  R={R:2d} J={J}  vol={2.0**-R*3.0**-J:.2e}  cells={len(n):8d}  mean n/cell={Ntot/len(n):9.1f}  H={H:.4f}  4H={4*H:.4f}", flush=True)


if __name__ == "__main__":
    main()
