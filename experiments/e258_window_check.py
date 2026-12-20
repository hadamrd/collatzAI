"""Independent check of the e255 window DP (mod-18 variant), exact Fractions, by forward enumeration.

For each g mod 27 (g = 2 mod 3) and each start state s = (R mod 9, R' mod 9, A mod 18, B mod 18) with A != B (mod 18):
  W(s) = sum over letter pairs (x1,y1),(x2,y2) in [1..A]^2 of p p' [both levels pass] [D stays != 0 mod 18 after each step]
with the pass rules written out directly (no DP, no precision bookkeeping by arrays):
  level 1 (precision 2): u = R + g^-(A+x) - g^-(B+y) (mod 9) must be 0 mod 3, R1 = u/3 (mod 3);
                         u' = R' - (A+x) g^-(A+x) + (B+y) g^-(B+y) (mod 9) must be 0 mod 3, R1' = u'/3 (mod 3);
  level 2 (precision 1): the same with (R1, R1', A+x, B+y) mod 3.
Prints 9 * max_s W(s) and compares with `e255_window_bound.py 2 8 0.5 0 mod18` (expected 0.88xxx; DP prints it too).
Usage: python e258_window_check.py
"""
from fractions import Fraction as F

A = 8
p = {x: F(1, 2 ** x) for x in range(1, A + 1)}   # theta = 1/2


def gp(g, a, m):
    return pow(pow(g, -1, 27), a % 18, m)        # g^-a mod m (m | 27; order of g mod 27 divides 18)


best = F(0); arg = None
for g in [g for g in range(27) if g % 3 == 2]:
    memo = {}

    def lvl2(R1, R1p, a1, b1):
        key = (R1, R1p, a1 % 18, b1 % 18)
        if key in memo:
            return memo[key]
        s = F(0)
        for x2 in range(1, A + 1):
            for y2 in range(1, A + 1):
                a2, b2 = a1 + x2, b1 + y2
                if (a2 - b2) % 18 == 0:
                    continue
                v = (R1 + gp(g, a2, 3) - gp(g, b2, 3)) % 3
                vp = (R1p - a2 * gp(g, a2, 3) + b2 * gp(g, b2, 3)) % 3
                if v == 0 and vp == 0:
                    s += p[x2] * p[y2]
        memo[key] = s
        return s

    for R in range(9):
        for Rp in range(9):
            for a0 in range(18):
                for b0 in range(18):
                    if (a0 - b0) % 18 == 0:
                        continue
                    W = F(0)
                    for x1 in range(1, A + 1):
                        for y1 in range(1, A + 1):
                            a1, b1 = a0 + x1, b0 + y1
                            if (a1 - b1) % 18 == 0:
                                continue
                            u = (R + gp(g, a1, 9) - gp(g, b1, 9)) % 9
                            up = (Rp - a1 * gp(g, a1, 9) + b1 * gp(g, b1, 9)) % 9
                            if u % 3 or up % 3:
                                continue
                            W += p[x1] * p[y1] * lvl2((u // 3) % 3, (up // 3) % 3, a1, b1)
                    if W > best:
                        best = W; arg = (g, R, Rp, a0, b0)
print(f"exact 9*max W = {float(9 * best):.6f} ({9 * best}) at g, R, R', A, B = {arg}")
