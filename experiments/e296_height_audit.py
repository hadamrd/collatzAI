"""e296: statement audit of LEAN BetHeight.root_sep_eq (orders 19, item H).

Claim: for distinct words u, v of equal length L and total A, and any z in Z_3 with Gz(z, rev u) = Gz(z, rev v)
(an overlap root), v3(z - 2) < L + A log_3 2;  the proof gives the sharper v3(z - 2) <= v3(D) with D = G(rev u) - G(rev v)
the nonzero integer at g = 2.
Checks (exact integers / Fractions):
 (1) definitions: G(rev w) = 2^A c_w(2) with c_w = sum_j 3^{j-1} 2^{-(a_1+..+a_j)} (Fraction), all words L <= 4;
 (2) for every primitive pair with L <= 5, letters <= 6, root rho in 2+3Z_3 (lifted mod 3^60):
     Gz(rho, rev u) = Gz(rho, rev v) mod 3^60, v3(rho - 2) <= v3(D), and 3^{v3(rho-2)} < 3^L 2^A;
     tightness: how often v3(rho - 2) = v3(D) and max of v3(rho-2) / (L + A log_3 2);
 (3) wrong variants that must fail somewhere: (W1) 3^e < 3^L (drop 2^A); (W2) v3(rho - 2) <= v3(D) - 1.
Usage: python e296_height_audit.py
"""
import itertools, math
from fractions import Fraction as F
P = 60; M = 3**P
def v3(x, cap=P):
    x = int(x)
    if x % 3**cap == 0: return cap
    k = 0
    while x % 3 == 0: x //= 3; k += 1
    return k
def G(r):                      # reversed word, as Separation.lean
    if not r: return 0
    return 2**r[0]*G(r[1:]) + 3**(len(r)-1)
def Gz(z, r, m=M):
    if not r: return 0
    return (pow(z, r[0], m)*Gz(z, r[1:], m) + 3**(len(r)-1)) % m
bad = 0
for L in range(1, 5):
    for w in itertools.product(range(1, 6), repeat=L):
        A = sum(w); c = sum(F(3**j, 2**sum(w[:j+1])) for j in range(L))
        bad += (G(w[::-1]) != 2**A*c)
print(f"(1) G(rev w) = 2^A c_w(2): {bad} failures")
def lift(u, v):
    """root of Gz(x,rev u) - Gz(x,rev v) in 2+3Z_3 by digit-by-digit lifting (unique if it exists, e294 theorem)"""
    ru, rv = u[::-1], v[::-1]
    cands = [x for x in (2,) if (Gz(x, ru, 3) - Gz(x, rv, 3)) % 3 == 0]
    for k in range(1, P):
        new = []
        for x in cands:
            for d in range(3):
                y = x + d*3**k
                if (Gz(y, ru, 3**(k+1)) - Gz(y, rv, 3**(k+1))) % 3**(k+1) == 0: new.append(y)
        cands = new
        if len(cands) != 1: return cands[0] if len(cands) == 1 else (None if not cands else 'multi')
    return cands[0]
n = tight = fails = w1 = w2 = 0; worst = 0; multi = 0
for L in range(2, 6):
    words = {}
    for w in itertools.product(range(1, 7), repeat=L): words.setdefault(sum(w), []).append(w)
    for A, ws in words.items():
        for u, v in itertools.combinations(ws, 2):
            if u[0] == v[0] or u[-1] == v[-1]: continue
            if (u[0] - v[0]) % 2: continue          # odd |u1 - v1|: no root in the class (e294 theorem)
            rho = lift(u, v)
            if rho is None: continue
            if rho == 'multi': multi += 1; continue
            n += 1
            D = G(u[::-1]) - G(v[::-1]); e = v3(rho - 2); dD = v3(D)
            ok = (Gz(rho, u[::-1]) - Gz(rho, v[::-1])) % M == 0 and e <= dD and 3**e < 3**L * 2**A
            fails += not ok; tight += (e == dD)
            worst = max(worst, e/(L + A*math.log(2, 3)))
            w1 += not (3**e < 3**L); w2 += not (e <= dD - 1)
    print(f"L={L}: cumulative pairs with a root {n}, failures {fails}, v3(rho-2)=v3(D) in {tight}, "
          f"max v3/(L+A log3 2) = {worst:.3f}, W1 fails {w1}, W2 fails {w2}, multi {multi}", flush=True)
