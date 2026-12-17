"""Exp 23: block decomposition of the L^2 energy.

Blocks b = (j, c): q_b = g1^j o c, with g1(x) = (x-2)/4, c in {g2(x) = 3x/4, g3(x) = (3x+1)/2}, P(b) = p1^j p_c.
Stationary sample X = q_{b1}(q_{b2}(...)).  Claim (exact):
   ||f_n||^2 = r ||f_{n-1}||^2 + O_{n-1},   r = 3 sum_b P(b)^2,
   O_m = 3 sum_{b != b', cls b = cls b'} P(b) P(b') F_m(beta_bb'),  beta = q_b^{-1} q_b',  F_m(psi) = 3^m sum_z mu_m(z) mu_m(psi z).
Checks the identity for n <= 10 (blocks with j <= J, tail weight reported), reports O_m, and splits O_m by the depth of beta.
"""
import sys, math
from fractions import Fraction as Fr
import numpy as np

ALPHA = math.log2(3)
lam = float(sys.argv[1]) if len(sys.argv) > 1 else 2.0
g = lam ** -2 + (lam ** (ALPHA - 2) + lam ** (ALPHA - 1)) / 3
p1, p2, p3 = lam ** -2 / g, lam ** (ALPHA - 2) / (3 * g), lam ** (ALPHA - 1) / (3 * g)
N = 10; M = 3 ** N; J = 24
x = np.arange(M, dtype=np.int64); i4, i2 = pow(4, -1, M), pow(2, -1, M)
G1, G2, G3 = ((x - 2) * i4) % M, (3 * x * i4) % M, ((3 * x + 1) * i2) % M
rho = np.full(M, 1.0 / M)
for _ in range(3000):
    new = np.zeros(M); np.add.at(new, G1, p1 * rho); np.add.at(new, G2, p2 * rho); np.add.at(new, G3, p3 * rho)
    if np.abs(new - rho).sum() < 1e-15: rho = new; break
    rho = new
mu = lambda m: np.bincount(x % 3 ** m, weights=rho, minlength=3 ** m)
norm2 = lambda m: 3 ** m * float((mu(m) ** 2).sum())

# blocks as exact rational affine maps q(x) = s x + t
blocks = []
for j in range(J + 1):
    s1, t1 = Fr(1, 4 ** j), -Fr(2, 3) * (1 - Fr(1, 4 ** j))          # g1^j
    for (sc, tc, pc, name) in ((Fr(3, 4), Fr(0), p2, 'g2'), (Fr(3, 2), Fr(1, 2), p3, 'g3')):
        blocks.append((s1 * sc, s1 * tc + t1, p1 ** j * pc, (j, name)))
tail = 1 - sum(b[2] for b in blocks)
r_exact = 3 * (p2 ** 2 + p3 ** 2) / (1 - p1 ** 2)
r_trunc = 3 * sum(b[2] ** 2 for b in blocks)


def modp(q, m):
    return (q.numerator * pow(q.denominator, -1, m)) % m


def depth(u, t, m):
    k = 0
    while k < m and (u - 1) % 3 ** (k + 1) == 0 and t % 3 ** (k + 1) == 0: k += 1
    return k


print(f"lam={lam} p=({p1:.4f},{p2:.4f},{p3:.4f})  r={r_exact:.6f} (truncated {r_trunc:.6f}), block tail weight {tail:.1e}")
for n in range(2, N + 1):
    m = n - 1; mm = 3 ** m; mu_m = mu(m); z = np.arange(mm, dtype=np.int64)
    O = 0.0; by_depth = {}
    for (sb, tb, Pb, _) in blocks:
        for (sb2, tb2, Pb2, _) in blocks:
            if (sb, tb) == (sb2, tb2): continue
            dt = tb2 - tb
            if modp(dt, 3) != 0: continue                               # class compatibility
            u = sb2 / sb; t = dt / sb                                  # beta(x) = u x + t, unit u, t in Z_3
            um, tm = modp(u, mm), modp(t, mm)
            F = mm * float(np.dot(mu_m, mu_m[(um * z + tm) % mm]))
            w = 3 * Pb * Pb2 * F
            O += w; d = depth(um, tm, m); by_depth[d] = by_depth.get(d, 0) + w
    lhs, rhs = norm2(n), r_trunc * norm2(m) + O
    dd = ", ".join(f"d{k}:{v:.4f}" for k, v in sorted(by_depth.items()))
    print(f" n={n:2d}: ||f_n||^2={lhs:.6f}  r||f_n-1||^2+O = {rhs:.6f}  (diff {lhs-rhs:+.1e})   O_{m}={O:.5f}   by depth of beta: {dd}", flush=True)
