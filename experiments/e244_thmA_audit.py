"""e244: audit of BetThmA (orders 13 item 1: Theorem A, finite averaged form, LEAN).

Transcribed from the Lean definitions:
  words w : Fin n -> Fin K (letters 0..K-1), Ew = partial sums, Yh = sum 3^i h^{Ew i},
  QH(n,h) = 3^n sum_{w,w'} wt wt [3^n | Yh(w) - Yh(w')],
  S(n) = sum_{0<=x<3^n, x%3==2} QH(n,x),
  T3b(a,u,b,v) = a%2==b%2 and 3|(a-b) and (a+u)%2==(b+v)%2 and 3 | (-1)^a (a-b)/3 + (-1)^(a+u) ((a+u)-(b+v)),
  w3 = sum_{a != b, T3b} P_a P_u P_b P_v.
Checks:
 (1) S_rec: S(n+2) <= 9 sum P^2 S(n+1) + 81 w3 S(n) + 3^(n+3), exact Fractions, small K, n = 1, 2.
 (2) Wrong variants (should fail somewhere): W1 drop the constant (3^(n+3) -> 0); W2 drop the T3 term and
     shrink the constant to 3^(n+2) (i.e. claim <= 1 root per non-T3 pair and no charge).
 (3) Lean w3 = paper T3 weight: 9 w3 at theta = 1/2 (geometric P_a = (1-t) t^(a-1), a >= 1, P_0 = 0) vs
     f_2 = 0.010084 (e222/e224/e241); rho(theta) = 3 sum P^2 + 9 w3 crosses 1 at theta* = 0.503973.
"""
from fractions import Fraction as Fr
from itertools import product
import random
random.seed(244)

def Ew(w):
    s, out = 0, []
    for x in w: s += x; out.append(s)
    return out

def Yh(w, h, M):
    return sum(pow(3, i) * pow(h, e, M) for i, e in enumerate(Ew(w))) % M

def wt(P, w):
    r = Fr(1)
    for x in w: r *= P[x]
    return r

def S(P, K, n):
    M = 3 ** n
    W = list(product(range(K), repeat=n))
    tot = Fr(0)
    for x in range(M):
        if x % 3 != 2: continue
        ys = {}
        for w in W:
            y = Yh(w, x, M)
            ys[y] = ys.get(y, 0) + wt(P, w)
        tot += M * sum(v * v for v in ys.values())   # QH = 3^n sum_y mu(y)^2 (= pair sum)
    return tot

def T3b(a, u, b, v):
    if a % 2 != b % 2 or (a - b) % 3 or (a + u) % 2 != (b + v) % 2: return False
    return ((-1) ** a * ((a - b) // 3) + (-1) ** (a + u) * ((a + u) - (b + v))) % 3 == 0

def w3(P, K):
    return sum(P[a] * P[u] * P[b] * P[v] for a in range(K) for b in range(K) if a != b
               for u in range(K) for v in range(K) if T3b(a, u, b, v))

bad = tested = w1 = w2 = 0
for trial in range(12):
    K = random.choice([2, 3, 4])
    raw = [random.randint(0, 4) for _ in range(K)]
    tot = sum(raw) or 1
    P = [Fr(r, tot + random.randint(0, 2)) for r in raw]       # sum P <= 1
    sp2 = sum(p * p for p in P); W3 = w3(P, K)
    Sv = {n: S(P, K, n) for n in range(1, 5)}
    for n in (1, 2):
        rhs = 9 * sp2 * Sv[n + 1] + 81 * W3 * Sv[n] + 3 ** (n + 3)
        tested += 1; bad += Sv[n + 2] > rhs
        w1 += Sv[n + 2] > 9 * sp2 * Sv[n + 1] + 81 * W3 * Sv[n]
        w2 += Sv[n + 2] > 9 * sp2 * Sv[n + 1] + 3 ** (n + 2) * sum(P) ** 4
print(f"(1) S_rec: tested {tested}, BAD {bad}")
print(f"(2) W1 (no constant) violated {w1}/{tested}; W2 (no T3 charge, 1 root/pair) violated {w2}/{tested}")

def geo(t, K):
    return [0.0] + [(1 - t) * t ** (a - 1) for a in range(1, K)]

def w3f(P, K):
    tot = 0.0
    for a in range(1, K):
        for b in range(1, K):
            if a == b or (a - b) % 6: continue
            for u in range(1, K):
                for v in range(1, K):
                    if T3b(a, u, b, v): tot += P[a] * P[u] * P[b] * P[v]
    return tot

K = 40
P = geo(0.5, K)
print(f"(3) 9*w3 at theta=1/2 (letters < {K}): {9 * w3f(P, K):.6f}   target f_2 = 0.010084")
def rho(t):
    P = geo(t, K); return 3 * sum(p * p for p in P) + 9 * w3f(P, K)
lo, hi = 0.50, 0.51
for _ in range(30):
    mid = (lo + hi) / 2
    if rho(mid) < 1: hi = mid
    else: lo = mid
print(f"    rho(theta) = 1 at theta = {hi:.6f}   target theta* = 0.503973")
