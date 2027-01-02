"""e531: independent statement audit of the Lean table lean/BetRenewM2Tab.lean (renewal port to b = -2).

Claim (VERIFIED, exact). The blocks written in the Lean file (parsed from the .lean source, not from e530's memory)
  (1) are 40 diagonal blocks plus ordered pairs whose per-(L, E) counts equal e501's first-return counts f_{L,E};
  (2) merge at the actual 3-adic point: with z the root = 2 mod 3 of x^2 - 2x + 3 (Hensel, mod 3^40), the prefix
      parts Y_L(u) = sum_i 3^i z^{-(a_1+...+a_{i+1})} agree mod 3^40 for u, v, and no proper prefix pair with equal
      totals has equal Y at that level (first return), and they are pairwise prefix-free;
  (3) exact merge in Q(g): W(u) - W(v) is divisible by x^2 - 2x + 3 in Z[x] (sympy-free polynomial division).
Wrong variants (must fail): (a) at the E1 root (x^2 + x + 3) almost no block merges; (b) at a wrong lift z + 3^5
  of the root no block merges mod 3^40; (c) the cert at theta = (top of the cover) + 1/1000 is < 1.
  (The other root of x^2 - 2x + 3 is = 0 mod 3, a non-unit, so it is not a point of the family.)
Usage: python e531_m2_tab_audit.py [lean/BetRenewM2Tab.lean]
"""
import re, sys, io, contextlib, importlib.util
from fractions import Fraction as Fr
from collections import Counter

path = sys.argv[1] if len(sys.argv) > 1 else "lean/BetRenewM2Tab.lean"
src = open(path).read()
tbl = []
for m in re.finditer(r"def tbl\d+ : List \(List ℕ × List ℕ\) := \[(.*?)\]\n\n", src, re.S):
    for u, v in re.findall(r"\(\[([\d, ]+)\], \[([\d, ]+)\]\)", m.group(1)):
        tbl.append((tuple(map(int, u.split(","))), tuple(map(int, v.split(",")))))
nd = int(re.search(r"def diagB .*?List.range (\d+)", src).group(1))
LMAX = max(len(u) for u, _ in tbl); EMAX = max(sum(u) - len(u) for u, _ in tbl)
print(f"parsed {len(tbl)} table blocks + {nd} diagonal; max L {LMAX}, max E {EMAX}")

# (1) counts vs e501 (e501's window = the generator window; recover it from the header)
L0, E0 = map(int, re.search(r"window `\(L ≤ (\d+), E ≤ (\d+)\)`", src).groups())
spec = importlib.util.spec_from_file_location("e501", "e501_norm3_family.py")
sys.argv = ["e501", str(L0), str(E0), "-2"]
with contextlib.redirect_stdout(io.StringIO()):
    e501 = importlib.util.module_from_spec(spec); spec.loader.exec_module(e501)
f = e501.first_returns(e501.counts(-2, "exact") or e501.counts(-2, "hash"))
cnt = Counter((len(u), sum(u) - len(u)) for u, _ in tbl)
bad = [k for k in f if k[0] >= 2 and f[k] != cnt.get(k, 0)] + [k for k in cnt if k not in f]
print(f"(1) per-(L,E) counts vs e501 f (window ({L0},{E0})): {len(bad)} mismatches")
assert not bad and len(set(tbl)) == len(tbl)

# (2) 3-adic check at the actual root
N = 40; M = 3 ** N


def root(b, z0):
    z = z0
    for _ in range(8):
        z = (z - (z * z + b * z + 3) * pow(2 * z + b, -1, M)) % M
    assert (z * z + b * z + 3) % M == 0
    return z


def Y(word, zi):
    s, t = 0, 0
    for i, a in enumerate(word):
        t += a; s = (s + pow(3, i, M) * pow(zi, t, M)) % M
    return s


def check(z):
    zi = pow(z, -1, M)
    merged = sum(1 for u, v in tbl if sum(u) == sum(v) and Y(u, zi) == Y(v, zi))
    fr = sum(1 for u, v in tbl if not any(sum(u[:k]) == sum(v[:k]) and Y(u[:k], zi) == Y(v[:k], zi)
                                          for k in range(1, len(u))))
    return merged, fr


z = root(-2, 2); assert z % 3 == 2
print(f"root of x^2-2x+3, = 2 mod 3: {z % 3**20} mod 3^20")
mg, fr = check(z)
print(f"(2) merge mod 3^{N} at the root: {mg}/{len(tbl)}; first-return (no proper prefix merge): {fr}/{len(tbl)}")
assert mg == fr == len(tbl)
allb = [((a,), (a,)) for a in range(1, nd + 1)] + tbl
pf = all(any(b[0][j] != c[0][j] or b[1][j] != c[1][j] for j in range(min(len(b[0]), len(c[0]))))
         for i, b in enumerate(allb) for c in allb[i + 1:])
print(f"    pairwise prefix-free: {pf}")
assert pf

# (3) exact divisibility in Z[x]


def Wpoly(word):  # W(u) = sum_i 3^i x^{T - T_{i+1}} as a coefficient list
    T = sum(word); c = [0] * (T + 1); t = 0
    for i, a in enumerate(word):
        t += a; c[T - t] += 3 ** i
    return c


def divisible(p, q=(3, -2, 1)):  # q = 3 - 2x + x^2 (monic), low-degree first
    p = p[:]
    for d in range(len(p) - 1, 1, -1):
        c = p[d]
        if c:
            p[d] -= c; p[d - 1] -= c * q[1]; p[d - 2] -= c * q[0]
    return all(x == 0 for x in p)


ex = sum(1 for u, v in tbl if divisible([a - b for a, b in zip(Wpoly(u) + [0] * 99, Wpoly(v) + [0] * 99)]))
print(f"(3) x^2 - 2x + 3 divides W(u) - W(v) in Z[x]: {ex}/{len(tbl)}")
assert ex == len(tbl)

# wrong variants
zE1 = root(1, 2)
print(f"(a) wrong root (E1, x^2+x+3): merges {check(zE1)[0]}/{len(tbl)} (must be far from all)")
assert check(zE1)[0] < len(tbl) // 10
zw = (z + 3 ** 5) % M
print(f"(b) wrong lift z + 3^5: merges mod 3^{N} {check(zw)[0]}/{len(tbl)} (must be 0)")
assert check(zw)[0] == 0


def cert(t0, t1):
    s = sum(3 * (1 - t1) ** 2 * t0 ** (2 * (a - 1)) for a in range(1, nd + 1))
    return s + sum(3 ** len(u) * (1 - t1) ** (2 * len(u)) * t0 ** (2 * (sum(u) - len(u))) for u, _ in tbl)


cells = [(Fr(a.replace(" ", "")), Fr(b.replace(" ", ""))) for a, b in
         re.findall(r"wq \(([\d ]+/[\d ]+) : ℚ\) \(([\d ]+/[\d ]+) : ℚ\)", src)]
ok = all(cert(a, b) > 1 for a, b in cells)
cont = cells[0][0] == Fr(1, 2) and all(cells[i][1] == cells[i + 1][0] for i in range(len(cells) - 1))
print(f"cells: {len(cells)}, contiguous from 1/2 to {cells[-1][1]}: {cont}; all certs > 1 (Python): {ok}")
assert ok and cont
th = cells[-1][1] + Fr(1, 1000)
print(f"(c) cert at theta = {th}: {float(cert(th, th)):.6f} (must be < 1)")
assert cert(th, th) < 1
print("AUDIT PASSED")
