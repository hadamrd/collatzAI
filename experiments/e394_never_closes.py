"""e394: the -1 coset never closes at ANY depth for theta in (1/2, 0.50024]: A2 + phi_r >= 1 for every r >= 2.

Ingredients.
  * phi_r lower bounds for r <= R from e235's chain (letters <= L, |D| <= DM; truncation only drops paths), computed in
    float64; all quantities are sums of nonnegative products, so the relative rounding error is <= gamma_N with
    N <= R*(2L + 2*NCL) (NCL letter classes); we use (1 - 1e-9) as the rounding factor (gamma_N ~ 1e-11 here).
  * For r > R: tied states pass the final digit test (the T-twist is vacuous, outline 5b note), so phi_r >= T_r :=
    3^r x (weight of tied states after r letters).  T_r satisfies the renewal inequality
        T_r >= A2 T_{r-1} + sum_{l <= 60} g_l T_{r-l}  with A2 + sum g_l > 1 on (1/2, 0.50024] (e393, PROVED),
    hence T_r >= min_{R-60 < s <= R} T_s for every r > R (a convex combination with total weight >= 1 of earlier values).
  * Interval in theta: grid t_i with step h.  For theta in [t_i, t_i + h]: A2(theta) >= A2(t_i + h), and every path of r
    digits (2r letters) keeps a factor >= (1 - h/(1 - t_i))^(2r) of its weight, so phi_r(theta) >= phi_r(t_i)(...)^(2r),
    and the window values T_s likewise with exponent 2R.  Checked in exact Fractions.
Claim (PROVED given the -1 chain formula and e393): for every theta in (1/2, 0.50024] and every r >= 2,
A2(theta) + phi_r(theta) >= 1, i.e. no depth certifies the -1 coset.
CORRECTION 2026-12-25 (fresh review): this rules out uniform / finite-depth coset certificates only.  Lemma D' needs
only Haar(NC_r) -> 0, and B_r(-1) has measure ~ 3^-r, so one never-closing coset does not obstruct an infinite coset
tree or the per-shell route.  Weights are computed at float(t) (relative error ~1e-12, inside the 1e-9 slack).
Wrong variant (must fail): the same certificate at theta = 0.5003 (beyond theta_c = 0.500242) must fail.
Intervals that fail are bisected (down to h/16) before the certificate is declared failed.
Usage: python e394_never_closes.py [R=150] [L=30] [DM=300] [h=2e-5] [start=1/2]
  (start lets a run cover only [start, 0.50024]; the full claim needs runs whose OK intervals cover (1/2, 0.50024].)
"""
import sys
from fractions import Fraction as F
import numpy as np

R = int(sys.argv[1]) if len(sys.argv) > 1 else 150
L = int(sys.argv[2]) if len(sys.argv) > 2 else 30
DM = int(sys.argv[3]) if len(sys.argv) > 3 else 300
H = F(sys.argv[4]) if len(sys.argv) > 4 else F(2, 10 ** 5)
START = F(sys.argv[5]) if len(sys.argv) > 5 else F(1, 2)
WIN = 60


def run(th):
    """phi_r (r = 2..R) and T_r (r = 1..R) at float theta, e235's chain (copied) plus the tied mass"""
    p = np.array([(1 - th) * th ** (x - 1) for x in range(1, L + 1)])
    CM = DM // 2 + 1
    nC, nD = 2 * CM + 1, 2 * DM + 1
    w = {1: {}, -1: {}}
    for x in range(1, L + 1):
        for y in range(1, L + 1):
            if (x - y) % 2:
                continue
            s = 1 if x % 2 == 0 else -1
            w[s][y - x] = w[s].get(y - x, 0.0) + p[x - 1] * p[y - 1]
    W = np.zeros((2, 3, nC, nD))
    T = lambda a: a * (a + 1) // 2
    for a in range(1, L + 1):
        for b in range(1, L + 1):
            if a == b or (a - b) % 2:
                continue
            W[0, (T(a) - T(b)) % 3, CM, (b - a) + DM] += p[a - 1] * p[b - 1]
    Dv = np.arange(nD) - DM
    phi = {}; tied = {}
    for r in range(1, R + 1):
        tied[r] = 3.0 ** r * float(W[:, 0, CM, DM].sum())
        if r >= 2:
            tot = 0.0
            for si, sg in ((0, 1), (1, -1)):
                for tau in range(3):
                    ct = (np.arange(nC) - CM)[:, None]
                    ok = ((ct + Dv[None, :] + sg * tau) % 3 == 0)
                    tot += float(W[si, tau][ok].sum())
            phi[r] = 3.0 ** r * tot
        if r == R:
            break
        Wq = np.zeros((2, 3, nC, nD))
        qi = np.arange(nC) - CM
        for Di in range(nD):
            D = Di - DM
            ct = 3 * qi - D
            valid = (ct >= -CM) & (ct <= CM)
            Wq[:, :, valid, Di] = W[:, :, ct[valid] + CM, Di]
        N = np.zeros_like(W)
        for sg, wd in w.items():
            qsrc = Wq if sg == 1 else Wq[:, :, ::-1, :]
            if sg == -1:
                qsrc = qsrc[::-1]
            for d, wt in wd.items():
                if d >= 0:
                    N[:, :, :, d:] += wt * qsrc[:, :, :, :nD - d]
                else:
                    N[:, :, :, :nD + d] += wt * qsrc[:, :, :, -d:]
        W = N
    return phi, tied


def A2(t):
    return 3 * (1 - t) / (1 + t)


def certify(t, h, verbose=True):
    phi, tied = run(float(t))
    rnd = 1 - F(1, 10 ** 9)
    fac = lambda r: (1 - h / (1 - t)) ** (2 * r)
    a2 = A2(t + h)
    worst = None
    for r in range(2, R + 1):
        m = a2 + F(phi[r]) * rnd * fac(r) - 1
        if worst is None or m < worst[0]:
            worst = (m, r)
    tmin = min(F(tied[s]) for s in range(R - WIN + 1, R + 1)) * rnd * fac(R)
    mt = a2 + tmin - 1
    ok = worst[0] >= 0 and mt >= 0
    if verbose:
        print(f"  [t, t+h] = [{float(t):.6f}, {float(t + h):.6f}]: min_r<=R (A2+phi_r-1) = {float(worst[0]):+.3e} at r={worst[1]}; "
              f"tail (A2 + window-min T - 1) = {float(mt):+.3e}  {'OK' if ok else 'FAIL'}", flush=True)
    return ok


def main():
    print(f"e394  R={R}, letters<={L}, |D|<={DM}, grid h={float(H):.1e}")
    t = START; end = F(50024, 100000); allok = True

    def cert_split(t, h):
        if certify(t, h):
            return True
        if h <= H / 16:
            return False
        print(f"    bisecting [{float(t):.7f}, {float(t + h):.7f}]", flush=True)
        return cert_split(t, h / 2) and cert_split(t + h / 2, h / 2)

    while t < end:
        h = min(H, end - t)
        allok &= cert_split(t, h)
        t += h
    print(f"=> PROVED on [{float(START):.6f}, 0.50024] (given the -1 chain formula and e393): A2 + phi_r >= 1 for all r >= 2"
          if allok else "=> certificate FAILED")
    print("wrong variant: theta in [0.5003, 0.50032] (beyond theta_c) must FAIL:")
    certify(F(5003, 10000), F(2, 10 ** 5))


if __name__ == '__main__':
    main()
