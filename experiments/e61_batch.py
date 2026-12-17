"""Exp 61b: top-down compression of the exact uniform-m covering certificate, batched with bisection.
Every accepted partition is re-solved exactly (Partition.exact), so its rate is an exact value <= v_m.
Usage: python e61_batch.py m LOGFILE"""
import sys, time
from e61_adaptive_cert import Partition, uniform

m = int(sys.argv[1]); log = open(sys.argv[2], "w", buffering=1)
t0 = time.time(); solves = 0
U = Partition(uniform(m)); v, _, _ = U.exact()
log.write(f"m={m} v={v} uniform leaves {U.L} ({time.time()-t0:.1f}s)\n")
leaves = set(U.leaves)


def rate(ls):
    global solves
    solves += 1
    return Partition(sorted(ls)).exact()[0]


def merged(ls, parents):
    out = set(ls)
    for d, r in parents:
        out -= {(d + 1, r + t * 3 ** d) for t in range(3)}
        out.add((d, r))
    return out


def try_set(ls, S):
    """Accept a maximal-by-bisection subset of merges S; returns new leaf set."""
    if not S:
        return ls
    trial = merged(ls, S)
    if rate(trial) <= v:
        return trial
    if len(S) == 1:
        return ls
    h = len(S) // 2
    ls = try_set(ls, S[:h])
    return try_set(ls, S[h:])


for L in range(m, 2, -1):
    parents = sorted({(L - 1, r % 3 ** (L - 1)) for d, r in leaves if d == L})
    parents = [p for p in parents if {(L, p[1] + t * 3 ** (L - 1)) for t in range(3)} <= leaves]
    before = len(leaves)
    for i in range(0, len(parents), 64):
        leaves = try_set(leaves, parents[i:i + 64])
    log.write(f"level {L}: {len(leaves)} leaves ({(before-len(leaves))//2} merges of {len(parents)}), "
              f"solves {solves}, {time.time()-t0:.0f}s\n")
deep = {}
for d, _ in leaves:
    deep[d] = deep.get(d, 0) + 1
log.write(f"FINAL m={m} rate<={v}: {len(leaves)} leaves (uniform {U.L}); depth histogram {sorted(deep.items())}\n")
assert rate(leaves) <= v
log.write("final re-check OK\n")
