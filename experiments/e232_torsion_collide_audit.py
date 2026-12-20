"""e232: statement audit for BetTorsion.torsion_collide (night loop N3).

Claim (LEAN): if 3^n | h+1 then 3^n | Dh(E,F,n,h)  <=>  E i = F i (mod 2) for all i < n,
with Yh(E,n,h) = sum_{i<n} 3^i h^{E i} (exact integers).
Positive check: random E, F, h = -1 + 3^n t.  Wrong variant (must fail): h = -1 + 3^(n-1) t, t not = 0 mod 3.
"""
import random

random.seed(232)


def Yh(E, n, h):
    return sum(3 ** i * h ** E[i] for i in range(n))


def run(prec_shift, trials=4000):
    bad = 0
    tested = 0
    for _ in range(trials):
        n = random.randint(1, 6)
        E = [random.randint(0, 9) for _ in range(n)]
        # make parity agreement frequent enough to test both directions
        if random.random() < 0.5:
            F = [e + 2 * random.randint(-e // 2, 4) for e in E]
        else:
            F = [random.randint(0, 9) for _ in range(n)]
        F = [max(0, f) for f in F]
        k = n - prec_shift
        t = random.randint(-50, 50)
        if prec_shift and t % 3 == 0:
            t += 1
        h = -1 + 3 ** k * t
        lhs = (Yh(E, n, h) - Yh(F, n, h)) % 3 ** n == 0
        rhs = all(E[i] % 2 == F[i] % 2 for i in range(n))
        tested += 1
        if lhs != rhs:
            bad += 1
    return tested, bad


t, b = run(0)
print(f"claim   (3^n | h+1):     tested={t} BAD={b}")
t, b = run(1)
print(f"variant (3^(n-1) | h+1): tested={t} violations={b}  (must be > 0)")
