"""Exp 64: control for CONJ U (I22) -- true vs decoupled upper tails of Lmin for qx+1, q in {3, 5}.

Backward step for qx+1: y = (2^a x - 1)/q, valid iff 2^a x = 1 mod q, live iff q does not divide y.
TRUE: Lmin_n(r), r unit mod q^n, by exact DP: Lmin_n(r) = min_a [a + Lmin_{n-1}(child(r) mod q^{n-1})].
DECOUPLED: type tau = y mod q; valid letters a0(tau) + o*i (o = ord_q(2)); child_{a+o} = 2^o child_a + (2^o-1)/q,
so child types step by c -> 2^o c + (2^o - 1)/q (mod q) starting from a FRESH uniform c0 per node; type 0 dead.
Exact recursion q_n(tau, L) = P(Lmin_n >= L). Prints log10 tails near the true max, both sides.
Usage: python e64_u_control.py q NMAX
"""
import sys
import numpy as np

Q = int(sys.argv[1]); NMAX = int(sys.argv[2])
o = next(k for k in range(1, 50) if pow(2, k, Q) == 1)
AMAX = o * (Q + 2)
LMAX = AMAX * 2 + 8 * NMAX


def true_levels(nmax):
    prev = None
    for n in range(1, nmax + 1):
        M = Q ** n; r = np.arange(Q * M, dtype=np.int64)  # lifts mod q^(n+1)? we need r mod q^n and child mod q^(n-1)
        r = np.arange(M, dtype=np.int64)
        best = np.full(M, 10 ** 6, dtype=np.int64)
        for a in range(1, AMAX + 1):
            t = (1 << a) * r
            ok = (r % Q != 0) & (t % Q == 1)
            ch = (t - 1) // Q                               # known mod q^(n-1)
            live = ch % Q != 0
            if n == 1:
                val = np.where(ok & live, a, 10 ** 6)       # liveness of child needs ch mod q: known iff n-1 >= 1
                val = np.where(ok, a, 10 ** 6) if True else val
            else:
                Mp = Q ** (n - 1)
                val = np.where(ok & live, a + prev[ch % Mp], 10 ** 6)
            best = np.minimum(best, val)
        prev = best
        units = best[np.arange(M) % Q != 0]
        yield n, units


def brw(nmax):
    step_mul, step_add = pow(2, o), (pow(2, o) - 1) // Q
    a0 = {}
    for tau in range(1, Q):
        a0[tau] = next(a for a in range(1, o + 1) if (pow(2, a) * tau) % Q == 1)
    qn = {t: (np.arange(LMAX + 1) <= 0).astype(float) for t in range(1, Q)}
    for n in range(1, nmax + 1):
        new = {}
        for tau in range(1, Q):
            acc = np.zeros(LMAX + 1)
            for c0 in range(Q):
                prod = np.ones(LMAX + 1); c = c0
                for i in range(0, LMAX // o + 2):
                    s = a0[tau] + o * i
                    if s > LMAX: break
                    if c != 0:
                        prev = np.ones(LMAX + 1); prev[s:] = qn[c][:LMAX + 1 - s]; prod *= prev
                    c = (step_mul * c + step_add) % Q
                acc += prod / Q
            new[tau] = acc
        qn = new
        yield n, sum(qn[t] for t in range(1, Q)) / (Q - 1)


print(f"q={Q}: ord_q(2)={o}")
for (n, L), (_, tb) in zip(true_levels(NMAX), brw(NMAX)):
    if n < 3: continue
    mx = int(L.max()); cnt = np.bincount(L, minlength=LMAX + 2)[:LMAX + 1]
    tt = cnt[::-1].cumsum()[::-1] / len(L)
    cells = []
    for Lv in range(mx - 4, mx + 3):
        a = np.log10(tt[Lv]) if Lv <= LMAX and tt[Lv] > 0 else -99
        cells.append(f"L={Lv}:{a:6.2f}/{np.log10(max(tb[Lv], 1e-300)):6.2f}")
    print(f"n={n:2d} mean true {L.mean():6.2f} brw {tb[1:].sum():6.2f} max true {mx} | log10 tail true/brw  " + "  ".join(cells), flush=True)
