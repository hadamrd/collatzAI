"""Exp 76: validate the Lean definition `syr` (PhaseEdgesQ.lean) against Tao's law.
Literal transcription:  syr 0 x = [x = 0];  syr (n+1) x = sum_{a < L, (2^a x mod 3^(n+1)) % 3 = 1} P a * syr n ((2^a x mod 3^(n+1)) // 3).
Checks: (i) exact rationals, L = 60, P a = 2^-a (a >= 1), P 0 = 0: syr 2 vs Tao's mod-9 table [0,8,16,0,11,4,0,2,22]/63
(up to truncation 2^-60); (ii) floats vs e72 y_law for n <= 7; (iii) syr_mass: total = (sum P)^n;
(iv) syr_moment_iter: sum syr^q >= (sum P^q)^n for q = 2, 3."""
from fractions import Fraction as F
from functools import lru_cache
import numpy as np


def y_law(N, AMAX=64):            # independent float implementation (same as e72_stage0_reconcile.y_law, theta = 1/2)
    Pf = np.array([2.0 ** -a for a in range(1, AMAX + 1)]); p = None
    for n in range(1, N + 1):
        M = 3 ** n; y = np.arange(M, dtype=np.int64); new = np.zeros(M)
        for a in range(1, AMAX + 1):
            t = (pow(2, a, 3 * M) * y - 1) % (3 * M); ok = t % 3 == 0
            new[ok] += Pf[a - 1] * (p[(t[ok] // 3) % (M // 3)] if n > 1 else 1.0)
        p = new
    return p

L = 60


def P(a):
    return F(0) if a == 0 else F(1, 2 ** a)


@lru_cache(maxsize=None)
def syr(n, x):
    if n == 0:
        return F(1) if x == 0 else F(0)
    M = 3 ** n
    return sum((P(a) * syr(n - 1, (pow(2, a) * x % M) // 3) for a in range(L) if (pow(2, a) * x % M) % 3 == 1), F(0))


tao = [0, 8, 16, 0, 11, 4, 0, 2, 22]
got = [float(syr(2, x) * 63) for x in range(9)]
print("(i) syr 2 x 63:", [round(v, 9) for v in got], " Tao:", tao, " max diff", max(abs(a - b) for a, b in zip(got, tao)))
SP = sum(P(a) for a in range(L))
for n in range(1, 8):
    v = np.array([float(syr(n, x)) for x in range(3 ** n)])
    w = y_law(n); w = w / w.sum() * float(SP ** n)
    mass = sum(syr(n, x) for x in range(3 ** n))
    mom = {q: (sum(syr(n, x) ** q for x in range(3 ** n)), sum(P(a) ** q for a in range(L)) ** n) for q in (2, 3)}
    print(f"(ii-iv) n={n}: max|syr - y_law| = {np.abs(v - w).max():.2e};  mass == (sum P)^n: {mass == SP ** n};  "
          + "  ".join(f"q={q}: sum syr^q >= (sum P^q)^n: {a >= b}" for q, (a, b) in mom.items()), flush=True)
