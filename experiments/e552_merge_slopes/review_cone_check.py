"""Referee: do any atoms (elements of B0 at E1) with a + b <= NMAX lie outside the strict cone a + 1 <= 2b, b + 1 <= 2a?
Direct exhaustive enumeration of every content (a, b) outside the cone (a >= 2b or b >= 2a) with a + b <= NMAX,
NO use of Theorem 2, Theorem 3 or the mirror.  For each content: all paths, V(p) = g^n Pi(p) = sum_i 3^{N_i} g^{n-i}
hashed in F_P (P = 2^61 - 1, g -> root of t^2 + t + 3 mod P; a ring hom, so distinct hashes => no merge).  Hash
collisions are re-checked exactly (Q(sqrt(-11)) word-level W and direct vertex sums, indep_families.analyse).
Reports per content: #paths, #exact merged ordered pairs (p != q), #atoms.
Usage: python3 cone_check.py NMAX [side]   side in {both, low (a >= 2b), high (b >= 2a)}"""
import sys, time
from collections import defaultdict
from indep_families import analyse
P = 2305843009213693951; R = 793066573779636043
assert (R * R + R + 3) % P == 0
NMAX = int(sys.argv[1]); side = sys.argv[2] if len(sys.argv) > 2 else 'both'
P3 = [pow(3, k, P) for k in range(NMAX + 2)]


def paths(a, b):
    out = defaultdict(list)
    st = [(0, 0, 1, 0)]      # (r, u, hash, bits); hash of V for the prefix; bits: path as int, bit i = 1 iff step i is R
    while st:
        r, u, h, bits = st.pop()
        if r == a and u == b:
            out[h].append(bits); continue
        n = r + u
        hg = (h * R) % P
        if r < a: st.append((r + 1, u, (hg + P3[r + 1]) % P, bits | (1 << n)))
        if u < b: st.append((r, u + 1, (hg + P3[r]) % P, bits))
    return out


def tostr(bits, n): return ''.join('R' if (bits >> i) & 1 else 'U' for i in range(n))


def contents():
    if side.startswith('row'):
        a0 = int(side[3:]); return [(a0, b) for b in range(0, 4 * a0 * a0 - a0 - 3 + 1)]
    if side == 'ctrl': return [(2, 2), (3, 4), (4, 5), (5, 5), (5, 7), (5, 8), (6, 3)]
    L = []
    import os
    for N in range(int(os.environ.get("NMIN", "2")), NMAX + 1):
        for a in range(N + 1):
            b = N - a
            low = a >= 2 * b; high = b >= 2 * a
            if (side in ('both', 'low') and low) or (side in ('both', 'high') and high and not low): L.append((a, b))
    return L


t0 = time.time(); tot_paths = 0; tot_merge = 0; atoms = []
for a, b in contents():
    n = a + b
    grp = paths(a, b); npaths = sum(len(v) for v in grp.values()); tot_paths += npaths
    merged = 0; at = 0
    for h, L in grp.items():
        if len(L) < 2: continue
        S = [tostr(x, n) for x in L]
        PV = []; PD = []
        for p in S:                       # exact prefix values in Z[g], basis (1, g), g^2 = -g - 3
            v = (1, 0); N = 0; lst = [v]; rc = [0]
            for c in p:
                N += c == 'R'; v = (-3 * v[1] + 3 ** N, v[0] - v[1]); lst.append(v); rc.append(N)
            PV.append(lst); PD.append(rc)
        for i in range(len(S)):
            for j in range(len(S)):
                if i == j or PV[i][-1] != PV[j][-1]: continue
                merged += 1
                irr = not any(PD[i][k] == PD[j][k] and PV[i][k] == PV[j][k] for k in range(1, n))
                if irr:
                    res = analyse([S[i][k] + S[j][k] for k in range(n)])
                    assert res['merged'] and res['irr']
                    at += 1; atoms.append((a, b, S[i], S[j]))
    tot_merge += merged
    if at or (merged and not side.startswith("row")): print(f"({a},{b}): paths {npaths}, merged ordered pairs {merged}, ATOMS {at}", flush=True)
print(f"contents checked: {len(contents())}, paths {tot_paths}, merged pairs {tot_merge}, atoms outside cone: {len(atoms)}",
      f"({time.time() - t0:.0f} s)")
for x in atoms[:20]: print("  ATOM", x)
