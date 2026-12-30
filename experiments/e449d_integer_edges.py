"""e449d: c_v just above / below multiples of 3^k on near-critical shapes (duality.md section 1, B3 diagnostics)."""
import math, itertools
from collections import Counter
from fractions import Fraction as F
for L, k in [(22, 13), (22, 14), (23, 14), (23, 15), (24, 15), (24, 16)]:
    D = 2 ** L - 3 ** k; M = 3 ** k; W = math.comb(L - 1, k - 1)
    Y = M * W ** (-0.8)
    above, below = Counter(), Counter()
    for rest in itertools.combinations(range(1, L), k - 1):
        c = 0
        for j in (0,) + rest: c = 3 * c + 2 ** j
        q, r = divmod(c, M)
        if r < Y: above[q] += 1          # c just above the integer q*3^k
        if M - r < Y: below[q + 1] += 1  # c just below (q+1)*3^k
    exp = W * Y / M / (2 ** (L - k) - 1)   # rough per-integer expectation if c/3^k were spread evenly over [1, 2^(L-k)]
    print(f"L={L} k={k} side {'+1' if D > 0 else '-1'}: expected per integer ~{exp:.2f};  just ABOVE j: {dict(sorted(above.items())[:6])}   just BELOW j: {dict(sorted(below.items())[:6])}  (min c/3^k = 1-(2/3)^k)")
