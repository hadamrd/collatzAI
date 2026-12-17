"""Exp 7c: check the exact major-arc identity  S(q^{-1} mod D) = sum_v e(c_v/(qD)) * e(j_v/q),
j_v = -c_v * D^{-1} mod q, for q = 2^a 3^i coprime-to-D.  Also: fraction |S|/C at the top resonance vs L, and
how |S(q^-1)| depends on q relative to the typical size of n0 = c_v/D."""
import sys, math, itertools, cmath
import numpy as np
sys.stdout.reconfigure(encoding='utf-8')
LOG23 = math.log2(3)
def kmax(L):
    k = int(L / LOG23)
    while 3 ** k >= 2 ** L: k -= 1
    return k
for L in (16, 19, 22):
    k = kmax(L); D = 2 ** L - 3 ** k
    cs = [sum(3 ** (k-1-i) * 2 ** a for i, a in enumerate((0,) + r)) for r in itertools.combinations(range(1, L), k-1)]
    C = len(cs); n0 = np.array([c / D for c in cs])
    print(f"L={L} k={k} D={D} C={C}  median n0={np.median(n0):.1f}  (log2 {math.log2(np.median(n0)):.2f})")
    res = []
    for a in range(0, 8):
        for i in range(0, 6):
            q = 2 ** a * 3 ** i
            if q == 1 or math.gcd(q, D) != 1: continue
            t = pow(q, -1, D)
            direct = sum(cmath.exp(2j * math.pi * (t * c % D) / D) for c in cs)
            Dinv = pow(D, -1, q)
            ident = sum(cmath.exp(2j * math.pi * (c / (q * D) + ((-c * Dinv) % q) / q)) for c in cs)
            res.append((abs(direct) / C, q, abs(direct - ident)))
    res.sort(reverse=True)
    print("   max |direct-identity| over all q:", f"{max(r[2] for r in res):.2e}")
    print("   top |S(1/q)|/C:", [(q, round(s, 3)) for s, q, _ in res[:8]])
