"""Brute-force audit of the depth-r classification lemma (DQ_r) behind Theorem A_r (orders (8) 1c).

Claim, for a pair of words w=(a,u...), w'=(b,v...) with a != b, a = b mod 2, and a coset B = {g = g0 mod 3^(r-1)}
of the minus half, using only the r-blocks and B (signatures from e222):
  (i)  if the depth-r quotient q has valuation k < r, the pair collides at level m for at most 3^k residues g mod 3^m in B;
  (ii) if q = 0 mod 3^r, then "collide at level min(m, 2r-1)" is constant on B (so a pair that is not aligned never
       collides at level >= r, and a charged pair collides at level 2r-1 for every g in B).
We test on random full words of length m with letters <= LMAX, all g in B mod 3^m.
Usage: python e223_depthr_classify_check.py r m npairs seed
"""
import sys, random
sys.path.insert(0, '.')
from e222_thmA_depth import log1p_3adic

def Y(word, g, M):
    gi = pow(g, -1, M); s = 0; T = 0
    for i, x in enumerate(word):
        T += x; s = (s + 3 ** i * pow(gi, T, M)) % M
    return s

def sig(a, u, g0, r):
    N = 2 * r + 4; MOD = 3 ** (N + 40); M = 3 ** N; R = 3 ** r; Q = 3 ** (r - 1)
    out = []
    for g in (g0, g0 * (1 + 3 ** (r - 1))):
        gi = pow(g, -1, MOD); z = log1p_3adic((-g) % MOD - 1, N)
        y = 0; T = 0
        for i, x in enumerate(u):
            T += x; y = (y + 3 ** i * pow(gi, T, MOD)) % MOD
        out.append((z, log1p_3adic(3 * y % MOD, N)))
    (z0, L0), (z1, L1) = out
    s0 = (-a * z0 + L0) % R
    dd = (-a * (z1 - z0) + (L1 - L0)) % M
    assert dd % Q == 0
    return s0, (dd // Q) % R

def vp(x, cap):
    if x == 0: return cap
    v = 0
    while x % 3 == 0: x //= 3; v += 1
    return v

def main():
    r, m, npairs, seed = map(int, sys.argv[1:5])
    rng = random.Random(seed); LMAX = 12; M = 3 ** m
    reps = [g for g in range(3 ** (r - 1)) if g % 3 == 2]
    bad = 0; stats = {}; wrongfail = [0]
    for _ in range(npairs):
        g0 = rng.choice(reps)
        # bias toward near-collisions: share a random prefix of the tails, small |d| with 6 | d often
        a = rng.randint(1, LMAX)
        d = rng.choice([2, 4, 6, 6, 12, 18, 18, 54, -6, -12, -18, 6 * rng.randint(1, 4)])
        b = a + d
        if b < 1: continue
        u = [rng.randint(1, LMAX) for _ in range(m)]
        v = list(u) if rng.random() < 0.5 else [rng.randint(1, LMAX) for _ in range(m)]
        for j in range(m):
            if rng.random() < 0.35: v[j] = u[j] + rng.choice([0, 2, -2, 6, -6]) if u[j] > 6 else u[j]
        v = [max(1, x) for x in v]
        sw, sw2 = sig(a, u[:r - 1], g0, r), sig(b, v[:r - 1], g0, r)
        q = (sw[1] - sw2[1]) % 3 ** r
        k = vp(q, r)
        aligned = (sw[0] == sw2[0])
        w = [a] + u[:m - 1]; w2 = [b] + v[:m - 1]
        gs = [g for g in range(g0, M, 3 ** (r - 1)) if g % 3 == 2]
        lev = [vp((Y(w, g, M) - Y(w2, g, M)) % M, m) for g in gs]
        if k < r:
            cnt = sum(1 for L in lev if L >= m)
            ok = cnt <= 3 ** k
            if k >= 1 and cnt > 3 ** (k - 1): wrongfail[0] += 1
            key = ('sim', k)
        else:
            top = min(m, 2 * r - 1)
            flags = set(L >= top for L in lev)
            ok = len(flags) == 1 and (aligned or flags == {False}) and (not aligned or min(lev) >= r)
            key = ('charged' if aligned else 'flat-unaligned',)
        stats[key] = stats.get(key, 0) + 1
        if not ok:
            bad += 1
            if bad <= 5: print('VIOLATION', key, a, b, u[:r], v[:r], g0, sorted(set(lev)))
    print(f"r={r} m={m} pairs tested={sum(stats.values())} classes={stats} BAD={bad}  wrong-variant (count <= 3^(k-1)) violated by {wrongfail[0]} pairs (must be > 0)")

main()
