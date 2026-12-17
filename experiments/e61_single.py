import sys
sys.path.insert(0, r"C:/Users/majdoub/collatzAI/experiments")
from e61_adaptive_cert import Partition, uniform
from fractions import Fraction
m = int(sys.argv[1])
U = Partition(uniform(m)); v, _, _ = U.exact()
parents = sorted({(m - 1, r % 3 ** (m - 1)) for _, r in U.leaves})
ok = []; worse = {}
for par in parents:
    trial = [w for w in U.leaves if (m - 1, w[1] % 3 ** (m - 1)) != par] + [par]
    val, _, _ = Partition(trial).exact()
    if val <= v: ok.append(par)
    else: worse[par] = val
print(f"m={m} v={v}: {len(parents)} sibling triples; mergeable alone (same rate): {len(ok)}")
from collections import Counter
print("rates after a single forbidden merge:", Counter(map(str, worse.values())).most_common(6))
print("mergeable parents (depth, r):", ok[:30])
# greedy accumulate
acc = []
for par in ok:
    trial = [w for w in U.leaves if (m - 1, w[1] % 3 ** (m - 1)) not in set(acc + [par])] + acc + [par]
    if Partition(trial).exact()[0] <= v: acc.append(par)
print(f"greedy joint merges kept: {len(acc)} -> leaves {U.L - 2 * len(acc)} of {U.L}")
