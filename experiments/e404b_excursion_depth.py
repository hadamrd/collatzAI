"""e404b: for a closed tied excursion (w, w') followed by an identical tail, the set of depths r at which the pair is
charged on shell s, against the Newton prediction  r_max(s) ~ psi(s) := min_{k>=1} (v3 T_k + (k-1) s)
(T_k = Taylor coefficients of D at h = -1; phi(s) = min_k v3 T_k + k s is the Newton polygon on shell s; INFERENCE in I49).
Usage: python e404b_excursion_depth.py S RMAX NEXC [seed]
"""
import sys, itertools, random
sys.path.insert(0, __import__('os').path.dirname(__file__))
from e402_frobenius_cluster import v3, taylor
s = int(sys.argv[1]); RM = int(sys.argv[2]); NE = int(sys.argv[3]); random.seed(int(sys.argv[4]) if len(sys.argv) > 4 else 7)
def cos(r): return [g for g in range(3 ** (r - 1)) if g % 3 == 2 and v3l(g + 1, r - 1) == s]
def v3l(x, cap):
    k = 0; x %= 3 ** cap
    if x == 0: return cap
    while x % 3 == 0: x //= 3; k += 1
    return k
def charged_count(S, Sp, r):
    P = 3 ** r; MB = 3 ** (2 * r); n = 0; cs = cos(r)
    for g0 in cs:
        g1 = g0 * (1 + 3 ** (r - 1)); i0 = pow(g0, -1, MB); i1 = pow(g1, -1, MB)
        def YC(Sv):
            y = c = 0
            for i in range(r):
                a0 = pow(i0, Sv[i], MB); a1 = pow(i1, Sv[i], MB)
                y += 3 ** i * a0; c += 3 ** i * ((a1 - a0) % MB // 3 ** (r - 1))
            return y % P, c % P
        n += YC(S) == YC(Sp)
    return n, len(cs)
# closed tied excursions: equal length, equal parity of every partial sum, equal total, distinct first letters
pool = {}
for w in itertools.product(range(1, 16), repeat=3): pool.setdefault((tuple(x % 2 for x in itertools.accumulate(w)), sum(w)), []).append(w)
exc = [(a, b) for G in pool.values() for a in G for b in G if a[0] < b[0]]
random.shuffle(exc); good = bad = 0
def psi_of(w, wp):
    S = list(itertools.accumulate(w)); Sp = list(itertools.accumulate(wp)); T = taylor(S, Sp, 8)
    return min(v3(T[k]) + (k - 1) * s for k in range(1, 8) if T[k] != 0)
byp = {}
for e in exc: byp.setdefault(min(psi_of(*e), 9), []).append(e)
print("excursions by psi:", {k: len(v) for k, v in sorted(byp.items())})
sel = [e for k in sorted(byp) for e in byp[k][:NE]]
from collections import Counter; offs = Counter()
for w, wp in sel:
    tail = [random.randint(1, 3) for _ in range(RM)]
    S = list(itertools.accumulate(list(w) + tail)); Sp = list(itertools.accumulate(list(wp) + tail))
    T = taylor(S[:3], Sp[:3], 8) if True else None
    psi = min(v3(T[k]) + (k - 1) * s for k in range(1, 8) if T[k] != 0)
    prof = []
    for r in range(s + 2, RM + 1):
        n, nc = charged_count(S, Sp, r); prof.append(n)
    rmax = max([r for r, n in zip(range(s + 2, RM + 1), prof) if n] or [0])
    ok = abs(rmax - psi) <= 1 or (rmax == RM and psi >= RM) or (rmax == 0 and psi <= s + 2)
    good += ok; bad += not ok; offs[(psi, rmax)] += 1
    if False: print(w, wp, "psi", psi, "charged counts r=%d.." % (s + 2), prof, "rmax", rmax, "OK" if ok else "MISMATCH")
print("agree", good, "mismatch", bad); print("(psi, rmax) counts:", dict(sorted(offs.items())))
