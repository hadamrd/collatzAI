"""e452: the two charts of one rational periodic point (duality.md section 4, I80).
For a word v (length L, k odd steps, first letter odd) the rational periodic point is x_v = c_v / D, D = 2^L - 3^k
(T(x) = x/2, (3x+1)/2; T^L(x) = (3^k x + c_v)/2^L).  2-adic chart r_v = x_v mod 2^L (= the Terras class of v, checked
by iterating), 3-adic chart m_v = x_v mod 3^k (Tao's Syracuse residue up to sign).  Claims:
 (i)  r_v reproduces v under T (PROVED: x_v has periodic word v); cycle iff r_v = c_v/D iff m_v = c_v/D (B1, both charts);
 (ii) r_v mod 2^a depends only on the first a letters; m_v mod 3^b depends only on the letters after the
      (k-b)-th odd step (PROVED: Horner);
 (iii) hence over uniform words of the shape, (r_v mod 2^a, m_v mod 3^b) is close to a product law at every (a, b)
      with prefix and suffix disjoint; the joint chi^2 against the product of marginals is measured, and against a
      wrong variant (m'_v = the 3-adic residue of the *prefix* c-value, overlapping r_v's window) which must correlate.
Usage: python e452_two_charts.py L k
"""
import sys, math, itertools
import numpy as np
L, k = int(sys.argv[1]), int(sys.argv[2])
D = 2 ** L - 3 ** k; assert D != 0
M2, M3 = 2 ** L, 3 ** k
inv2 = pow(D % M2, -1, M2); inv3 = pow(D % M3, -1, M3)
def T(x): return x // 2 if x % 2 == 0 else (3 * x + 1) // 2
words = list(itertools.combinations(range(1, L), k - 1))
R = np.empty(len(words), dtype=np.int64); Mv = np.empty(len(words), dtype=np.int64); Mw = np.empty(len(words), dtype=np.int64)
bad = 0; cyc = 0
for idx, rest in enumerate(words):
    pos = (0,) + rest; c = 0
    for j in pos: c = 3 * c + 2 ** j
    r = c * inv2 % M2; m = c * inv3 % M3
    if idx < 3000:   # (i) the 2-adic chart reproduces the word
        x = r; s = set(pos)
        for t in range(L):
            if (x % 2 == 1) != (t in s): bad += 1; break
            x = T(x)
    if c % D == 0: cyc += 1; assert r == m == c // D
    elif r == m: print("coincidence without cycle?", pos)
    cp = 0
    for j in pos[: k // 2]: cp = 3 * cp + 2 ** j      # prefix-only c (wrong variant)
    R[idx] = r; Mv[idx] = m; Mw[idx] = cp * inv3 % M3
print(f"L={L} k={k} D={D} W={len(words)}: chart (i) failures {bad}/3000, cycles {cyc}")
def chi2(A, B, nA, nB):
    J = np.zeros((nA, nB)); np.add.at(J, (A % nA, B % nB), 1)
    E = J.sum(1, keepdims=True) * J.sum(0, keepdims=True) / J.sum()
    return ((J - E) ** 2 / np.maximum(E, 1e-12)).sum() / ((nA - 1) * (nB - 1))   # ~1 under independence
print(" a  b   chi2/dof (r mod 2^a, m mod 3^b)   wrong variant (r, prefix residue)")
for a, b in [(2, 1), (3, 2), (4, 2), (5, 3), (6, 3), (7, 4), (8, 4)]:
    print(f"{a:2d} {b:2d}   {chi2(R, Mv, 2 ** a, 3 ** b):10.3f}                       {chi2(R, Mw, 2 ** a, 3 ** b):10.3f}")
