"""e448: the finite-field lens on cycles (old_notes_audit.md section C, I76).
A cycle of T_d (x -> x/2, (3x+d)/2) through an odd n, with length L, k odd steps at positions 0 = j_0 < ... < j_{k-1},
satisfies n*D = d*c_v, D = 2^L - 3^k, c_v = sum_i 3^(k-1-i) 2^(j_i) (Horner: c <- 3c + 2^j).  So a word v gives an integer
cycle iff D | c_v, for d = +1 if D > 0 and for d = -1 if D < 0 (n = d c_v / D > 0): ONE divisibility, the sign of d is
the side of log2(3) the shape lies on.  c_v mod p is the endpoint of the mod-p inverse graph walk along the word.
(A) exact check, L <= 16: all words with D | c_v, n = d c_v/D, each verified to be a T_d-periodic point with that word.
(B) the sieve: for shapes near the line and primes p | D (p <= PMAX), N_0(p) = #{words : p | c_v} by a DP over Z/p,
    ratio N_0 p / W (W = binom(L-1, k-1) words; ratio ~ 1 = equidistribution, which the mod-p spectral gap predicts), and
    the sieve bound min_p N_0(p) on the number of cycle words, against the heuristic W/|D|.
Usage: python e448_cycle_sieve.py A | B LMIN LMAX PMAX
"""
import sys, math, itertools
from sympy import factorint
def T(x, d): return x // 2 if x % 2 == 0 else (3 * x + d) // 2
def cv(js, k): 
    c = 0
    for j in js: c = 3 * c + 2 ** j
    return c
def dp_float(L, k, p):
    import numpy as np
    N = np.zeros((k + 1, p)); N[1, 1 % p] = 1.0; r = np.arange(p)
    for j in range(1, L):
        perm = (3 * r + pow(2, j, p)) % p; M = N.copy(); M[2:, perm] += N[1:k]; N = M
    return N[k]
def dp_counts(L, k, p):
    # N[i][r]: number of partial words using positions < j, i odd chosen, c = r mod p; position 0 forced odd
    N = [[0] * p for _ in range(k + 1)]; N[1][1 % p] = 1
    for j in range(1, L):
        pj = pow(2, j, p); M = [row[:] for row in N]
        for i in range(1, k):
            row, nxt = N[i], M[i + 1]
            for r in range(p):
                if row[r]: nxt[(3 * r + pj) % p] += row[r]
        N = M
    return N[k]
if sys.argv[1] == 'A':
    found = []
    for L in range(1, 17):
        for k in range(1, L + 1):
            D = 2 ** L - 3 ** k
            if D == 0: continue
            d = 1 if D > 0 else -1
            for rest in itertools.combinations(range(1, L), k - 1):
                js = (0,) + rest; c = cv(js, k)
                if c % D: continue
                n = d * c // D; x = n; ok = True
                for t in range(L):
                    if (x % 2 == 1) != (t in js): ok = False; break
                    x = T(x, d)
                ok = ok and x == n
                found.append((d, L, k, n, ok))
    bad = [f for f in found if not f[4]]
    prim = sorted(set((d, n) for d, L, k, n, ok in found))
    print(f"(A) L <= 16: {len(found)} words with D | c_v; all verified periodic: {not bad}")
    print("    distinct odd starting points: d=+1:", sorted(n for d, n in prim if d == 1), " d=-1:", sorted(n for d, n in prim if d == -1))
    # DP cross-check of the counts for a few shapes against enumeration (wrong variant: c <- 2c + 3^j must differ)
    for L, k in [(11, 7), (8, 5), (14, 9)]:
        D = abs(2 ** L - 3 ** k)
        enum = sum(1 for rest in itertools.combinations(range(1, L), k - 1) if cv((0,) + rest, k) % D == 0)
        print(f"    DP check (L,k)=({L},{k}) |D|={D}: DP N_0 = {dp_counts(L, k, D)[0]}, enumeration = {enum}")
else:
    LMIN, LMAX, PMAX = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    print(" L   k  side  log2W  log2|D|  log2(W/|D|)  primes p|D (<=PMAX): N0*p/W ...      sieve bound min N0   [true #cycle words]")
    for L in range(LMIN, LMAX + 1):
        k0 = int(L / math.log2(3))
        for k in (k0, k0 + 1):
            D = 2 ** L - 3 ** k; W = math.comb(L - 1, k - 1)
            fac = factorint(abs(D), limit=PMAX)
            ps = [p for p in fac if p <= PMAX and p > 3]
            stats = []
            for p in ps[:4]:
                N0 = dp_float(L, k, p)[0] if L > 40 else dp_counts(L, k, p)[0]; stats.append((p, N0))
            best = min((N0 for p, N0 in stats), default=None); best = f'{best:.3g}' if best is not None else '-'
            print(f"{L:3d} {k:3d}  {'+1' if D > 0 else '-1'}  {math.log2(W):6.1f}  {math.log2(abs(D)):7.1f}  {math.log2(W / abs(D)):9.1f}    "
                  + '  '.join(f"{p}:{N0 * p / W:.4f}" for p, N0 in stats) + f"    {best}", flush=True)
