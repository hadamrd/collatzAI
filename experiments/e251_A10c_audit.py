"""e251: audit of BetA10c (Theorem A from a numerical certificate; instance theta = 63/125 = 0.504).
Certificate: rho_b(t) := 3 s + 9 s (Hm + Hp) <= 1 - 9/C, s = (1-t)/(1+t)  (definitions transcribed in e249).
Checks: the certificate at t = 63/125, C = 150000 holds exactly; the true truncated rho_K stays below rho_b
(K up to 24) and approaches it.
Wrong variants: W1 the certificate at t = 5039/10000 (just below theta* = 0.503973) must fail for EVERY C
(rho_b > 1); W2 at t = 63/125 with C = 100000 must fail (1 - 9/C too small)."""
import sys
from fractions import Fraction as Fr
src = open('e249_A10b_audit.py', encoding='utf-8').read().split('bad_imp = bad_conv')[0]
exec(src)

def rho_b(t):
    s = (1 - t) / (1 + t); return 3 * s + 9 * s * (Hm(t) + Hp(t))
t = Fr(63, 125); C = Fr(150000)
print(f"rho_b(0.504) = {float(rho_b(t)):.8f}; certificate <= 1 - 9/C: {rho_b(t) <= 1 - 9 / C}")
def rho_K(t, K):
    P = [pgeo(t, a) for a in range(K)]
    S2 = sum(p * p for p in P)
    w = sum(P[a] * P[u] * P[b] * P[v] for a in range(K) for b in range(K) if a != b and a % 6 == b % 6
            for u in range(K) for v in range(K) if T3b(a, u, b, v))
    return 3 * S2 + 9 * w
bad = 0
for K in (8, 16, 24):
    r = rho_K(t, K); bad += r > rho_b(t)
    print(f"  K={K}: rho_K = {float(r):.8f}")
print(f"rho_K <= rho_b: BAD {bad}")
tw = Fr(5039, 10000)
print(f"W1 (theta=0.5039): rho_b = {float(rho_b(tw)):.8f} > 1: {rho_b(tw) > 1}  (certificate impossible for any C)")
print(f"W2 (C=100000): certificate holds: {rho_b(t) <= 1 - Fr(9, 100000)}  (must be False)")
