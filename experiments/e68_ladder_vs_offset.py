"""Exp 68: is a MULTIPLICATIVE ladder enough for thickness, independent of Collatz's constant offset?
Family child = (m^a y - b_a)/3, valid iff m^a y = b_a (mod 3), weights 2^-a.  Exact density on Z/3^n
(Tao-type law), normalized to mean 1 over the support residues mod 3.  Variants (label: m, offsets):
  collatz   : m=2,  b_a = 1            (Exp 41 / 67 reference)
  mult+lin  : m=2,  b_a = a, a!=0 mod3 (multiplicative ladder + translation by a)
  mult+rnd  : m=2,  b_a random unit mod 3^NMAX, fixed seed (multiplicative ladder, arbitrary offsets)
  mult+rnd2 : same, second seed
  trans+rnd : m=1,  b_a random unit (translation ladder with arbitrary offsets)
  lin toy   : m=1,  b_a = a          (Exp 31 unsigned toy)
  sign toy  : m=-1, b_a = a          (Exp 66 signed toy)
Output per n: min/mean over support and step ratio.  Usage: python e68_ladder_vs_offset.py NMAX [variant ...]"""
import sys
import numpy as np

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 11
ONLY = sys.argv[2:]
AMAX = 48
MOD = 3 ** NMAX
rng1 = np.random.default_rng(1); rng2 = np.random.default_rng(2)


def rand_units(rng):
    out = []
    while len(out) < AMAX:
        b = int(rng.integers(0, MOD))
        if b % 3:
            out.append(b)
    return out


def small_units(seed, lim, cls=None):          # identical to e69 (same seeds => same offsets)
    r = np.random.default_rng(seed); out = []
    while len(out) < AMAX:
        b = int(r.integers(1, lim + 1))
        if b % 3 and (cls is None or b % 3 == cls):
            out.append(b)
    return out


TRAPS = {"lin toy": (-67, 2), "sign toy": (-181, 2), "trans+small": (-58, 1), "sign+small": (-373, 8)}  # from e69

VARIANTS = [
    ("collatz", 2, [1] * AMAX),
    ("mult+lin", 2, [a for a in range(1, 3 * AMAX) if a % 3][:AMAX]),
    ("mult+rnd", 2, rand_units(rng1)),
    ("mult+rnd2", 2, rand_units(rng2)),
    ("trans+rnd", 1, rand_units(rng1)),
    ("lin toy", 1, list(range(1, AMAX + 1))),
    ("sign toy", -1, list(range(1, AMAX + 1))),
    ("trans+small", 1, small_units(5, 30)),
    ("sign+small", -1, small_units(6, 30)),
    ("mult+small", 2, small_units(7, 30, cls=1)),
]
w = [2.0 ** -a for a in range(1, AMAX + 1)]

def v3d(z, n):
    k = 0
    while k < n and z % 3 == 0:
        z //= 3; k += 1
    return k


MINS = {}
for name, m, b in VARIANTS:
    if ONLY and name not in ONLY:
        continue
    mins = []
    d = None; prev = None; row = []; supp = None
    for n in range(1, NMAX + 1):
        N = 3 ** n; y = np.arange(N, dtype=np.int64); new = np.zeros(N)
        for i in range(AMAX):
            a = i + 1
            t = (pow(m, a, N) * y - b[i]) % N
            ok = t % 3 == 0
            if n == 1:
                new[ok] += w[i]
            else:
                new[ok] += w[i] * d[(t[ok] // 3) % (N // 3)]
        if supp is None:
            supp = {r for r in range(3) if new[r] > 0}
        mask = np.isin(y % 3, list(supp))
        new[mask] /= new[mask].mean(); d = new
        mn = d[mask].min(); mins.append(mn)
        am = int(np.flatnonzero(mask)[np.argmin(d[mask])])
        row.append(f"{n}:{mn:.3g}" + (f"({mn / prev:.2f})" if prev else ""))
        prev = mn if mn > 0 else None
    print(f"{name:10s} m={m:2d} supp={sorted(supp)}\n   " + "  ".join(row), flush=True)
    MINS[name] = mins
    N = 3 ** NMAX; best = []
    for i in range(AMAX):                       # fixed point of branch a:  x = b_a / (m^a - 3)  in Z_3
        den = pow(m, i + 1) - 3
        if den % 3 == 0:
            continue
        xa = b[i] * pow(den, -1, N) % N
        best.append((v3d(am - xa, NMAX), i + 1, xa))
    best.sort(reverse=True)
    print(f"   argmin digits (low first) {''.join(str((am // 3 ** j) % 3) for j in range(NMAX))}; "
          f"closest branch fixed points (agree digits, a): {[(k, a) for k, a, _ in best[:3]]}", flush=True)
    if name in TRAPS:
        p, q = TRAPS[name]; xt = p * pow(q, -1, N) % N
        print(f"   e69 trap {p}/{q}: argmin agrees in {v3d(am - xt, NMAX)}/{NMAX} digits; "
              f"D_n(trap) = {d[xt]:.4g} vs min {d[mask].min():.4g}", flush=True)

# fits on the second half of the range: log min = c + s*log n (polynomial) vs c + n*log r (exponential)
print("fit on n in [NMAX/2, NMAX]:  poly exponent s (rms)   |   exp rate r (rms)")
for name, mins in MINS.items():
    ns = np.arange(1, len(mins) + 1); k = ns >= len(mins) // 2
    lm = np.log(np.array(mins)[k])
    for lab, X in (("poly", np.log(ns[k])), ("exp", ns[k].astype(float))):
        A = np.vstack([np.ones(k.sum()), X]).T; c, res, *_ = np.linalg.lstsq(A, lm, rcond=None)
        rms = np.sqrt(np.mean((A @ c - lm) ** 2))
        print(f"   {name:10s} {lab}: " + (f"s={c[1]:.3f}" if lab == "poly" else f"r={np.exp(c[1]):.4f}") + f"  rms={rms:.4f}")

