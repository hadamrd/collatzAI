"""e297: orders 19 item E -- multi-history determinant at g = 2: does any m-fold auxiliary integer beat pairwise?

Histories: words w of length n (letters >= 1), total A; offset G(rev w) = 2^A c_w(2) (Separation.lean), and Y = x mod 3^n
iff c_w = x mod 3^n iff G = x 2^A mod 3^n.  Multiplicity N_A(x) = #{w: length n, total A, c_w = x mod 3^n}.
Checks:
 (1) pairwise separation is vacuous at length n: 3^n < 3^n 2^{S+S'} always (printed for the record);
 (2) exact max_x N_A(x) vs the trivial (pairwise/spacing) bound floor(2^A) + 1 and vs the mean C(A-1,n-1)/3^n;
     the gap max/mean is what an m-fold method would have to control;
 (3) determinants: for triples in one class, D3 = det[[1, G_i, 2^{A_i}]] : identically 0 when A_1 = A_2 = A_3 (count),
     and v3(D3) vs n when the totals differ (is the divisibility ever > n beyond what the pairwise minors force?);
     binary Vandermonde det[G_i^k 2^{A_i (m-1-k)}] = prod_{i<j} (G_j 2^{A_i} - G_i 2^{A_j}) checked exactly for m = 3, 4.
Usage: python e297_multicollision.py NMAX
"""
import sys, itertools, math, random
from collections import defaultdict
from fractions import Fraction
NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 12
def v3(x):
    if x == 0: return 10**9
    k = 0
    while x % 3 == 0: x //= 3; k += 1
    return k
print("(1) pairwise separation at length n: 3^e < 3^n 2^{S+S'} with e = n is always true -> vacuous")
for n in range(4, NMAX+1):
    M = 3**n; inv2 = pow(2, -1, M)
    # DP over words: state (total A, c mod 3^n) via c_w = sum_j 3^{j-1} 2^{-S_j}; count words, A <= Amax
    Amax = 2*n + 6
    cur = {(0, 0): 1}; pw3 = 1
    for j in range(n):
        nxt = defaultdict(int)
        for (A, c), cnt in cur.items():
            for a in range(1, Amax - A - (n - j - 1) + 1):
                S = A + a
                nxt[(S, (c + pw3*pow(inv2, S, M)) % M)] += cnt
        cur = nxt; pw3 *= 3
    byA = defaultdict(list)
    for (A, c), cnt in cur.items(): byA[A].append(cnt)
    rows = []
    for A in sorted(byA):
        if A < n + 1: continue
        mx = max(byA[A]); tot = sum(byA[A]); mean = tot/M
        rows.append((A, mx, mean, 2**A))
    A2 = 2*n
    r = [x for x in rows if x[0] in (n + n//2, 2*n, 2*n + 4)]
    print(f"n={n:2d}: " + "  ".join(f"A={A}: max {mx} mean {mean:.2f} max/mean {mx/mean if mean else 0:.2f} trivial 2^A/max {tr/mx:.1e}"
                                    for A, mx, mean, tr in r), flush=True)
# (3) determinants
random.seed(1)
n = 9; M = 3**n
def G(r):
    return 0 if not r else 2**r[0]*G(r[1:]) + 3**(len(r)-1)
cls = defaultdict(list)
for w in itertools.product(range(1, 5), repeat=n):
    A = sum(w); g = G(w[::-1])
    cls[(g * pow(pow(2, A, M), -1, M)) % M].append((g, A))
big = [v for v in cls.values() if len(v) >= 3]
z_eq = z_tot = 0; excess = []
for v in random.sample(big, min(400, len(big))):
    for (g1, a1), (g2, a2), (g3, a3) in itertools.combinations(v[:12], 3):
        D = (g2*2**a3 - g3*2**a2) - (g1*2**a3 - g3*2**a1) + (g1*2**a2 - g2*2**a1)   # det[[1,G,2^A]] expanded
        if a1 == a2 == a3:
            z_eq += 1; assert D == 0
        else:
            z_tot += 1; excess.append(v3(D) - n)
print(f"(3) n={n}, letters<=4: triples with equal totals: {z_eq}, D3 = 0 identically (asserted)")
print(f"    triples with unequal totals: {z_tot}; v3(D3) - n: min {min(excess)}, mean {sum(excess)/len(excess):.3f}, max {max(excess)}, "
      f"fraction > 0: {sum(e > 0 for e in excess)/len(excess):.3f} (random-integer expectation 1/3 + 1/9 + ... = 0.5)")
ok = True
for m in (3, 4):
    for _ in range(200):
        v = random.choice([x for x in big if len(x) >= m]); pts = random.sample(v, m)
        Mx = [[Fraction(g)**k * Fraction(2)**(a*(m-1-k)) for k in range(m)] for g, a in pts]
        # exact determinant
        import copy
        A_ = copy.deepcopy(Mx); det = Fraction(1)
        for i in range(m):
            p = next(r for r in range(i, m) if A_[r][i] != 0)
            if p != i: A_[i], A_[p] = A_[p], A_[i]; det = -det
            det *= A_[i][i]
            for r in range(i+1, m):
                f = A_[r][i]/A_[i][i]
                A_[r] = [A_[r][c] - f*A_[i][c] for c in range(m)]
        prod = 1
        for i in range(m):
            for j in range(i+1, m):
                (gi, ai), (gj, aj) = pts[i], pts[j]; prod *= (gj*2**ai - gi*2**aj)
        ok &= (det == prod)
print(f"    binary Vandermonde = product of pairwise minors (m = 3, 4; 400 exact checks): {ok}")
