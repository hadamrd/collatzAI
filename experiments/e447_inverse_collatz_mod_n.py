"""e447: corrected versions of two old notes (paper/old_notes_audit.md).
(A) Full inverse Collatz graph on Z/n, gcd(n,6) = 1: edges i -> 2i and i -> (i-1)/3 for EVERY i (no representative
    condition; 3 is a unit).  Claim (PROVED below, checked here): det A_n = (2/n) * prod over cycles of U(x) = (x-1)/6 of
    (1 - (-1)^len); if 5 does not divide n, U is conjugate to x -> x/6 (fixed point -1/5), so
    det A_n = (2/n) * prod_{d | n} (1 - (-1)^{ord_d 6})^{phi(d)/ord_d 6};  A_n singular iff ord_d(6) is even for some d | n.
(B) The inverse Collatz random walk mod p: X -> 2X or X -> (X-1)/3, prob 1/2 each.  Mixing time (TV < 1/4, worst of
    NSTART starts) against log p, for primes p; controls: no shift (X -> X/3, multiplicative only: must NOT mix, 0 is
    fixed), the d = -1 twin X -> (X+1)/3 (conjugate by X -> -X: must be identical), and X -> 2X, 2X+1 (Chung-Diaconis-
    Graham type).  Usage: python e447_inverse_collatz_mod_n.py A NMAX | B PMAX NSTART
"""
import sys, math, random
import numpy as np
def jacobi(a, n):
    a %= n; r = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5): r = -r
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3: r = -r
        a %= n
    return r if n == 1 else 0
def det_bareiss(M):
    M = [r[:] for r in M]; n = len(M); sign = 1; prev = 1
    for k in range(n - 1):
        if M[k][k] == 0:
            sw = next((i for i in range(k + 1, n) if M[i][k]), None)
            if sw is None: return 0
            M[k], M[sw] = M[sw], M[k]; sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n): M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) // prev
        prev = M[k][k]
    return sign * M[n - 1][n - 1]
def ordmod(a, d):
    if d == 1: return 1
    k, x = 1, a % d
    while x != 1: x = x * a % d; k += 1
    return k
def cycles_pred(n):
    i6 = pow(6, -1, n); seen = [False] * n; prod = 1
    for s0 in range(n):
        if seen[s0]: continue
        L, x = 0, s0
        while not seen[x]: seen[x] = True; x = (x - 1) * i6 % n; L += 1
        prod *= 1 - (-1) ** L
    return jacobi(2, n) * prod
def order_pred(n):
    prod = 1
    for d in range(1, n + 1):
        if n % d: continue
        phi = sum(1 for x in range(1, d + 1) if math.gcd(x, d) == 1) if d > 1 else 1
        o = ordmod(6, d); prod *= (1 - (-1) ** o) ** (phi // o)
    return jacobi(2, n) * prod
if sys.argv[1] == 'A':
    NMAX = int(sys.argv[2]); bad = bad2 = 0; sing = []; tot = 0
    for n in range(5, NMAX + 1):
        if math.gcd(n, 6) != 1: continue
        i3 = pow(3, -1, n); A = [[0] * n for _ in range(n)]
        for i in range(n): A[i][2 * i % n] += 1; A[i][(i - 1) * i3 % n] += 1
        d = det_bareiss(A); tot += 1
        bad += d != cycles_pred(n)
        if n % 5: bad2 += d != order_pred(n)
        if d == 0: sing.append(n)
    print(f"(A) n <= {NMAX}, gcd(n,6)=1: {tot} cases; mismatches vs cycle formula {bad}; vs order formula (5 not | n) {bad2}")
    print(f"    singular: {len(sing)} of {tot}; nonsingular n: {[n for n in range(5, NMAX + 1) if math.gcd(n, 6) == 1 and n not in sing]}")
    # corollary: for gcd(n,30)=1, singular iff ord_n(6) even (ord_d 6 divides ord_n 6 for d | n) -- check
    cor = sum(1 for n in range(5, NMAX + 1) if math.gcd(n, 30) == 1 and ((n in sing) != (ordmod(6, n) % 2 == 0)))
    print(f"    corollary 'singular iff ord_n(6) even' (gcd(n,30)=1): disagreements {cor}")
    # wrong variants (must disagree): ord_n(2) even; ord_n(3) even
    for a in (2, 3):
        wv = sum(1 for n in range(5, NMAX + 1) if math.gcd(n, 30) == 1 and ((n in sing) != (ordmod(a, n) % 2 == 0)))
        print(f"    wrong variant 'iff ord_n({a}) even': disagrees on {wv} n (must be > 0)")
else:
    PMAX, NS = int(sys.argv[2]), int(sys.argv[3])
    def isprime(p): return p > 1 and all(p % q for q in range(2, int(p ** 0.5) + 1))
    def tmix(p, maps, NS, cap=400):
        rng = random.Random(p); starts = [0, 1, p - 1] + [rng.randrange(p) for _ in range(NS - 3)]
        D = np.zeros((len(starts), p)); D[np.arange(len(starts)), starts] = 1
        perms = [np.array([f(x) for x in range(p)]) for f in maps]; w = 1 / len(maps)
        for k in range(1, cap + 1):
            N = np.zeros_like(D)
            for pi in perms: N[:, pi] += w * D
            D = N
            if 0.5 * np.abs(D - 1 / p).sum(1).max() < 0.25: return k
        return None
    print(" p      log2p  t_mix(collatz)  t/log2p   [no shift]  [d=-1 twin]  [2x,2x+1]")
    for p in [p for p in range(11, PMAX + 1) if isprime(p)][::max(1, len([q for q in range(11, PMAX + 1) if isprime(q)]) // 25)]:
        i3 = pow(3, -1, p)
        tc = tmix(p, [lambda x: 2 * x % p, lambda x: (x - 1) * i3 % p], NS)
        tn = tmix(p, [lambda x: 2 * x % p, lambda x: x * i3 % p], NS, cap=200)
        tm = tmix(p, [lambda x: 2 * x % p, lambda x: (x + 1) * i3 % p], NS)
        tg = tmix(p, [lambda x: 2 * x % p, lambda x: (2 * x + 1) % p], NS)
        print(f"{p:6d} {math.log2(p):6.2f}  {tc!s:>8}  {tc / math.log2(p) if tc else float('nan'):8.2f}   {tn!s:>8}  {tm!s:>8}  {tg!s:>8}", flush=True)
