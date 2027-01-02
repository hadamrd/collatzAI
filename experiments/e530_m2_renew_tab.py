"""e530: first-return block table at the norm-3 point g_b (root = 2 mod 3 of x^2 + b x + 3), and the Lean
kernel-table file for the renewal port (default b = -2: writes lean/BetRenewM2Tab.lean).

Claim (VERIFIED, exact integers).
  The ordered pairs (u, v), u != v, of words over letters >= 1 with equal length l, equal total T, W(u) = W(v) in
  Z[x]/(x^2 + b x + 3) and no proper prefix pair with equal total and equal W number exactly f_{l,E} of e501
  (E = T - l) for every (l, E) in the window l <= LMAX, E <= EMAX.  W(a.u') = x^{T(u')} + 3 W(u'), W(empty) = 0
  (same recursion as Lean BetRenewQuad.wQ).  With the Lean lower weights w_b(t0,t1) = 3^l (1-t1)^{2l} t0^{2E}
  and the diagonal blocks (a, a), a <= DIAG, the certificate sum exceeds 1 on every cell of a rational cover of
  [1/2, THETA0] (exact Fractions).

Check.
  Block counts vs e501's f (e501 loaded as a module: its hashed and exact-int64 count paths, graded inversion);
  an independent graded inversion here; root of x^2 + b x + 3 is = 2 mod 3 and Hensel-lifts (f'(2) a unit).
  Wrong variants: 'wrong' uses x^2 + x + 3 (the E1 relation) on the b-table and reports how many b-blocks fail
  to merge there; and the certificate at THETA_FAIL > pointwise threshold must be < 1.

Usage: [CH=chunk] python e530_m2_renew_tab.py LMAX EMAX b THETA0 [write]
  e.g. 8 6 -2 51/100 write (CH 46, 7 s kernel build);  CH=250 ... 10 8 -2 5119/10000 write (the Lean table: 8 min build)
"""
import sys, io, contextlib, importlib.util
from fractions import Fraction as Fr
from collections import defaultdict

LMAX, EMAX, B = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
THETA0 = Fr(sys.argv[4])
WRITE = len(sys.argv) > 5 and sys.argv[5] == "write"
DIAG = 40


def mk(b):
    cache = {0: (1, 0)}

    def powQ(k):
        if k not in cache:
            x, y = powQ(k - 1)
            cache[k] = (-3 * y, x - b * y)
        return cache[k]

    def W(word):
        w, t = (0, 0), 0
        for a in reversed(word):
            e = powQ(t)
            w = (e[0] + 3 * w[0], e[1] + 3 * w[1])
            t += a
        return w
    return W


W = mk(B)


def words(l, E):
    if l == 0:
        if E == 0:
            yield ()
        return
    for a in range(1, E + 2):
        for rest in words(l - 1, E - (a - 1)):
            yield (a,) + rest


def prefix_merged(u, v):
    return any(sum(u[:k]) == sum(v[:k]) and W(u[:k]) == W(v[:k]) for k in range(1, len(u)))


blocks, count, c = [], defaultdict(int), {}
for l in range(1, LMAX + 1):
    for E in range(EMAX + 1):
        cls = defaultdict(list)
        for w in words(l, E):
            cls[W(w)].append(w)
        c[(l, E)] = sum(len(ws) ** 2 for ws in cls.values())
        if l < 2:
            continue
        for ws in cls.values():
            for u in ws:
                for v in ws:
                    if u != v and not prefix_merged(u, v):
                        blocks.append((u, v)); count[(l, E)] += 1
f = {}
for l in range(1, LMAX + 1):
    for E in range(EMAX + 1):
        s = c[(l, E)]
        for k in range(1, l):
            for e1 in range(E + 1):
                s -= f[(k, e1)] * c[(l - k, E - e1)]
        f[(l, E)] = s
