"""e549: large-T Monte Carlo for the ring theorem (drafts_ring.md), because the exhaustive controls of e547 (T <= 13) are
pre-asymptotic (the 3^(1/4), 3^(3/4) control bands still grow there).
Sample uniform pruned pairs (equal L, total T, a_1 != b_1, a_L != b_L) by rejection from pairs of uniform compositions;
roots of P(z) = D(sqrt3 z)/z^m (coefficients rescaled by their geometric mean) with numpy; report the mean fraction of
roots with |s|/rho in (0.9, 1/0.9) for rho = 1, 3^(1/4), sqrt3, 3^(3/4). Check: winding-free sanity, the product of
|roots| equals |b0/bn| within 1e-6 relative in log. Pre-registered: the sqrt3 band -> 1 and the three control bands
decrease from T = 60 to T = 240.
Usage: python e549_ring_mc.py NPAIRS seed
"""
import sys, math, random
import numpy as np
N = int(sys.argv[1]) if len(sys.argv) > 1 else 60
rng = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
def comp(T):
    w, c = [], 1
    for _ in range(T - 1):
        if rng.random() < 0.5: w.append(c); c = 1
        else: c += 1
    w.append(c); return w
rads = {"1": 1.0, "3^1/4": 3 ** 0.25, "sqrt3": 3 ** 0.5, "3^3/4": 3 ** 0.75}
res = {}
for T in (30, 60, 120, 240):
    acc = {k: 0.0 for k in rads}; got = 0; worst = 0.0
    while got < N:
        u, v = comp(T), comp(T)
        if len(u) != len(v) or u[0] == v[0] or u[-1] == v[-1]: continue
        L = len(u); m, mp = min(u[-1], v[-1]), min(u[0], v[0]); n = T - m - mp
        lc = {}                                           # exponent -> log-free exact integer coefficients via python ints
        for w, sg in ((u, 1), (v, -1)):
            S = 0
            for k, a in enumerate(w):
                S += a; e = T - S
                lc[e] = lc.get(e, 0) + sg * 3**k
        # b_k = q_k * 3^{k/2}, k = e - m; normalise by 3^{(L-2 + n/2)/2}
        lg = (L - 2 + n / 2) / 2
        b = np.zeros(n + 1)
        for e, c in lc.items():
            if c == 0: continue
            k = e - m
            b[k] = math.copysign(math.exp(math.log(abs(c)) * 1 + (k / 2 - lg) * math.log(3)), c)
        z = np.roots(b[::-1])
        chk = abs(np.sum(np.log(np.abs(z))) - (math.log(abs(b[0])) - math.log(abs(b[-1]))))
        worst = max(worst, chk / max(1.0, n))
        s = np.abs(z) * math.sqrt(3)
        for k, r in rads.items(): acc[k] += np.mean((s / r > 0.9) & (s / r < 1 / 0.9))
        got += 1
    res[T] = {k: acc[k] / N for k in rads}
    print(f"T = {T:3d} ({N} pairs): " + "  ".join(f"{k}: {res[T][k]:.4f}" for k in rads) + f"   root-product check {worst:.1e}", flush=True)
ok = res[240]["sqrt3"] > res[60]["sqrt3"] and all(res[240][k] < res[60][k] for k in ("1", "3^1/4", "3^3/4"))
print("pre-registered test:", "PASS" if ok else "FAIL")
