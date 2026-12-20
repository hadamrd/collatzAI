"""e238: closed form of the length-3 return weight g_3 at g = -1 (outline section 5b) and the exact barrier theta_3.
g_3 = 54 (1-t)^4 / ((1+t)^2 (1-t^4)) * [t^18/(1-t^16) + t^12/(1-t^12)].
Check against the chain value from e237 (third renewal coefficient). Barrier: A2 + g_3 > 1  =>  phi_r -> infinity.
Exact (Fraction) evaluation at rational theta; bisection for theta_3 with exact sign tests."""
from fractions import Fraction as F

def g3(t):
    return 54 * (1 - t) ** 4 / ((1 + t) ** 2 * (1 - t ** 4)) * (t ** 18 / (1 - t ** 16) + t ** 12 / (1 - t ** 12))

A2 = lambda t: 3 * (1 - t) / (1 + t)
for t, chain in ((0.5, 0.000397), (0.6, 0.001416), (0.8, 0.00417)):
    print(f"theta={t}: closed g3={g3(t):.6g}  chain(e237)={chain}")
# exact sign of A2 + g3 - 1 at rationals
lo, hi = F(1, 2), F(5003, 10000)
for q in (F(1, 2) + F(1, 10**6), F(5001, 10000), F(50014, 100000), F(50016, 100000)):
    v = A2(q) + g3(q) - 1
    print(f"theta={float(q):.6f}: A2+g3-1 = {float(v):+.3e}  ({'BARRIER: phi_r -> inf' if v > 0 else 'no'})")
for _ in range(40):
    mid = (lo + hi) / 2
    if A2(mid) + g3(mid) > 1: lo = mid
    else: hi = mid
print(f"theta_3 in [{float(lo):.8f}, {float(hi):.8f}]")
# wrong variant (must fail): dropping the x2-odd branch (only t^18 term) should give a much smaller barrier
g3w = lambda t: 54 * (1 - t) ** 4 / ((1 + t) ** 2 * (1 - t ** 4)) * (t ** 18 / (1 - t ** 16))
print(f"wrong variant (x2 even only) at 1/2: {g3w(0.5):.3g} vs chain 0.000397 -> mismatch")
