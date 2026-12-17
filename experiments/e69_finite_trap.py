"""Exp 69: finite archimedean traps.  For child = (m^a x - b_a)/3 (weights 2^-a, a <= AMAX) and a rational x = p/q
(3 does not divide q), the children are again rationals with denominator q.  If |m| < 3 (contracting branches) the
backward closure of x is FINITE, so the density at x evolves by a finite nonnegative matrix and
    D_n(x) ~ rate^n,   rate = growth of ((3/sum w) M)^n 1 at x.
If some branch expands (|m^a| > 3, e.g. Collatz m=2, a>=2), the closure is infinite (reported as > CAP).
Prediction: rate < 1 at some rational => exponentially thin (the exact Exp 68 ratios for the toys), and the argmin
of the finite-n density sits on that rational.
Usage: python e69_finite_trap.py   (variants as in e68 plus small-offset ones)."""
import sys
import numpy as np

AMAX = 48
CAP = 20_000
w = [2.0 ** -a for a in range(1, AMAX + 1)]
SW = sum(w)


def small_units(seed, lim, cls=None):
    r = np.random.default_rng(seed); out = []
    while len(out) < AMAX:
        b = int(r.integers(1, lim + 1))
        if b % 3 and (cls is None or b % 3 == cls):
            out.append(b)
    return out


VARIANTS = {
    "lin toy": (1, list(range(1, AMAX + 1))),
    "sign toy": (-1, list(range(1, AMAX + 1))),
    "trans+small": (1, small_units(5, 30)),
    "sign+small": (-1, small_units(6, 30)),
    "mult+small": (2, small_units(7, 30, cls=1)),
    "collatz": (2, [1] * AMAX),
}


def closure(m, b, p0, q):
    idx = {p0: 0}; order = [p0]; edges = []
    k = 0
    while k < len(order):
        p = order[k]; k += 1
        for i in range(AMAX):
            num = m ** (i + 1) * p - b[i] * q
            if num % 3 == 0:
                c = num // 3
                if c not in idx:
                    if len(order) >= CAP:
                        return None
                    idx[c] = len(order); order.append(c)
                edges.append((idx[p], idx[c], w[i]))
    return order, edges


def rate(order, edges, iters=400):
    """growth rate of v_{k} = (3/SW) M v_{k-1}, v_0 = 1, read at node 0 (geometric mean over the last 40 steps)."""
    if not edges:
        return 0.0                   # dead point: density 0
    n = len(order); src = np.array([e[0] for e in edges]); dst = np.array([e[1] for e in edges])
    wt = np.array([e[2] for e in edges]) * 3 / SW
    v = np.ones(n); logs = []
    for _ in range(iters):
        nv = np.zeros(n); np.add.at(nv, src, wt * v[dst])
        s = nv.max()
        if s == 0:
            return 0.0
        logs.append(np.log(nv[0] / v[0]) if v[0] > 0 and nv[0] > 0 else -np.inf)
        v = nv / s
    return float(np.exp(np.mean(logs[-40:])))


def ratrec(am, N):
    """smallest-height p/q = am (mod N), |p|, q <= sqrt(N/2) (extended Euclid), or None."""
    bound = int((N // 2) ** 0.5)
    r0, r1, s0, s1 = N, am % N, 0, 1
    while r1 > bound:
        k = r0 // r1
        r0, r1, s0, s1 = r1, r0 - k * r1, s1, s0 - k * s1
    if s1 == 0 or abs(s1) > bound:
        return None
    p, q = (r1, s1) if s1 > 0 else (-r1, -s1)
    return (p, q) if np.gcd(p, q) == 1 and q % 3 else None


def check_argmins(spec):
    """spec: list of (variant, argmin digit string low-first).  Reconstruct the argmin as a rational, report its
    closure (finite or not) and the finite-trap rate there."""
    for name, digs in spec:
        m, b = VARIANTS[name]; n = len(digs); N = 3 ** n
        am = sum(int(c) * 3 ** j for j, c in enumerate(digs))
        rr = ratrec(am, N)
        if rr is None:
            print(f"{name:12s} argmin mod 3^{n}: no small rational (generic point)", flush=True); continue
        p, q = rr; cl = closure(m, b, p, q)
        print(f"{name:12s} argmin mod 3^{n} = {p}/{q}; closure " +
              ("infinite" if cl is None else f"size {len(cl[0])}, rate {rate(*cl):.4f}"), flush=True)


if len(sys.argv) > 1 and sys.argv[1] == "--argmin":     # pairs: NAME DIGITS NAME DIGITS ...
    a = sys.argv[2:]
    check_argmins(list(zip(a[0::2], a[1::2])))
    sys.exit(0)

for name, (m, b) in VARIANTS.items():
    if len(sys.argv) > 1 and name not in sys.argv[1:]:
        continue
    B = max(b); best = None; blew = 0; tried = 0
    expanding = abs(m) >= 2          # some branch has |m^a/3| > 1: closures expected infinite; sample a few points only
    for q in ((1, 2) if expanding else (1, 2, 4, 5, 7, 8)):
        for p in (range(-6, 7) if expanding else range(-2 * B * q, 2 * B * q + 1)):
            if np.gcd(p, q) != 1 and q > 1:
                continue
            tried += 1
            cl = closure(m, b, p, q)
            if cl is None:
                blew += 1
                continue
            r = rate(*cl)
            if r == 0.0:
                continue                 # residue outside the support (no valid branch), not a thin point
            if best is None or r < best[0]:
                best = (r, p, q, len(cl[0]))
    msg = f"{name:12s} m={m:2d} B={B:3d}: tried {tried} rationals, {blew} with infinite closure (> {CAP})"
    if best:
        r, p, q, sz = best
        msg += f"; thinnest finite trap x={p}/{q} closure size {sz}, predicted rate {r:.4f}"
    print(msg, flush=True)

