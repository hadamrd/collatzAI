"""e495: statement audit for Theorem P2 (paper/ideas.md I94): every order-2 tangent pair with weights q^i has span
N > B(q) = q (sqrt(8q-7) - 1)/2  (~ sqrt(2) q^{3/2}).
Checks: (1) exact identity T_2 = sum c_i m_i - (1/2) sum c_i (c_i = q^i eps_i delta_i, m_i midpoints) on random words
(fractions); (2) B(q) < exact M_q(2) (e489, q = 2..13) and < the real-relaxation values (e493); (3) wrong variants
that must FAIL: 'N >= 3 q^{1.5}' (fails at q = 13) and 'N >= q^2' (fails at q = 7, 13).
Usage: python e495_k2_bound_audit.py
"""
import random
from fractions import Fraction as Fr
from math import comb, sqrt
random.seed(0)
for _ in range(2000):
    q = random.randint(2, 13); L = random.randint(1, 6)
    u = [random.randint(1, 30) for _ in range(L)]; v = [random.randint(1, 30) for _ in range(L)]
    S = Sp = 0; T2 = 0; c = []; m = []
    for i in range(L):
        S += u[i]; Sp += v[i]
        if (S - Sp) % 2: continue  # parity-coupled levels only (T_0 = 0 forces this at every level)
        e = (-1) ** S
        T2 += q ** i * e * (comb(S, 2) - comb(Sp, 2)); c.append(q ** i * e * (S - Sp)); m.append(Fr(S + Sp, 2))
    assert T2 == sum(ci * mi for ci, mi in zip(c, m)) - Fr(sum(c), 2)
print("identity T_2 = sum c m - sum c / 2: OK on 2000 random parity-coupled words")
M = {2: 13, 3: 21, 4: 31, 5: 43, 7: 63, 8: 68, 9: 77, 10: 91, 11: 103, 13: 131}
R = {3: 19.5667, 10: 86.4415, 30: 391.7779, 100: 2203.0894}
B = lambda q: q * (sqrt(8 * q - 7) - 1) / 2
for q in sorted(M): print(f"q={q:3d}  B={B(q):8.2f}  M_q(2)={M[q]:4d}  ok={B(q) < M[q]}  ratio M/q^1.5={M[q]/q**1.5:.2f}")
for q in sorted(R): print(f"q={q:3d}  B={B(q):8.2f}  real R={R[q]:9.2f}  ok={B(q) < R[q]}")
print("wrong variant N >= 3 q^1.5 fails at:", [q for q in M if M[q] < 3 * q ** 1.5])
print("wrong variant N >= q^2 fails at:", [q for q in M if M[q] < q ** 2])
