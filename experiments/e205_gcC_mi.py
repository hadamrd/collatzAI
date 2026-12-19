"""e205 (attack C): entropy (Varju/Kittle-Kogler-type) form of the a.c. problem.
For k = n letters (iid Geom(theta)), Y mod 3^n = O_n mod 3^n.  Joint law of (Y mod 3^n, A_n) from exact class counts
(e202 class_counts, validated).  Reports
  KL_n      = n log 3 - H(Y mod 3^n)                 (a.c. <=> sup_n KL_n < inf, paper/gc_attack_C.md Thm C6)
  d_n       = KL_n - KL_{n-1}                         (non-increasing, Lemma C7)
  I_n       = I(Y mod 3^n ; A_n)
  avgKL_n   = sum_l P(l) KL(h_l) = KL_n + I_n          (class-averaged head KL: the GE statistic)
  KLmode    = KL of the modal class, and window-average over |l - n rho| <= 2 sd.
usage: python e205_gcC_mi.py theta nmin nmax"""
import sys, math
import numpy as np
from e202_gc_test import class_counts


def H(p):
    p = p[p > 0]
    return float(-(p * np.log(p)).sum())


theta = float(sys.argv[1]); nmin, nmax = int(sys.argv[2]), int(sys.argv[3])
rho = 1 / (1 - theta); sd1 = math.sqrt(theta) / (1 - theta)
prevKL = None
print(f"theta={theta} rho={rho:.4f}")
for n in range(nmin, nmax + 1):
    M = 3 ** n
    joint = np.zeros(M); HYgivenA = 0.0; HA = 0.0; mass = 0.0
    klw, ww = 0.0, 0.0
    lmode, pmode, klmode = None, -1.0, None
    sd = sd1 * math.sqrt(n)
    for l in range(n, int(n * rho + 12 * sd + 20)):
        Pl = math.comb(l - 1, n - 1) * (1 - theta) ** n * theta ** (l - n)
        if Pl < 1e-13:
            if l > n * rho:
                break
            continue
        c = class_counts(n, n, l).astype(np.float64)
        h = c / c.sum()
        kl = n * math.log(3) - H(h)
        joint += Pl * h; HYgivenA += Pl * H(h); HA -= Pl * math.log(Pl); mass += Pl
        if abs(l - n * rho) <= 2 * sd:
            klw += Pl * kl; ww += Pl
        if Pl > pmode:
            pmode, lmode, klmode = Pl, l, kl
    joint /= joint.sum()
    HY = H(joint); KL = n * math.log(3) - HY
    I = HY - HYgivenA / mass
    d = "" if prevKL is None else f"{KL - prevKL:.5f}"
    print(f"n={n:2d} mass={mass:.10f} KL_n={KL:.5f} d_n={d:>8s} I_n={I:.5f} avgKL={KL + I:.5f}"
          f"  KL(window avg)={klw / ww:.5f}  KL(mode l={lmode})={klmode:.5f}", flush=True)
    prevKL = KL
