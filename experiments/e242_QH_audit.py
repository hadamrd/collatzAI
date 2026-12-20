"""e242: exact audit of BetAvg.QH_succ (orders 13 item 1, A8 part 1).
QH(n,h) = 3^n sum_{w,w'} wt w wt w' [3^n | D_{w,w'}(h)], words over letters 0..K-1, D = sum 3^i (h^{E_i} - h^{F_i}).
Claim (h = 2 mod 3): QH(n+1) = 3 (sum P^2) QH(n) + XH(n), XH = 3^{n+1} sum_{a != b} sum_{w,w'} P_a wt w P_b wt w' col.
Wrong variant: h = 0 mod 3 (h not a unit) must break the identity."""
from fractions import Fraction as Fr
from itertools import product
import random
random.seed(242)

def E(w):
    s, out = 0, []
    for x in w: s += x; out.append(s)
    return out
def D(w, v, h): return sum(3**i * (h**e - h**f) for i, (e, f) in enumerate(zip(E(w), E(v))))
def wt(P, w):
    r = Fr(1)
    for x in w: r *= P[x]
    return r
def QH(P, K, n, h):
    W = list(product(range(K), repeat=n))
    return 3**n * sum(wt(P, w) * wt(P, v) for w in W for v in W if D(w, v, h) % 3**n == 0)
def XH(P, K, n, h):
    W = list(product(range(K), repeat=n))
    return 3**(n+1) * sum(P[a]*wt(P, w)*P[b]*wt(P, v) for a in range(K) for b in range(K) if a != b
                          for w in W for v in W if D((a,)+w, (b,)+v, h) % 3**(n+1) == 0)
bad = tested = 0; wrong_fail = 0; wrong_tested = 0
for _ in range(60):
    K = random.choice([2, 3, 4]); n = random.choice([0, 1, 2])
    P = [Fr(random.randint(0, 5), random.randint(1, 6)) for _ in range(K)]
    for h in (random.randrange(2, 200, 3), -random.randrange(1, 100, 3)):
        assert h % 3 == 2
        lhs = QH(P, K, n+1, h); rhs = 3*sum(p*p for p in P)*QH(P, K, n, h) + XH(P, K, n, h)
        tested += 1; bad += lhs != rhs
    h0 = 3 * random.randint(1, 30)
    if n >= 1:
        wrong_tested += 1
        wrong_fail += QH(P, K, n+1, h0) != 3*sum(p*p for p in P)*QH(P, K, n, h0) + XH(P, K, n, h0)
print(f"QH_succ: tested {tested}, BAD {bad}")
print(f"wrong variant h = 0 mod 3: identity fails in {wrong_fail}/{wrong_tested}")
