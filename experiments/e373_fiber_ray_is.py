"""e373: nearby fiber R_j(u) at -1 for rational directions u = p/q, to depth j ~ 40, by exact-weight sequential
importance sampling of the integer recursion (follow-up of e371/e372; topos_view.md 6.3).

R_j(u) = 3^j P[q(A1 - A2) = p Z mod 3^j] (q a unit mod 3; u = p/q), A1, A2 independent copies of A = Y_{-1},
(A_m, Z) the matched-pair law (A, Z) -> eps(1 + 3A, d(1 + 3A) + 3Z).  Writing F = a1 A1 + a2 A2 + b A_m + c Z + k
(a1 = q, a2 = -q, b = 0, c = -p, k = 0), one step of all three self-affine laws gives (PROVED, unrolling):
   F = 0 mod 3^j  <=>  B := a1' + a2' + b' + k = 0 mod 3  and  F' = 0 mod 3^(j-1),
   a1' = a1 e1, a2' = a2 e2, b' = e (b + c d), c' = e c, k' = B / 3,
with e1, e2 the first-letter signs of A1, A2, (e, d) the matched pair's sign and letter difference.  All integers, so
the state (a1', a2', c' signs; b, k integers) is exact and unbounded (no modulus).  Estimator: at each step sample the
step conditioned on B = 0 mod 3 and multiply the weight by 3 P(B = 0 mod 3 | state); E[weight after j steps] = R_j(u).
Check: against exact R_j (e372, j <= 8; e.g. theta = 0.6, u = 4: 1.659448, 1.772210, 1.885477, 2.000457 at j = 5..8).
Usage: python e373_fiber_ray_is.py THETA JMAX P/Q [P/Q ...] [--paths 200000] [--L 30] [--seed 373]
"""
import sys
from fractions import Fraction
import numpy as np

fl = sys.argv[1:]
def opt(name, dflt):
    if name in fl:
        i = fl.index(name); v = fl[i + 1]; del fl[i:i + 2]; return type(dflt)(v)
    return dflt
NP = opt('--paths', 200000); L = opt('--L', 30); SEED = opt('--seed', 373)
th, JMAX = float(fl[0]), int(fl[1]); dirs = [Fraction(x) for x in fl[2:]]
pw = np.array([(1 - th) * th ** (a - 1) for a in range(1, L + 1)]); pw /= pw.sum()
a_vals = np.arange(1, L + 1); odd = a_vals % 2 == 1
p_odd = pw[odd].sum()                      # P(e = -1) for a free letter
# matched pairs, grouped by sign e and d mod 3: categorical over d
groups = {}
for x in range(L):
    for y in range(L):
        if (x - y) % 2: continue
        e = -1 if (x + 1) % 2 else 1; d = x - y
        groups.setdefault((e, d % 3), {}); groups[(e, d % 3)][d] = groups[(e, d % 3)].get(d, 0.0) + pw[x] * pw[y]
tot = sum(sum(v.values()) for v in groups.values())
G = []                                      # (e, r, prob, dvals, dprobs)
for (e, r), dd in groups.items():
    ds = np.array(sorted(dd)); ps = np.array([dd[t] for t in ds]); G.append((e, r, ps.sum() / tot, ds, ps / ps.sum()))


def run(u, rng):
    q, p = u.denominator, u.numerator
    assert q % 3, "q must be a unit mod 3"
    a1 = np.full(NP, q, np.int64); a2 = np.full(NP, -q, np.int64); c = np.full(NP, -p, np.int64)
    b = np.zeros(NP, np.int64); k = np.zeros(NP, np.int64); w = np.ones(NP)
    out = []
    for j in range(1, JMAX + 1):
        # enumerate the 2 x 2 x |G| step classes, probability of each and whether it passes (B = 0 mod 3)
        probs = []; cls = []
        for e1, pe1 in ((-1, p_odd), (1, 1 - p_odd)):
            for e2, pe2 in ((-1, p_odd), (1, 1 - p_odd)):
                for gi, (e, r, pg, ds, dp) in enumerate(G):
                    Bmod = (a1 * e1 + a2 * e2 + e * (b + c * r) + k) % 3      # b' = e(b + c d), d = r mod 3
                    probs.append(pe1 * pe2 * pg * (Bmod == 0)); cls.append((e1, e2, gi))
        P = np.stack(probs, 1); S = P.sum(1)
        w = w * 3 * S
        alive = S > 0
        cum = np.cumsum(P / np.where(alive, S, 1)[:, None], 1); r01 = rng.random(NP)[:, None]
        pick = np.minimum((r01 > cum).sum(1), len(cls) - 1)
        e1v = np.array([cls[i][0] for i in range(len(cls))])[pick]; e2v = np.array([cls[i][1] for i in range(len(cls))])[pick]
        gv = np.array([cls[i][2] for i in range(len(cls))])[pick]
        d = np.zeros(NP, np.int64); ev = np.zeros(NP, np.int64)
        for gi, (e, r, pg, ds, dp) in enumerate(G):
            m = gv == gi
            if m.any(): d[m] = rng.choice(ds, m.sum(), p=dp); ev[m] = e
        a1 = a1 * e1v; a2 = a2 * e2v; b = ev * (b + c * d); c = ev * c
        Bv = a1 + a2 + b + k
        assert np.all((Bv[alive] % 3) == 0)
        k = Bv // 3
        w[~alive] = 0.0
        out.append((w.mean(), w.std() / np.sqrt(NP)))
    return out


print(f"theta={th} L={L} paths={NP}", flush=True)
for u in dirs:
    res = run(u, np.random.default_rng(SEED))
    line = []
    for j, (m, se) in enumerate(res, 1):
        if j <= 8 or j % 4 == 0:
            line.append(f"j={j}: {m:.5f}±{se:.5f}")
    print(f"  u={u}: " + "  ".join(line), flush=True)
