"""Exp 40: what exponent the slice framework predicts from the measured decay of min sigma_kappa.

Theorem 19 with loss: if min fibre >= mean * 2^(-f L) at slice kappa, then pi_x(X) >= X^(gamma_f(kappa)),
   gamma_f(kappa) = (H(kappa) - kappa*log2(3) - f) / (1 - kappa*log2(3)).
Pessimistic extrapolation: assume min sigma_kappa keeps decaying EXPONENTIALLY at the rate fitted on r = 7..13
(the data say the true decay is slower).  Resolution r = k = kappa*L, so f = kappa * rate / ln 2.
Then maximise gamma_f over kappa.  Compare with the KL frontier (lambda_14: 0.872; msharpe248 k = 17: 0.895, SOURCED)."""
import sys, math
import numpy as np
sys.stdout.reconfigure(encoding='utf-8')
A = math.log2(3); R = 13
H = lambda k: -(k * math.log2(k) + (1 - k) * math.log2(1 - k))
best = (0, None)
print(" kappa   rate/scale(r=7..13)   f (bits/letter)   gamma_f   [gamma with f=0]")
for kap in np.arange(0.34, 0.505, 0.02):
    mu = np.ones(1); mins = []
    for s in range(1, R + 1):
        M = 3 ** s; new = np.zeros(M); base = (1 + 3 * np.arange(M // 3)) % M
        for b in range(1, int(60 / -math.log2(1 - kap)) + 2):
            np.add.at(new, (base * pow(2, -b, M)) % M, kap * (1 - kap) ** (b - 1) * mu)
        mu = new / new.sum(); live = np.arange(M) % 3 != 0
        mins.append(mu[live].min() * live.sum())
    r = np.arange(1, R + 1)
    rate = -np.polyfit(r[6:], np.log(mins[6:]), 1)[0]
    f = kap * rate / math.log(2)
    g = (H(kap) - kap * A - f) / (1 - kap * A); g0 = (H(kap) - kap * A) / (1 - kap * A)
    best = max(best, (g, kap))
    print(f"  {kap:.2f}        {rate:.4f}               {f:.4f}         {g:.3f}     [{g0:.3f}]", flush=True)
print(f"\n max gamma_f = {best[0]:.3f} at kappa = {best[1]:.2f}  (pessimistic: exponential decay assumed)."
      f"  If the decay is polynomial, f -> 0 and gamma -> 1 as kappa -> 1/2.")
