"""Exp 19b: sup over non-identity affine isometries psi(y) = u y + b (u in a fixed unit set, b < 27, psi != id mod 3^n)
of |<h_n, h_n o psi>| / ||h_n||^2, for levels n = 4..10.  Does the worst off-identity correlation decay?
Also lists the worst psi.  Cost: ~ 600 maps x 7 levels, < 30 s.
"""
import math
import numpy as np

ALPHA = math.log2(3)
N = 10; M = 3 ** N
x = np.arange(M, dtype=np.int64)
i4, i2 = pow(4, -1, M), pow(2, -1, M)
g1, g2, g3 = ((x - 2) * i4) % M, (3 * x * i4) % M, ((3 * x + 1) * i2) % M
U = [1, -1, 2, -2, 4, -4, 5, -5, 7, -7, 8, -8, 10, -10, 13, -13, 16, -16, 22, -22]
for lam in (2.0, 1.8):
    g = lam ** -2 + (lam ** (ALPHA - 2) + lam ** (ALPHA - 1)) / 3
    p1, p2, p3 = lam ** -2 / g, lam ** (ALPHA - 2) / (3 * g), lam ** (ALPHA - 1) / (3 * g)
    rho = np.full(M, 1.0 / M)
    for it in range(3000):
        new = np.zeros(M)
        np.add.at(new, g1, p1 * rho); np.add.at(new, g2, p2 * rho); np.add.at(new, g3, p3 * rho)
        if np.abs(new - rho).sum() < 1e-15: rho = new; break
        rho = new
    f = lambda n: 3 ** n * np.bincount(x % 3 ** n, weights=rho, minlength=3 ** n)
    print(f"lam={lam}")
    for n in range(4, N + 1):
        m = 3 ** n; y = np.arange(m, dtype=np.int64)
        h = f(n) - f(n - 1)[y % 3 ** (n - 1)]; E = float(np.mean(h * h))
        worst = []
        for u in U:
            for b in range(27):
                if (u - 1) % m == 0 and b % m == 0: continue
                c = float(np.mean(h * h[(u * y + b) % m])) / E
                worst.append((abs(c), c, u, b))
        worst.sort(reverse=True)
        top = ", ".join(f"{c:+.3f}@({u}y+{b})" for _, c, u, b in worst[:4])
        print(f"  n={n:2d}: max |rho| over {len(worst)} maps = {worst[0][0]:.4f}   top: {top}")
