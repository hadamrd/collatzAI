"""e246: audit of BetA10 (orders 13 item 1, step A10).
Lean statements checked on exact Fractions, theta = 3/5, P = Pgeo (P_0 = 0, P_a = (1-t) t^(a-1)), letters < K:
  mass_le      sum P <= 1
  S2_le        sum P^2 <= (1-t)/(1+t)
  w3_le_pairs  w3 (BetThmA def, T3b) <= sum_{a != b, a = b mod 6} P_a P_b
  pairs_le     that pair sum <= 2 r sum P^2, r = t^6/(1-t^6)
  rho bound    3 S2 + 9 w3 <= (1/4)(3 + 18 r) < 1
  thmA_three_fifths  avgQ(n) <= 310 (n = 1,2,3; avgQ via Qgm as in e245)
  S_le         S(n) <= 9^n, hence avgQ(1) <= 9, avgQ(2) <= 27.
Wrong variants (must fail somewhere):
  W1: pair sum restricted to a = b mod 12 (claims w3 <= that)  -> must fail
  W2: the same crude rho bound at theta = 0.55, 0.8, 0.5            -> bound must NOT give rho < 1"""
from fractions import Fraction as Fr
from itertools import product
import sys
sys.path.insert(0, '.')

def T3b(a, u, b, v):
    if a % 2 != b % 2 or (a - b) % 3 or (a + u) % 2 != (b + v) % 2: return False
    return ((-1) ** a * ((a - b) // 3) + (-1) ** (a + u) * ((a + u) - (b + v))) % 3 == 0

def w3(P, K):
    return sum(P[a] * P[u] * P[b] * P[v] for a in range(K) for b in range(K) if a != b
               for u in range(K) for v in range(K) if T3b(a, u, b, v))

def pairs(P, K, mod=6):
    return sum(P[a] * P[b] for a in range(K) for b in range(K) if a != b and a % mod == b % mod)

def pgeo(t, K):
    return [Fr(0) if a == 0 else (1 - t) * t ** (a - 1) for a in range(K)]

def make_syrg(g, K, P, cache):
    def syrg(n, x):
        key = (n, x)
        if key in cache: return cache[key]
        if n == 0: r = Fr(1) if x == 0 else Fr(0)
        else:
            M = 3 ** n; r = Fr(0)
            for a in range(K):
                y = pow(g, a) * x % M
                if y % 3 == 1: r += P[a] * syrg(n - 1, y // 3)
        cache[key] = r; return r
    return syrg

def avgQ(P, K, n):
    M = 3 ** n; tot = Fr(0)
    for g in range(M):
        if g % 3 == 2:
            s = make_syrg(g, K, P, {})
            tot += M * sum(s(n, x) ** 2 for x in range(M))
    return tot / 3 ** (n - 1)

t = Fr(3, 5); r = t ** 6 / (1 - t ** 6)
assert r == Fr(729, 14896)
bound = Fr(1, 4) * (3 + 18 * r)
print(f"rho bound (1/4)(3+18r) = {float(bound):.6f}  < 1: {bound < 1};  9/(1-bound) = {float(9/(1-bound)):.2f} <= 310: {9/(1-bound) <= 310}")
bad = 0; w1 = 0; tested = 0
for K in range(1, 16):
    P = pgeo(t, K)
    m, s2, W, pr = sum(P), sum(p * p for p in P), w3(P, K), pairs(P, K)
    rho = 3 * s2 + 9 * W
    ok = (m <= 1 and s2 <= (1 - t) / (1 + t) and W <= pr and pr <= 2 * r * s2 and rho <= bound and bound < 1)
    bad += not ok; tested += 1
    if W > pairs(P, K, 12): w1 += 1
    if K in (4, 8, 12, 15):
        print(f"K={K:2d} mass={float(m):.5f} S2={float(s2):.5f} w3={float(W):.6f} pairs6={float(pr):.6f} "
              f"2rS2={float(2*r*s2):.6f} rho={float(rho):.5f}")
print(f"A10 chain (K=1..15): tested {tested}, BAD {bad}")
print(f"W1 (mod 12 pairs): w3 > pairs12 in {w1}/{tested}  (must be > 0)")
def crude(t):
    rr = t ** 6 / (1 - t ** 6); return (1 - t) / (1 + t) * (3 + 18 * rr)
for tw in (Fr(11, 20), Fr(4, 5), Fr(1, 2)):
    print(f"W2 (theta={float(tw)}): crude bound = {float(crude(tw)):.4f}  gives rho<1: {crude(tw) < 1}  (must be False)")
ok = [k for k in range(1, 1000) if crude(Fr(k, 1000)) < 1]
print(f"crude bound < 1 exactly for theta in [{ok[0]/1000}, {ok[-1]/1000}] (grid 1/1000, contiguous: {ok == list(range(ok[0], ok[-1]+1))})")
# avgQ checks
badq = 0
for K in (2, 3, 4):
    P = pgeo(t, K)
    for n in (1, 2, 3):
        q = avgQ(P, K, n)
        cap = {1: 9, 2: 27}.get(n, 310)
        badq += not (q <= cap and q <= 310)
        print(f"  K={K} n={n} avgQ={float(q):.4f} (cap {cap})")
print(f"avgQ caps: BAD {badq}")
