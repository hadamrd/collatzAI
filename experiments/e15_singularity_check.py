"""Exp 15: validate the Lean encoding of KLSingularity.lean against the real KL limit chain (lambda = 2).

Checks, at N <= 8 (<= 6561 states, < 1 s):
 (a) key lemma brute force: 3^(j+1) | f3(y)+1  <=>  3^j | y+1, with f3(y) = (3y+1)*h mod 3^N, h = (3^N+1)/2.
     Control: a wrong inverse h' = h+1 must break it.
 (b) the stationary pi of the chain (f1 = y/4, f2 = (3y+2)/4, f3; p = 1/4, 1/4, 1/2) satisfies the Lean hypothesis
     hstat (residual), mass N 1 = 1, and the conclusion 3^i * mass(1+i) >= (3/2)^i.
     Control: the bound with ratio 0.6 instead of 1/2 (i.e. (1.8)^i) must fail somewhere, showing the check bites.
"""
import sys
import numpy as np

sys.stdout.reconfigure(encoding='utf-8')


def maps(N, hfix=None):
    M = 3 ** N
    y = np.arange(M, dtype=np.int64)
    inv4 = pow(4, -1, M)
    h = (M + 1) // 2 if hfix is None else hfix
    return M, y, (y * inv4) % M, ((3 * y + 2) * inv4) % M, ((3 * y + 1) * h) % M


def key_ok(N, hfix=None):
    M, y, _, _, f3 = maps(N, hfix)
    for j in range(N):
        lhs = (f3 + 1) % 3 ** (j + 1) == 0
        rhs = (y + 1) % 3 ** j == 0
        if not np.array_equal(lhs, rhs):
            return False
    return True


def stationary(N):
    M, y, f1, f2, f3 = maps(N)
    pi = np.where(y % 3 == 2, 3.0 / M, 0.0)
    for _ in range(100000):
        new = np.zeros(M)
        np.add.at(new, f1, 0.25 * pi); np.add.at(new, f2, 0.25 * pi); np.add.at(new, f3, 0.5 * pi)
        if np.abs(new - pi).sum() < 1e-14:
            pi = new; break
        pi = new
    new = np.zeros(M)
    np.add.at(new, f1, 0.25 * pi); np.add.at(new, f2, 0.25 * pi); np.add.at(new, f3, 0.5 * pi)
    return M, y, pi, np.abs(new - pi).max()


for N in range(2, 9):
    print(f"N={N}: key lemma {key_ok(N)}   control (wrong h) {key_ok(N, (3 ** N + 1) // 2 + 1)}")

print()
for N in (6, 8):
    M, y, pi, res = stationary(N)
    mass = [pi[(y + 1) % 3 ** j == 0].sum() for j in range(N + 1)]
    print(f"N={N}: hstat residual {res:.2e}   mass_1 = {mass[1]:.12f}   min pi {pi.min():.2e}")
    ctrl = True
    for i in range(N):
        d = 3 ** i * mass[1 + i]
        ok = d >= 1.5 ** i * mass[1] - 1e-9
        ctrl &= d >= 1.8 ** i * mass[1] - 1e-9
        print(f"   i={i}: d_(1+i)(-1) = {d:10.4f}  >= (3/2)^i = {1.5 ** i:9.4f}  {ok}   ratio {mass[1 + i] / mass[i] if i else float('nan'):.4f}")
    print(f"   control (1.8)^i bound holds everywhere? {ctrl}  (expect False)")
