"""Exp 22: anatomy of the top singular vector v of R_n (n = 9): localisation and location.
Reports: participation ratio PR = (sum v^2)^2 / (N sum v^4) (1 = flat, 1/N = point mass),
share of ||v||^2 in balls around -1 and around the argmax, the argmax's agreement with -1 and with fixed points of
short affine words in {g1^-1 = 4x+2, s2 = 4x/3 (x=0 mod 3), s3 = (2x-1)/3 (x=2 mod 3)}, and the singular value.
Same for the image R v.  Compared with the true detail h_{n-1}.
"""
import sys, math, itertools
from fractions import Fraction as Fr
import numpy as np
sys.path.insert(0, '.')
src = open('e21_opnorm.py').read().split('lams = ')[0]
ns = {}; exec(src, ns)
probs, ops, proj = ns['probs'], ns['ops'], ns['proj']

n = 9
for lam in (2.0, 1.5):
    p = probs(lam); R, Rt = ops(n, p)
    rng = np.random.default_rng(1)
    v = proj(rng.standard_normal(3 ** (n - 1)), n - 1)
    for _ in range(300):
        w = proj(Rt(proj(R(v), n)), n - 1); s = math.sqrt(np.sqrt(np.mean(w * w))); v = w / np.sqrt(np.mean(w * w))
    m1 = 3 ** (n - 1); y = np.arange(m1)
    pr = lambda u: float(np.sum(u * u) ** 2 / (len(u) * np.sum(u ** 4)))
    am = int(np.argmax(np.abs(v)))
    agree = lambda a, b, mm: next((j for j in range(int(round(math.log(mm, 3))), -1, -1) if (a - b) % 3 ** j == 0), 0)
    print(f"lam={lam}: ||R_9|| ~ {s:.4f}   PR(v) = {pr(v):.4f}   argmax |v| at x={am}, agrees with -1 mod 3^{agree(am, -1, m1)}")
    for j in (1, 2, 3, 4, 6):
        sh1 = float(np.sum(v[(y + 1) % 3 ** j == 0] ** 2) / np.sum(v ** 2))
        sh2 = float(np.sum(v[(y - am) % 3 ** j == 0] ** 2) / np.sum(v ** 2))
        print(f"   ball radius 3^-{j} (Haar {3**-j:.4f}): share around -1 {sh1:.3f}, around argmax {sh2:.3f}")
    # fixed points of short words over backward maps acting on x-coords
    B = {'T': (Fr(4), Fr(2)), 'S2': (Fr(4, 3), Fr(0)), 'S3': (Fr(2, 3), Fr(-1, 3))}
    best = []
    for L in range(1, 6):
        for w_ in itertools.product(B, repeat=L):
            A, C = Fr(1), Fr(0)
            for k in w_: a, b = B[k]; A, C = a * A, a * C + b
            if A == 1: continue
            z = C / (1 - A)
            if z.denominator % 3 == 0: continue
            zm = (z.numerator * pow(z.denominator, -1, m1)) % m1
            best.append((agree(am, zm, m1), '.'.join(w_), str(z)))
    best.sort(reverse=True)
    print("   closest fixed points of short words to argmax:", best[:4])
    Rv = R(v); print(f"   image R v: PR {pr(Rv):.4f};  true detail h_(n-1): PR for comparison computed below")
    # true detail PR
    M = 3 ** n; x = np.arange(M, dtype=np.int64); i4, i2 = pow(4, -1, M), pow(2, -1, M)
    g1, g2, g3 = ((x - 2) * i4) % M, (3 * x * i4) % M, ((3 * x + 1) * i2) % M
    rho = np.full(M, 1.0 / M)
    for _ in range(3000):
        new = np.zeros(M); np.add.at(new, g1, p[0] * rho); np.add.at(new, g2, p[1] * rho); np.add.at(new, g3, p[2] * rho)
        if np.abs(new - rho).sum() < 1e-15: rho = new; break
        rho = new
    f = lambda k: 3 ** k * np.bincount(x % 3 ** k, weights=rho, minlength=3 ** k)
    h = f(n - 1) - f(n - 2)[y % 3 ** (n - 2)]
    print(f"   true detail h_(n-1): PR {pr(h):.4f}; overlap |<v,h>|/(|v||h|) = {abs(np.mean(v*h))/math.sqrt(np.mean(v*v)*np.mean(h*h)):.4f};"
          f"  Rayleigh ||R h||/||h|| = {math.sqrt(np.mean(R(h)**2)/np.mean(h*h)):.4f}")
