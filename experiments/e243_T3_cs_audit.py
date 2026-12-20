"""e243: exact audit of BetCS (orders 13 item 1, A7).
T3_block_le: sum_{tau,tau'} wt wt [3^{n+2} | D(a u tau, b v tau')(h)] <= QH(n,h)/3^n, for P >= 0, h = 2 mod 3.
cs_affine: sum p_i p_j [3^n | c + alpha Y_i - beta Y_j] <= sum p_i p_j [3^n | Y_i - Y_j] for alpha, beta units mod 3.
Wrong variants (must fail): (W1) factor 3 instead of 9, i.e. LHS <= QH/3^{n+1}; (W2) cs_affine with alpha = 3 (not a unit)."""
from fractions import Fraction as Fr
from itertools import product
import random
random.seed(243)
def E(w):
    s, out = 0, []
    for x in w: s += x; out.append(s)
    return out
def Y(w, h): return sum(3**i * h**e for i, e in enumerate(E(w)))
def wt(P, w):
    r = Fr(1)
    for x in w: r *= P[x]
    return r
def QH(P, K, n, h):
    W = list(product(range(K), repeat=n))
    return 3**n * sum(wt(P, w)*wt(P, v) for w in W for v in W if (Y(w, h) - Y(v, h)) % 3**n == 0)
bad = tested = w1 = 0
for _ in range(150):
    K = random.choice([2, 3, 4]); n = random.choice([1, 2, 3])
    P = [Fr(random.randint(0, 4), random.randint(1, 5)) for _ in range(K)]
    a, u, b, v = (random.randrange(K) for _ in range(4))
    h = random.randrange(2, 300, 3)
    W = list(product(range(K), repeat=n))
    lhs = sum(wt(P, t)*wt(P, s) for t in W for s in W
              if (Y((a, u)+t, h) - Y((b, v)+s, h)) % 3**(n+2) == 0)
    q = QH(P, K, n, h)
    tested += 1; bad += lhs > q / 3**n
    w1 += lhs > q / 3**(n+1)
print(f"T3_block_le: tested {tested}, BAD {bad}; W1 (factor 3) violated in {w1}/{tested}")
bad2 = t2 = w2 = 0
for _ in range(400):
    m = random.randint(5, 12); n = random.randint(1, 3); N = 3**n
    p = [Fr(random.randint(-3, 4), random.randint(1, 4)) for _ in range(m)]  # arbitrary real weights
    Yv = [random.randint(-50, 50) for _ in range(m)]
    c = random.randint(-30, 30)
    al = random.choice([x for x in range(-20, 21) if x % 3]); be = random.choice([x for x in range(-20, 21) if x % 3])
    L = sum(p[i]*p[j] for i in range(m) for j in range(m) if (c + al*Yv[i] - be*Yv[j]) % N == 0)
    R = sum(p[i]*p[j] for i in range(m) for j in range(m) if (Yv[i] - Yv[j]) % N == 0)
    t2 += 1; bad2 += L > R
    L3 = sum(p[i]*p[j] for i in range(m) for j in range(m) if (c + 3*Yv[i] - be*Yv[j]) % N == 0)
    w2 += L3 > R
print(f"cs_affine (signed weights): tested {t2}, BAD {bad2}; W2 (alpha = 3) violated in {w2}/{t2}")
