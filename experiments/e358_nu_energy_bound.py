"""e358: two-sided bound for the energy ratio of the blow-up measure nu = law(A, B) at g = -1 (follow-up to e357).

Claim (PROVED paper, two lines; checked here): with r_n = 3^n sum nu(A mod 3^n, B mod 3^n)^2 and A2 = 3(1-th)/(1+th),
    A2 <= r_n / r_{n-1} <= A2 (1 + th^6)/(1 - th^6).
Reason: A mod 3 fixes the parity of the first letter a, so a colliding pair has a = b mod 2 and A' = A'' mod 3^(n-1);
then B collides iff 3(B'' - B') = (a - b)(1 + 3A') mod 3^n, which forces a = b mod 6. The terms a = b give exactly
A2 r_{n-1}; each term a != b is a shifted autocorrelation of nu_{n-1}, at most its value at shift 0 (Cauchy-Schwarz).
Wrong variant (must fail): using a = b mod 12 instead of mod 6 in the upper bound, at large theta.
Usage: python e358_nu_energy_bound.py NMAX theta1 theta2 ...
"""
import sys
import numpy as np
NMAX = int(sys.argv[1]); L = 120

def ratios(th):
    pw = np.array([(1 - th) * th ** (a - 1) for a in range(1, L + 1)]); r = [1.0]; lw = np.ones(1)
    for n in range(1, NMAX + 1):
        m, M = 3 ** (n - 1), 3 ** n; i = np.arange(m * m); Ap, Bp = i % m, i // m
        new = np.zeros(M * M)
        for a in range(1, L + 1):
            if pw[a - 1] < 1e-17: break
            sg = -1 if a % 2 else 1
            A = sg * (1 + 3 * Ap) % M; B = sg * (a * (1 + 3 * Ap) + 3 * Bp) % M
            new += np.bincount(A + M * B, weights=pw[a - 1] * lw, minlength=M * M)
        lw = new; r.append(M * float(lw @ lw))
    return [r[k + 1] / r[k] for k in range(NMAX)]

bad = wrong = 0
for th in map(float, sys.argv[2:]):
    A2 = 3 * (1 - th) / (1 + th); up = A2 * (1 + th ** 6) / (1 - th ** 6); w = A2 * (1 + th ** 12) / (1 - th ** 12)
    q = ratios(th); bad += sum(not (A2 - 1e-9 <= x <= up + 1e-9) for x in q); wrong += sum(x > w + 1e-9 for x in q)
    print(f"theta={th}: A2={A2:.5f} upper={up:.5f} ratios " + " ".join(f"{x:.5f}" for x in q), flush=True)
lo, hi = 0.5, 0.6
for _ in range(60):
    t = (lo + hi) / 2; lo, hi = (t, hi) if 3 * (1 - t) / (1 + t) * (1 + t ** 6) / (1 - t ** 6) > 1 else (lo, t)
print(f"violations: {bad}; wrong variant violated {wrong} times; upper bound < 1 for theta > {hi:.5f}")
