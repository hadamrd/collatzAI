"""e388: the untied decay rate of the -1 pair chain is the "odd-locked" rate kappa0 = 3(1-theta)^2/(1-theta^4).

Context: phi_r = f_r(B_r(-1)) (outline 5b, e235, e237).  The renewal criterion phi_r -> 0 iff A2 + G(1) < 1 needs
the premise "untied survival rate < 1" (INFERENCE so far).  Structural candidate for that rate:
  odd-locked pairs.  If the difference walk is frozen at D (4 | D), the normalized carry sits at c = -D/4, and every
  further letter pair is equal and odd (x = y odd), then the step c -> (-1)^x (c + D)/3 = -(c + D)/3 fixes c = -D/4 and
  the digit condition 3 | c + D = 3D/4 always passes.  Per-digit weight: 3 * sum_{x odd} p_x^2 = 3(1-theta)^2/(1-theta^4).
  (Even-locked analogue, c = D/2 with x = y even: 3(1-theta)^2 theta^2/(1-theta^4), smaller.)
  At g = -1 these are pairs whose letter sums differ by D and whose later letters are equal and odd: the derivative
  sum sum_i 3^i eps_i D_i has an alternating tail D sum (-3)^i = D/4, which the prefix cancels exactly.
Claim checked: the per-digit ratio of the untied excursion mass 3^j * (mass not yet returned to tied) tends to
  max(kappa0, rest) and equals kappa0 for theta near 1/2; the dominant states at large j are (c, D) = (-D/4, D).
Chain: exactly e237's (same transitions; copied, e237 runs on import).
Wrong variant (must fail): the even-locked rate 3(1-theta)^2 theta^2/(1-theta^4) as predictor.
Usage: python e388_untied_rate_minus1.py J L DM theta1 ...
"""
import sys
import numpy as np


def run(J, L, DM, th):
    p = np.array([(1 - th) * th ** (x - 1) for x in range(1, L + 1)])
    CM = DM // 2 + 1
    nC, nD = 2 * CM + 1, 2 * DM + 1
    w = {1: {}, -1: {}}
    for x in range(1, L + 1):
        for y in range(1, L + 1):
            if (x - y) % 2: continue
            s = 1 if x % 2 == 0 else -1
            w[s][y - x] = w[s].get(y - x, 0.0) + p[x - 1] * p[y - 1]
    W = np.zeros((nC, nD))
    for s in (1, -1):
        for d, wt in w[s].items():
            if d != 0: W[CM, d + DM] += wt
    qi = np.arange(nC) - CM
    mass = []
    for j in range(1, J + 1):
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
        N[CM, DM] = 0.0
        W = N * 3.0                     # keep 3^j normalisation inside
        mass.append(float(W.sum()))
    # dominant states at the end (state = carry index before the digit test, D)
    flat = np.argsort(W.ravel())[::-1][:6]
    top = [(int(i // nD) - CM, int(i % nD) - DM, W.ravel()[i] / W.sum()) for i in flat]
    return mass, top


def main():
    J, L, DM = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    for th in [float(t) for t in sys.argv[4:]]:
        mass, top = run(J, L, DM, th)
        k0 = 3 * (1 - th) ** 2 / (1 - th ** 4); ke = k0 * th ** 2
        rat = [mass[j] / mass[j - 1] for j in range(1, len(mass))]
        print(f"theta={th}: kappa0(odd-locked)={k0:.6f}  even-locked={ke:.6f}  rho0={(1/(1+th))**2+(th/(1+th))**2:.6f}")
        print("   untied ratio at j =", {j + 1: round(rat[j - 1], 6) for j in (5, 10, 20, 40, J - 1) if j - 1 < len(rat)})
        print("   final ratio / kappa0 =", round(rat[-1] / k0, 6), "  final ratio / even-locked =", round(rat[-1] / ke, 3))
        print("   top states (carry-before-test, D, share):", [(c, D, round(s, 4)) for c, D, s in top], flush=True)


main()
