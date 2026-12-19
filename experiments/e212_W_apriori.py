"""e212 (route W): the PROVED one-step a-priori bound E_{k+1} <= lam1(theta) E_k (k >= 2) and variants.
lam_half: uses only supp(W) = {W = 4,7 mod 9}         (|sigma^(e)| <= 1/2 for 3 not| e)
lam1    : adds the exact relation nu(y) = theta nu(2y), y = 1 mod 3  (|sigma^(e)| <= theta/(1+theta^2))
"""
import numpy as np
for th in [0.5, 0.55, 0.6, 0.65, 0.7, 0.75, 0.8, 0.85, 0.9, 0.95, 0.99, 0.999]:
    A2 = 3 * (1 - th) / (1 + th)
    S = th**2 / (1 - th**2); S3 = th**6 / (1 - th**6); S1 = S - S3
    lam_half = A2 * (1 + S1 + 2 * S3)
    c = th / (1 + th**2)
    lam1 = A2 * (1 + 2 * c * S1 + 2 * S3)
    r = 3 * (1 + th**2) / (1 + th)**2
    print(f"theta={th:6.3f}  A2={A2:.5f}  r(CS)={r:.5f}  lam_half={lam_half:.6f}  lam1={lam1:.6f}  "
          f"(lam1-1)/(1-theta)^2={(lam1-1)/(1-th)**2:.4f}  dim2>={1-np.log(lam1)/np.log(3):.5f}")
