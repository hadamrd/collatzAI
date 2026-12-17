"""Exp 20: where does the residue kappa - p1 = Re<Ta,B>/||a||^2 live?
Pointwise contribution c(x) = (Ta)(x) B(x); report the share of sum c from the ball x = -1 mod 3^j (Haar measure
3^-j), and from the 'singular cloud' = top 1% of |f_n|.  Control: same shares for a ball around a generic point (x=5).
"""
import math
import numpy as np

ALPHA = math.log2(3)
N = 11; M = 3 ** N
x = np.arange(M, dtype=np.int64)
i4, i2 = pow(4, -1, M), pow(2, -1, M)
g1, g2, g3 = ((x - 2) * i4) % M, (3 * x * i4) % M, ((3 * x + 1) * i2) % M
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
    print(f"lam={lam}, p1={p1:.4f}")
    for n in (9, 11):
        m = 3 ** n; y = np.arange(m, dtype=np.int64); fn = f(n)
        a = fn - f(n - 1)[y % 3 ** (n - 1)]
        Ta = a[(4 * y + 2) % m]; B = a - p1 * Ta
        c = Ta * B; tot = c.sum(); E = float(np.mean(a * a))
        line = []
        for j in (1, 2, 3, 4, 6, 8):
            s1 = c[(y + 1) % 3 ** j == 0].sum() / tot
            s2 = c[(y - 5) % 3 ** j == 0].sum() / tot
            line.append(f"j={j}: {s1:+.3f} (ctrl {s2:+.3f})")
        top = np.abs(fn) >= np.quantile(np.abs(fn), 0.99)
        print(f"  n={n}: residue kappa-p1 = {tot/m/E:+.5f}; share from ball(-1,3^-j): " + "; ".join(line)
              + f";  top-1% density cloud share {c[top].sum()/tot:+.3f}")
