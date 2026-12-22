"""e354: are the cosets that stay open (Theorem A_r closing test, e348) organized around -1 and the overlap roots?

Claim checked (INFERENCE target): at theta = 0.5002 the depth-r open cosets B = {g = g0 mod 3^(r-1)} are, apart from
the barrier tower around -1, balls around overlap roots (exact coincidences c_u(g) = c_v(g) of two short words, e291
catalogue) whose critical theta_c^(4) exceeds theta. If so, the bad set is structured (a sieve by finitely many
root balls per depth), not scattered.
For each open coset: shell s = v3(g0+1) (digits shared with -1) and the number of low base-3 digits it shares with
the nearest root of the catalogue, (a) among roots with theta_c^(4) > theta ("live"), (b) among all roots.
Control (must differ): the same statistics for uniformly random g0 = 2 mod 3 at the same depth (seeded).
Usage: python e354_open_coset_structure.py data/e348_th0.5002_r9_A40.json 0.5002 [roots file]
"""
import sys, json, random

dump = json.load(open(sys.argv[1])); th = float(sys.argv[2])
rootf = sys.argv[3] if len(sys.argv) > 3 else 'data/e291_roots.txt'
A2 = 3 * (1 - th) / (1 + th)
roots = []
for line in open(rootf):
    t = line.split(); roots.append((int(t[0]), float(t[1])))
live = [R for R, tc in roots if tc > th]
allr = [R for R, _ in roots]


def agree(g, R, n):  # number of low base-3 digits shared, capped at n
    k = 0; M = 3
    while k < n and (g - R) % M == 0: k += 1; M *= 3
    return k


def stats(gs, n):
    out = []
    for g in gs:
        s = agree(g, -1, n)
        a_live = max(agree(g, R, n) for R in live); a_all = max(agree(g, R, n) for R in allr)
        out.append((s, a_live, a_all))
    return out


def summarize(name, st, n):
    N = len(st)
    near_m1 = sum(s >= n - 2 for s, _, _ in st)
    expl = sum(s >= n - 2 or a >= n - 2 for s, a, _ in st)
    hist = {}
    for s, a, _ in st: hist[max(s, a)] = hist.get(max(s, a), 0) + 1
    print(f"  {name}: N={N}; within 2 digits of full depth: -1 tower {near_m1}, -1 or live root {expl} "
          f"({100 * expl / max(N, 1):.0f}%); histogram of max(shell, live-root agreement) {dict(sorted(hist.items()))}")


print(f"theta={th}: {len(live)} live roots (theta_c^(4) > theta) of {len(allr)}; 1-A2 = {1 - A2:.3e}")
rng = random.Random(354)
for r in range(4, 10):
    n = r - 1
    opn = [int(k.split(',')[1]) for k, v in dump.items() if int(k.split(',')[0]) == r and A2 + v[1] >= 1]
    if not opn: continue
    print(f"depth r={r} (cosets mod 3^{n}): open {len(opn)}")
    summarize("open  ", stats(opn, n), n)
    ctrl = [rng.randrange(3 ** n // 3) * 3 + 2 for _ in range(max(len(opn), 200))]
    summarize("random", stats(ctrl, n), n)

print("\nShell s = v3(g0+1) of the open cosets (random g = 2 mod 3 has P(s >= k) = 3^-(k-1)):")
for r in range(4, 10):
    n = r - 1
    opn = [int(k.split(',')[1]) for k, v in dump.items() if int(k.split(',')[0]) == r and A2 + v[1] >= 1]
    sh = {}
    for g in opn: s = agree(g, -1, n); sh[s] = sh.get(s, 0) + 1
    print(f"  r={r}: open {len(opn)}, by shell {dict(sorted(sh.items()))}, Haar share {len(opn) / 3 ** (n - 1):.5f}")