mism = [k for k in f if k[0] >= 2 and count[k] != f[k]]
print(f"b={B} window ({LMAX},{EMAX}): {len(blocks)} ordered first-return blocks; mismatches vs inversion: {mism[:5]}")
assert not mism

# e501 cross-check (its own code path)
spec = importlib.util.spec_from_file_location("e501", "e501_norm3_family.py")
argv0 = sys.argv
sys.argv = ["e501", str(LMAX), str(EMAX), str(B)]
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    e501 = importlib.util.module_from_spec(spec); spec.loader.exec_module(e501)
sys.argv = argv0
f501 = e501.first_returns(e501.counts(B, "exact") or e501.counts(B, "hash"))
m501 = [k for k in f501 if k[0] >= 2 and f501[k] != count[k]]
print(f"e501 f vs explicit block counts: {len(m501)} mismatches; e501 total {sum(v for k, v in f501.items() if k[0] >= 2)}")
assert not m501
assert all(u[0] != v[0] for u, v in blocks), "first return must differ in the first letter"

# the 3-adic root: x^2 + b x + 3 = x (x + b) mod 3; simple root -b = 2 mod 3 (f'(2) = 4 + b a unit)
assert (-B) % 3 == 2 and (4 + B) % 3 != 0 and (4 + 2 * B + 3) % 3 == 0
z, N = 2, 20
for _ in range(6):
    z = (z - (z * z + B * z + 3) * pow(2 * z + B, -1, 3 ** N)) % 3 ** N
assert (z * z + B * z + 3) % 3 ** N == 0 and z % 3 == 2
print(f"root = {z} mod 3^{N} (= 2 mod 3, Hensel)")

# wrong variant: the E1 relation on these blocks
WE1 = mk(1)
bad = sum(1 for u, v in blocks if WE1(u) != WE1(v))
print(f"wrong variant (x^2 + x + 3 on the b-table): {bad} of {len(blocks)} blocks do NOT merge there")


def cert(t0, t1, bl=blocks):
    s = sum(3 * (1 - t1) ** 2 * t0 ** (2 * (a - 1)) for a in range(1, DIAG + 1))
    for u, v in bl:
        l, E = len(u), sum(u) - len(u)
        s += 3 ** l * (1 - t1) ** (2 * l) * t0 ** (2 * E)
    return s


lo, hi = Fr(1, 2), Fr(99, 100)
for _ in range(40):
    mid = (lo + hi) / 2
    if cert(mid, mid) > 1: lo = mid
    else: hi = mid
print(f"pointwise threshold of the Lean-weight sum (DIAG={DIAG}): {float(lo):.6f}")

t0, cells, step = Fr(1, 2), [], Fr(1, 100)
while t0 < THETA0:
    st = step
    while st > Fr(1, 10 ** 7):
        t1 = min(t0 + st, THETA0)
        if cert(t0, t1) > 1: break
        st /= 2
    else:
        raise SystemExit(f"cover FAILS at t0 = {float(t0)}")
    cells.append((t0, t1, cert(t0, t1))); t0 = t1
print(f"cover of [1/2, {THETA0}] by {len(cells)} cells, min margin {float(min(m for *_, m in cells) - 1):.3e}")
for a, b2, m in cells: print(f"  [{a}, {b2}]  cert - 1 = {float(m - 1):.3e}")
tf = Fr(int(float(lo) * 10 ** 4) + 1, 10 ** 4)
print(f"wrong variant: cert at theta = {tf} (above threshold) = {float(cert(tf, tf)):.6f} (must be < 1)")
assert cert(tf, tf) < 1

