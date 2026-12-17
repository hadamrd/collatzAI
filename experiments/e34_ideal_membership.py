"""Exp 34: cycles as ideal membership.  Claim: for gcd(L,k)=1, with D = 2^L - 3^k,
     Z[Z]/(Z^k - 2, Z^L - 3)  is  Z/D   (Z -> u),   because Res(Z^k-2, Z^L-3) = +-D.
So an integer cycle with parity word v exists  <=>  P_v(Z) lies in the ideal (Z^k - 2, Z^L - 3) of Z[Z]
                                               <=>  P_v(alpha)/(alpha^L - 3) is in Z[alpha], alpha = 2^(1/k).
Test on the 3x+1 cycle through -17 (L=11, k=7, D=-139) against all other words of that shape.  Exact arithmetic."""
import sys, itertools
from sympy import symbols, Poly, resultant, QQ, invert, rem
sys.stdout.reconfigure(encoding='utf-8')
Z = symbols('Z')
L, k = 11, 7
D = 2 ** L - 3 ** k
m = Poly(Z ** k - 2, Z, domain=QQ)
print("resultant(Z^k-2, Z^L-3) =", resultant(Z ** k - 2, Z ** L - 3, Z), "  D =", D)
pi = rem(Poly(Z ** L - 3, Z, domain=QQ), m)
pinv = invert(pi, m)

def Pv(pos):      # pos = positions of odd steps; c_v = sum 3^(k-1-i) 2^(pos_i);  2 = Z^k, 3 = Z^L
    return Poly(sum(Z ** (L * (k - 1 - i) + k * j) for i, j in enumerate(pos)), Z, domain=QQ)

def cv(pos): return sum(3 ** (k - 1 - i) * 2 ** j for i, j in enumerate(pos))

cyc = (0, 1, 2, 3, 5, 6, 7)
q = rem(rem(Pv(cyc), m) * pinv, m)
print("cycle word of -17: c_v =", cv(cyc), "= D *", cv(cyc) // D, "  c_v mod D =", cv(cyc) % D)
print("  P_v(alpha)/(alpha^L-3) coefficients:", q.all_coeffs())
print("  integral:", all(c.q == 1 for c in map(lambda c: QQ(c), q.all_coeffs())) if False else all(c.denominator == 1 for c in q.all_coeffs()))
n_int = n_div = agree = tot = 0
for pos in itertools.combinations(range(L), k):
    tot += 1
    qq = rem(rem(Pv(pos), m) * pinv, m)
    integral = all(c.denominator == 1 for c in qq.all_coeffs())
    div = cv(pos) % D == 0
    n_int += integral; n_div += div; agree += (integral == div)
print(f"all {tot} words of shape (L={L}, k={k}):  D | c_v for {n_div},  ideal membership for {n_int},  criteria agree on {agree}")
