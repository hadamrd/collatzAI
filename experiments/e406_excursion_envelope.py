"""e406: envelope of the tied-excursion charge per shell (Lemma T, outline 5d; I49 item 2-3).
A closed tied excursion (w, w') (equal length tau, equal partial-sum parities, equal totals, distinct first letters)
followed by an identical tail has collision function D = sum_{i<tau} 3^i (g^-S_i - g^-S'_i) exactly.
Charged at depth r on the coset g0 mod 3^(r-1) (e224 signature): D(g0) = 0 mod 3^r and D(g1) - D(g0) = 0 mod 3^(2r-1),
g1 = g0 (1 + 3^(r-1)).  X_r = 3^r * count_r / #cosets of shell s.  Tied contribution to E_shell f_r:
  sum_exc w(exc) (A2/3)^(r-tau) X_r(exc),  w(exc) = prod p(a_i) p(a'_i).
Envelope G(exc) = sup_{r>=tau} (A2/3)^(r-tau) X_r(exc): Lemma T's tied part follows by dominated convergence if
sum_exc w G < infinity and each X_r(exc) -> 0.  Reports the profiles, Newton data phi(s) = min_k v3 T_k + k s, and the
weighted sums by excursion length.  Pruned search (candidates lift from D = 0 mod 3^(r-1)) is checked against full
enumeration for r <= 7 (prints mismatches; must be 0).
Usage: python e406_excursion_envelope.py THETA S RMAX LET2 LET3 [LET4]
"""
import sys, itertools
sys.path.insert(0, __import__('os').path.dirname(__file__))
from e402_frobenius_cluster import v3, taylor
th = float(sys.argv[1]); s = int(sys.argv[2]); R = int(sys.argv[3]); LET = {2: int(sys.argv[4]), 3: int(sys.argv[5])}
if len(sys.argv) > 6: LET[4] = int(sys.argv[6])
A2 = 3 * (1 - th) / (1 + th); p = lambda a: (1 - th) * th ** (a - 1)
def vl(x, cap):
    k = 0
    while k < cap and x % 3 == 0: x //= 3; k += 1
    return k
def D(S, Sp, g, M):
    gi = pow(g, -1, M); return sum(3 ** i * (pow(gi, a, M) - pow(gi, b, M)) for i, (a, b) in enumerate(zip(S, Sp))) % M
def charged(S, Sp, g0, r):
    M = 3 ** (2 * r)
    if D(S, Sp, g0, 3 ** r) != 0: return False
    g1 = g0 * (1 + 3 ** (r - 1)); return (D(S, Sp, g1, M) - D(S, Sp, g0, M)) % (3 ** (2 * r - 1)) == 0
def profile(S, Sp, full=False):
    prof = {}; cand = [g for g in range(3 ** (s + 1)) if g % 3 == 2 and vl(g + 1, s + 1) == s]   # reps mod 3^(s+1)
    for r in range(s + 2, R + 1):
        reps = [c + 3 ** (r - 2) * t for c in cand for t in range(3)] if r > s + 2 else cand
        reps = [g % 3 ** (r - 1) for g in reps]
        if full: reps = [g for g in range(3 ** (r - 1)) if g % 3 == 2 and vl(g + 1, r - 1) == s]
        nc = 2 * 3 ** (r - 2 - s)
        prof[r] = 3 ** r * sum(charged(S, Sp, g, r) for g in reps) / nc
        cand = [g for g in reps if D(S, Sp, g, 3 ** (r - 1)) == 0]
    return prof
excs = []
for tau, L in LET.items():
    pool = {}
    for w in itertools.product(range(1, L + 1), repeat=tau):
        pool.setdefault((tuple(x % 2 for x in itertools.accumulate(w)), sum(w)), []).append(w)
    excs += [(a, b) for G in pool.values() for a in G for b in G if a[0] != b[0]]
mism = 0
for w, wp in excs[:: max(1, len(excs) // 25)]:
    S, Sp = list(itertools.accumulate(w)), list(itertools.accumulate(wp))
    a = profile(S, Sp); 
    Rs = R; R = min(R, 7); b = profile(S, Sp, full=True); R = Rs
    mism += any(abs(a[r] - b[r]) > 1e-9 for r in b)
print(f"theta={th} shell={s} RMAX={R} excursions={len(excs)}  pruned-vs-full mismatches (r<=7): {mism}")
tot = {}; top = []
for w, wp in excs:
    S, Sp = list(itertools.accumulate(w)), list(itertools.accumulate(wp)); tau = len(w)
    prof = profile(S, Sp); ww = 1.0
    for a, b in zip(w, wp): ww *= p(a) * p(b)
    G = max([(A2 / 3) ** max(r - tau, 0) * X for r, X in prof.items()] + [0])
    rmax = max([r for r, X in prof.items() if X > 0] or [0])
    tot.setdefault(tau, [0, 0, 0]); tot[tau][0] += ww * G; tot[tau][1] += 1; tot[tau][2] += rmax == R
    if G > 0:
        T = taylor(S, Sp, 12); vals = [v3(T[k]) + k * s if T[k] else 10**9 for k in range(13)]; phi = min(vals)
        am = [k for k in range(13) if vals[k] == phi]; ns = am[-1] - am[0]
        top.append((ww * G, w, wp, rmax, phi, {r: round(X, 2) for r, X in prof.items() if X}, ns))
for tau, (sg, n, cap) in sorted(tot.items()): print(f" tau={tau}: sum w*G = {sg:.3e}  over {n} excursions; charged at RMAX (envelope truncated): {cap}")
top.sort(reverse=True)
print(" heaviest contributions (w*G, w, w', last charged depth, phi(s), profile X_r):")
for t in top[:12]: print("  ", f"{t[0]:.2e}", *t[1:])
import collections
print(" (offset, roots in shell) counts:", dict(sorted(collections.Counter((t[3] - t[4], t[6]) for t in top).items())))
for t in top:
    if t[3] - t[4] >= 2: print("   offset", t[3] - t[4], "roots", t[6], t[1], t[2], "phi", t[4], "profile", t[5])
print(" (last charged depth - phi(s)) histogram:", dict(sorted(__import__('collections').Counter(t[3] - t[4] for t in top).items())))
