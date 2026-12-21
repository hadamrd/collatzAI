"""e281: statement audit for BetLayer.orth_twist / twist_totient.
Lean: 3 does not divide g. (a) T^{(n)}_{phi(3^{n+1}) k}(y) = y on [0,3^n); (b) if h on [0,3^{n+1}) is orthogonal to all lifts
G(y mod 3^n), then so is h o T^{(n+1)}_i, for every i.
Exact Fractions: h = random rational minus its fibre means (so h is orthogonal to lifts); G random; g < 40, n <= 3, i <= 6.
WRONG variants (must FAIL): (i) 3 | g (g = 3, 6, 12): orthogonality is lost; (ii) the period one level short,
N = phi(3^n) k at level n, must fail for some g.
Usage: python e281_orth_twist_audit.py
"""
from fractions import Fraction as F
import random
random.seed(281)
T = lambda g, n, c, y: pow(g, 2*c) * (3*y+1) % 3**(n+1) // 3
phi = lambda n: 2 * 3**(n-1) if n >= 1 else 1   # phi(3^n)
fails = checks = 0; w = [0, 0]
for g in list(range(1, 40)):
    for n in range(0, 4):
        N1 = 3**(n+1); Nn = 3**n
        for k in (1, 2, 3):
            for y in range(Nn):
                if g % 3:
                    checks += 1; fails += T(g, n, phi(n+1)*k, y) != y
                    w[1] += T(g, n, phi(n)*k, y) != y
        for trial in range(2):
            h = [F(random.randint(-9, 9), random.randint(1, 5)) for _ in range(N1)]
            for z in range(Nn):
                m = sum(h[z + Nn*j] for j in range(3)) / 3
                for j in range(3): h[z + Nn*j] -= m
            G = [F(random.randint(-9, 9), 7) for _ in range(Nn)]
            assert sum(h[y]*G[y % Nn] for y in range(N1)) == 0
            for i in range(7):
                val = sum(h[T(g, n+1, i, y)] * G[y % Nn] for y in range(N1))
                if g % 3: checks += 1; fails += val != 0
                else: w[0] += val != 0
print(f"checks={checks} failures={fails} (must be 0); wrong variants (i) 3|g, (ii) period phi(3^n): {w} (all > 0)")
print("AUDIT", "PASSED" if fails == 0 and min(w) > 0 else "FAILED")
