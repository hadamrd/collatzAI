"""e462: exact-rational audit of external PR #1 (BetA10c sharper constants). rho(theta) = 3s + 9s(Hm + Hp), s = (1-theta)/(1+theta), definitions transcribed from BetA10/BetA10b. Checks rho <= 1 - 9/C and 1 - 9/(C-1) < rho for (63/125, 132635) and (101/200, 3470). Wrong variant: dropping Hp changes C* to 1681."""
from fractions import Fraction as F
def Pgeo(t, a): return F(0) if a == 0 else (1 - t) * t ** (a - 1)
def rep(al): return 6 if al == 0 else al
def G(t, al): return Pgeo(t, rep(al)) / (1 - t ** 6)
def clsN(r, al, be): return al % 2 == be % 2 and (al + 2 * be + (2 * r if al % 2 == 0 else r)) % 3 == 0
def Cinf(t, r): return sum(G(t, a) * G(t, b) for a in range(6) for b in range(6) if clsN(r, a, b))
def Hm(t): u = t ** 6; return (u * Cinf(t, 2) + u ** 2 * Cinf(t, 1) + u ** 3 * Cinf(t, 0)) / (1 - u ** 3)
def Hp(t): u = t ** 6; return (u * Cinf(t, 1) + u ** 2 * Cinf(t, 2) + u ** 3 * Cinf(t, 0)) / (1 - u ** 3)
def rho(t): s = (1 - t) / (1 + t); return 3 * s + 9 * s * (Hm(t) + Hp(t))
for t, C, prevC in [(F(63, 125), 132635, 150000), (F(101, 200), 3470, 3500)]:
    r = rho(t); Cstar = 9 / (1 - r)
    print(f"theta={t}: rho = {float(r):.10f}; exact optimal C* = 9/(1-rho) = {float(Cstar):.4f}")
    print(f"   rho <= 1 - 9/{C}: {r <= 1 - F(9, C)};   1 - 9/{C-1} < rho: {1 - F(9, C - 1) < r};   old C={prevC} still valid: {r <= 1 - F(9, prevC)}; C >= 27: {C >= 27}")
# wrong variant: swap Hm/Hp coefficient pattern must change the numbers (non-vacuity of the check)
t = F(63, 125); s = (1 - t) / (1 + t); print("control (drop Hp):", float(9 / (1 - (3 * s + 9 * s * Hm(t)))))
