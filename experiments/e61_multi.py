import sys
sys.path.insert(0, r"C:/Users/majdoub/collatzAI/experiments")
from e61_adaptive_cert import Partition, uniform
from fractions import Fraction
m = int(sys.argv[1])
U = Partition(uniform(m)); v, _, _ = U.exact()
leaves = set(U.leaves)
def rate(ls): return Partition(sorted(ls)).exact()[0]
for L in range(m, 2, -1):                       # merge leaves at depth L into their parents
    parents = sorted({(L - 1, r % 3 ** (L - 1)) for d, r in leaves if d == L})
    kept = 0
    for par in parents:
        kids = {(L, par[1] + t * 3 ** (L - 1)) for t in range(3)}
        if kids <= leaves:
            trial = (leaves - kids) | {par}
            if rate(trial) <= v:
                leaves = trial; kept += 1
    deep = sorted(w for w in leaves if w[0] >= L)
    print(f"m={m} v={v} | after merging level {L}: {len(leaves)} leaves ({kept} merges); cells still at depth >= {L}: {len(deep)}", flush=True)
hot = sorted(leaves, key=lambda w: -w[0])
print("deepest cells:", hot[:20])
# 3-adic location: small rationals p/q (3 not | q) congruent to the cell
def rats(d, r, B=60):
    M = 3 ** d; out = []
    for q in range(1, B + 1):
        if q % 3 == 0: continue
        qi = pow(q, -1, M)
        for p in range(-B, B + 1):
            if (p * qi - r) % M == 0: out.append(f"{p}/{q}" if q > 1 else str(p))
    return out[:4]
for w in hot[:20]:
    print(w, "~", rats(*w))
