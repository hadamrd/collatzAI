"""Exp 87: which object do the verified theorems talk about?  Atom-by-atom cross-check of Tao's law (reviewer item 1).
(A) VERBATIM transcription of El Jaouhari's Lean definition (SyracuseLaw.lean):
      letterLaw = geometricPMF(1/2) mapped a -> a+1, i.e. P(a) = 2^-a on a >= 1
      affineStep n a z = (2^a)^-1 * (3*z.val + 1)  in ZMod(3^(n+1))
      syracuseLaw (n+1) = letterLaw.bind (fun a => (syracuseLaw n).map (affineStep n a)),  syracuseLaw 0 = pure 0
    computed EXACTLY: 2^a mod 3^(n+1) has period L = 2*3^n, so the letters a = r (mod L) carry total weight
    2^-r / (1 - 2^-L)  (r = 1..L).  Integer arithmetic over the common denominator.
(B) Tao's explicit formula Syrac(Z/3^n) = sum_{j=0}^{n-1} 3^j 2^-(a_1+...+a_{j+1}) mod 3^n, exact DP over
    (partial letter sum mod 2*3^(n-1), partial value mod 3^n).
(C) our production recursion (e78/e80/e86 style): p_n(x) = sum_a 2^-a p_{n-1}((2^a x - 1)/3), floats, letters <= 60.
Then convention VARIANTS (floats) with the mean-1 least atom min D_n, D_n = law * #units, to locate other codes:
    V1: x' = 2^(+a) (3x+1);  V2: letters a >= 0 with P(a) = 2^-(a+1);  V3: reversed 3-powers sum_j 3^(n-1-j) 2^-S_{j+1}.
Usage: python e87_law_crosscheck.py NEXACT NVAR"""
import sys
from fractions import Fraction
import numpy as np

NEX = int(sys.argv[1]); NVAR = int(sys.argv[2])


def lean_law_exact(n):
    """(A): dict residue mod 3^n -> Fraction."""
    law = {0: Fraction(1)}                        # ZMod(3^0) = ZMod 1
    for m in range(n):                            # build level m+1 from level m
        M1 = 3 ** (m + 1); L = 2 * 3 ** m         # order of 2 mod 3^(m+1)
        den = 2 ** L - 1                          # weight of class r: 2^(L-r)/(2^L-1)
        new = {}
        for r in range(1, L + 1):
            w = Fraction(2 ** (L - r), den)
            inv = pow(pow(2, r, M1), -1, M1)
            for z, q in law.items():
                x = inv * (3 * z + 1) % M1        # z.val = z as an integer in [0, 3^m)
                new[x] = new.get(x, 0) + w * q
        law = new
    return law


def tao_formula_exact(n):
    """(B): exact law of sum_{j<n} 3^j 2^-S_{j+1} mod 3^n."""
    M = 3 ** n; L = 2 * 3 ** (n - 1); den = 2 ** L - 1
    inv2 = pow(2, -1, M)
    st = {(0, 0): Fraction(1)}                    # (S mod L, value mod M)
    for j in range(n):
        new = {}
        for (S, v), q in st.items():
            for r in range(1, L + 1):
                S2 = (S + r) % L
                v2 = (v + pow(3, j, M) * pow(inv2, S2, M)) % M
                key = (S2, v2)
                new[key] = new.get(key, 0) + q * Fraction(2 ** (L - r), den)
        st = new
    law = {}
    for (S, v), q in st.items():
        law[v] = law.get(v, 0) + q
    return law


def chain_float(n, sign=-1, a0=1, A=60):
    """(C) and V1/V2: preimage recursion. sign=-1: x = 2^-a (3y+1); sign=+1: x = 2^a (3y+1)."""
    d = np.array([1.0])
    for m in range(1, n + 1):
        M = 3 ** m; y = np.arange(M, dtype=np.int64); new = np.zeros(M)
        for a in range(a0, a0 + A):
            Pa = 2.0 ** -(a - a0 + 1)
            e = pow(2, a, 3 * M) if sign < 0 else pow(pow(2, a, 3 * M), -1, 3 * M)
            t = (e * y - 1) % (3 * M); ok = t % 3 == 0   # x = 2^-a(3y+1) <=> 3y = 2^a x - 1
            new[ok] += Pa * d[(t[ok] // 3) % (M // 3)]
        d = new
    return d


def reversed_float(n, A=40):
    """V3: law of sum_{j<n} 3^(n-1-j) 2^-S_{j+1} mod 3^n = recursion Y_j = 3 Y_{j-1} + 2^-S_j."""
    M = 3 ** n; L = 2 * 3 ** (n - 1); inv2 = pow(2, -1, M)
    pw = np.array([pow(inv2, s, M) for s in range(L)], dtype=np.int64)
    st = np.zeros((L, M)); st[0, 0] = 1.0
    yv = np.arange(M, dtype=np.int64)
    for _ in range(n):
        new = np.zeros((L, M))
        for a in range(1, A + 1):
            sh = np.roll(st, a, axis=0) * 2.0 ** -a      # S -> S + a (mod L)
            for S2 in range(L):
                row = sh[S2]
                if row.any():
                    np.add.at(new[S2], (3 * yv + pw[S2]) % M, row)
        st = new
    return st.sum(0)


def units_min_mean1(d, n):
    u = np.arange(3 ** n) % 3 != 0
    return float(d[u].min() / d[u].mean()), float(d[~u].sum())


print("== exact cross-check (A) Lean transcription vs (B) Tao formula vs (C) production recursion")
for n in range(1, NEX + 1):
    A_ = lean_law_exact(n)
    assert sum(A_.values()) == 1
    C_ = chain_float(n)
    dC = max(abs(float(A_.get(x, 0)) - C_[x]) for x in range(3 ** n))
    line = f"n={n}: sum=1 exact; max|A-C|={dC:.1e}"
    if n <= 4:
        B_ = tao_formula_exact(n)
        line += f"; A==B exactly: {all(A_.get(x, 0) == B_.get(x, 0) for x in range(3 ** n))}"
    units = [x for x in range(3 ** n) if x % 3]
    mn = min(A_.get(x, Fraction(0)) for x in units)
    nonunit = sum(A_.get(x, 0) for x in range(3 ** n) if x % 3 == 0)
    line += (f"; mass on non-units={nonunit}; normalizedMinimum 3^n*min={float(3 ** n * mn):.6f}"
             f"; mean-1 min D_n={float(mn * len(units)):.6f}")
    print(line, flush=True)

print("== convention variants: mean-1 least atom min D_n over units (and mass on non-units)")
for n in range(6, NVAR + 1):
    row = [f"n={n:2d}"]
    for name, d in (("Tao/C", chain_float(n)), ("V1 2^+a", chain_float(n, sign=+1)),
                    ("V2 a>=0", chain_float(n, a0=0))):
        mn, nu = units_min_mean1(d, n)
        row.append(f"{name}: {mn:.4f}" + (f" (nonunit mass {nu:.2f})" if nu > 1e-9 else ""))
    if n <= 7:
        mn, nu = units_min_mean1(reversed_float(n), n)
        row.append(f"V3 reversed: {mn:.4f}")
    print("  ".join(row), flush=True)
