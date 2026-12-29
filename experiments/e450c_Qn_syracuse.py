"""e450c: Q_m of the Syracuse variable mod 3^m at theta = 1/2, 0.45, 0.6 by the recursion Y = 2^-a (1 + 3Y') (duality.md section 2)."""
import numpy as np, math, sys
def Qn_syr(n, theta, AMAX=80):
    # law of Y mod 3^m via Y = 2^{-a}(1 + 3Y'), a ~ geometric(theta); Q_m = 3^m sum P^2
    P = np.array([1.0]); Qs = []
    for m in range(1, n + 1):
        M = 3 ** m; Pm = np.zeros(M); x = np.arange(3 ** (m - 1))
        base = (1 + 3 * x) % M
        for a in range(1, AMAX):
            w = (1 - theta) * theta ** (a - 1)
            idx = base * pow(2, -a, M) % M
            np.add.at(Pm, idx, w * P)
        Pm /= Pm.sum(); P = Pm; Qs.append(M * (P ** 2).sum())
    return Qs
Q = Qn_syr(11, 0.5); print('Q_m(theta=1/2), m=1..11:', [round(q, 4) for q in Q])
for th in (0.45, 0.6): print(f'Q_11(theta={th}):', round(Qn_syr(11, th)[-1], 4))
