"""E2 statement audit: independent Python Fractions for Pfold and the syr law (offset formula, not the recursion)."""
from fractions import Fraction as Fr
from itertools import product

def pfold_closed(L, a):            # exact fold sum_{j>=0} 2^{-(r + jL)}, r = a (1<=a<L) or L (a=0)
    r = L if a == 0 else a
    return Fr(1, 2 ** r) / (1 - Fr(1, 2 ** L))

def law_offsets(n, L):
    M = 3 ** n; inv2 = pow(2, -1, M); p = [Fr(0)] * M
    for w in product(range(L), repeat=n):
        wt = Fr(1); A = 0; y = 0
        for i, a in enumerate(w):
            wt *= pfold_closed(L, a); A += a
            y = (y + pow(3, i, M) * pow(inv2, A, M)) % M
        p[y] += wt
    return p

for L in [1, 2, 3, 6, 18]:
    P = [pfold_closed(L, a) for a in range(L)]
    assert sum(P) == 1 and all(x >= 0 for x in P)
    assert all(P[a] >= Fr(1, 2 ** a) for a in range(1, L))
    assert all(P[a] == (Fr(1, 2 ** L - 1) if a == 0 else Fr(2 ** (L - a), 2 ** L - 1)) for a in range(L))
print("Pfold: closed fold == Lean formula, mass 1, bound >= 2^-a  (L = 1,2,3,6,18): OK")
for n in [1, 2, 3]:
    L = 2 * 3 ** (n - 1); p = law_offsets(n, L)
    Q = 3 ** n * sum(x * x for x in p)
    print(f"n={n} L={L} law={[str(x) for x in p]}" if n < 3 else f"n={n} L={L} law[0..8]={[str(x) for x in p[:9]]}")
    print(f"   Q_{n} = {Q} = {float(Q):.6f}")
