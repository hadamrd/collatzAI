"""e237: renewal criterion for phi_r = f_r(B_r(-1)) (see e235).

Tied state: carry ct = 0 and D = 0 (the two words have, so far, an exact first-order overlap at g = -1).
From tied, equal letters (x = y) return at once: weight 3 * sum p^2 = A2 per digit.
Unequal letters (same parity) start an untied excursion; g_j := 3^j * weight of excursions of length j that pass every
digit condition and first return to (0, 0) after j digits.  The tied mass then grows at rate lambda solving
  1 = A2/lambda + sum_j g_j lambda^(-j),
so phi_r -> 0 geometrically iff A2 + G(1) < 1 with G(1) = sum_j g_j (given the untied rate < 1).
The chain is the one of e235 (intermediate digits only; the final-digit T-correction does not enter the renewal).
Also: G1_tail = 3^J * (mass still in excursion at J) bounds the remaining contribution (it is an upper bound for
the sum of g_j over j > J only if the untied survival does not grow; it is reported as a diagnostic).
Usage: python e237_tied_renewal.py J L DM theta1 ...
"""
import sys
import numpy as np


def excursions(J, L, DM, th):
    p = np.array([(1 - th) * th ** (x - 1) for x in range(1, L + 1)])
    CM = DM // 2 + 1
    nC, nD = 2 * CM + 1, 2 * DM + 1
    w = {1: {}, -1: {}}
    for x in range(1, L + 1):
        for y in range(1, L + 1):
            if (x - y) % 2: continue
            s = 1 if x % 2 == 0 else -1
            w[s][y - x] = w[s].get(y - x, 0.0) + p[x - 1] * p[y - 1]
    # start: one step out of tied with x != y: ct' = 0, D' = y - x (any sign of x; ct' = +-0 = 0)
    W = np.zeros((nC, nD))
    for s in (1, -1):
        for d, wt in w[s].items():
            if d != 0: W[CM, d + DM] += wt
    g = []
    qi = np.arange(nC) - CM
    scale = 3.0  # 3^j normalisation, j = digits elapsed
    for j in range(1, J + 1):
        # digit condition at current digit: 3 | ct + D; then step
        Wq = np.zeros((nC, nD))
        for Di in range(nD):
            D = Di - DM
            ct = 3 * qi - D
            valid = (ct >= -CM) & (ct <= CM)
            Wq[valid, Di] = W[ct[valid] + CM, Di]
        N = np.zeros_like(W)
        for sg, wd in w.items():
            src = Wq if sg == 1 else Wq[::-1, :]
            for d, wt in wd.items():
                if d >= 0: N[:, d:] += wt * src[:, :nD - d]
                else: N[:, :nD + d] += wt * src[:, -d:]
        scale *= 3.0
        ret = N[CM, DM]                      # back at (0, 0): first return
        g.append(scale * ret)
        N[CM, DM] = 0.0                      # absorb
        W = N
        tail = scale * float(W.sum())
    return g, tail


def main():
    J, L, DM = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    for th in [float(t) for t in sys.argv[4:]]:
        A2 = 3 * (1 - th) / (1 + th)
        g, tail = excursions(J, L, DM, th)
        G1 = sum(g)
        # solve 1 = A2/lam + sum g_j lam^-j by bisection on lam in [0.01, 5]
        f = lambda lam: A2 / lam + sum(gj * lam ** -(j + 1) for j, gj in enumerate(g)) - 1
        lo, hi = 0.05, 5.0
        for _ in range(200):
            mid = (lo + hi) / 2
            if f(mid) > 0: lo = mid
            else: hi = mid
        print(f"theta={th}: A2={A2:.6f}  G(1)={G1:.6f}  A2+G(1)={A2 + G1:.6f}  lambda={lo:.6f}  "
              f"g_1..5={[round(x, 6) for x in g[:5]]}  excursion-mass*3^J={tail:.2e}", flush=True)


main()
