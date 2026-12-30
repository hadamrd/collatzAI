"""e449c: which small Syracuse residues m_v occur on near-critical shapes, L=22..24 (duality.md section 1, B3: on 3n-1 shapes they are the 3n-1 cycle elements)."""
import math, itertools
from collections import Counter
for L, k in [(22, 14), (23, 15), (24, 16), (23, 14), (24, 15)]:
    D = 2 ** L - 3 ** k; Dm = abs(D); M = 3 ** k; inv = pow(Dm % M, -1, M); W = math.comb(L - 1, k - 1)
    X = M / W; ms = Counter(); exact = 0
    for rest in itertools.combinations(range(1, L), k - 1):
        c = 0
        for j in (0,) + rest: c = 3 * c + 2 ** j
        m = c * inv % M
        if m < 20 * X:
            ms[m] += 1; exact += (m * Dm == c)
    print(f"L={L} k={k} {'+1' if D > 0 else '-1'}: window m < 20*3^k/W = {20 * X:.0f}; words {sum(ms.values())} (expected ~20); exact cycles among them {exact}; m values: {sorted(ms.items())[:14]}")