if WRITE:
    maxlen = max(len(u) for u, _ in blocks); K0 = max(DIAG, max(max(u + v) for u, v in blocks)) + 1
    fmt = lambda w: "[" + ", ".join(map(str, w)) + "]"
    CH = int(__import__("os").environ.get("CH", "46"))
    chunks = [blocks[i:i + CH] for i in range(0, len(blocks), CH)]

    def deflist(name, bl):
        lines = ["  " + ", ".join(f"({fmt(u)}, {fmt(v)})" for u, v in bl[i:i + 6]) for i in range(0, len(bl), 6)]
        return f"def {name} : List (List ℕ × List ℕ) := [\n" + ",\n".join(lines) + "]"
    names = ["diagB"] + [f"tbl{i}" for i in range(len(chunks))]
    tbldefs = "\n\n".join(deflist(f"tbl{i}", ch) for i, ch in enumerate(chunks))
    ok = "\n".join(f"theorem ok_{a} : {a}.all (okB ({B}) {maxlen} {K0}) = true := by decide +kernel" for a in names)
    ok_names = ", ".join(f"ok_{a}" for a in names)
    pw = "\n".join(f"theorem pw_{a} : pwB {a} = true := by decide +kernel" for a in names)
    crn = [(a, b2) for i, a in enumerate(names) for b2 in names[i + 1:]]
    cr = "\n".join(f"theorem cr_{a}_{b2} : crossB {a} {b2} = true := by decide +kernel" for a, b2 in crn)
    thm_names = ", ".join([f"pw_{a}" for a in names] + [f"cr_{a}_{b2}" for a, b2 in crn])
    q = lambda x: f"({x.numerator} / {x.denominator} : ℚ)"
    certs = "\n\n".join(f"theorem cert{i} : (1 : ℚ) < ((blocks.map (wq {q(a)} {q(b2)})).sum) := by decide +kernel"
                        for i, (a, b2, _) in enumerate(cells))
    src = f'''import BetRenewQuad
import BetRenewTab

/-!
# Renewal port to `b = {B}`: the block table (generated by `e530_m2_renew_tab.py {LMAX} {EMAX} {B} {THETA0} write`)

The point is the root `≡ 2 (mod 3)` of `x² + ({B}) x + 3`. `blocks` = the {DIAG} diagonal blocks `([a], [a])`,
`1 ≤ a ≤ {DIAG}`, followed by the {len(blocks)} ordered first-return pairs at window `(L ≤ {LMAX}, E ≤ {EMAX})`
(counts equal e501's `f_{{L,E}}`). Kernel-checked (`decide +kernel`, chunked):
* `blocks_ok` : `okB ({B}) {maxlen} {K0}` on every block (equal lengths in `[1, {maxlen}]`, equal totals, exact merge
  `wQ ({B})`, letters `< {K0}`);
* `blocks_pwB` : the pairwise prefix-free / distinctness check of `BetRenewTab.pwB`;
* `cert0 … cert{len(cells)-1}` : `Σ_b 3^ℓ ∏ lbq(U_b) ∏ lbq(V_b) > 1` on each cell of the cover of `[1/2, {THETA0}]`,
  with `BetRenewTab.lbq a = (1 - t₁) t₀^(a-1)`.
-/

namespace BetRenewM2Tab

open BetRenewQuad
open BetRenewTab (lbq wq pwB crossB pwB_append crossB_append_left crossB_append_right)

def diagB : List (List ℕ × List ℕ) := (List.range {DIAG}).map (fun a => ([a + 1], [a + 1]))

{tbldefs}

def blocks : List (List ℕ × List ℕ) := {" ++ ".join(names)}

{ok}

set_option linter.unusedSimpArgs false in
theorem blocks_ok : blocks.all (okB ({B}) {maxlen} {K0}) = true := by
  simp only [blocks, List.all_append, {ok_names}, Bool.and_self]

{pw}

{cr}

set_option linter.unusedSimpArgs false in
theorem blocks_pwB : pwB blocks = true := by
  simp only [blocks, pwB_append, crossB_append_left, crossB_append_right, {thm_names}, Bool.and_self]

{certs}

end BetRenewM2Tab
'''
    open("lean/BetRenewM2Tab.lean", "w").write(src)
    print("wrote lean/BetRenewM2Tab.lean: blocks", len(blocks), "K0", K0, "maxlen", maxlen, "cells", len(cells))
