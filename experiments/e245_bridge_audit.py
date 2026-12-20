"""e245: audit of BetBridge / BetThmAg (orders 13 item 1).
avgQ(n) = (sum_{g<3^n, g%3==2} Qgm(g,n)) / 3^(n-1), with Qgm = 3^n sum_{x<3^n} syrg(g,n,x)^2 and syrg the BetDefs
recursion (transcribed): syrg 0 x = [x=0]; syrg (n+1) x = sum_{a<K, (g^a x mod 3^(n+1)) % 3 == 1} P_a syrg n ((g^a x mod 3^(n+1))/3).
Claim (sum_Qgm_eq): avgQ(n) = S(n)/3^(n-1), S(n) = sum_{h<3^n, h%3==2} QH(n,h) (h-pair sum, BetAvg.QH).
Pointwise (Qgm_eq_QH): Qgm(g,n) = QH(n, h) for h g = 1 mod 3^n.
Wrong variant: averaging over the plus half (g % 3 == 1) differs from S(n) in general."""
from fractions import Fraction as Fr
from itertools import product
from functools import lru_cache
import random
random.seed(245)

def make_syrg(g, K, P):
    @lru_cache(maxsize=None)
    def syrg(n, x):
        if n == 0: return Fr(1) if x == 0 else Fr(0)
        M = 3 ** n; tot = Fr(0)
        for a in range(K):
            y = pow(g, a) * x % M
            if y % 3 == 1: tot += P[a] * syrg(n - 1, y // 3)
        return tot
    return syrg

def Qgm(g, K, P, n):
    s = make_syrg(g, K, P)
    return 3 ** n * sum(s(n, x) ** 2 for x in range(3 ** n))

def QH(K, P, n, h):
    M = 3 ** n; ys = {}
    for w in product(range(K), repeat=n):
        e, y, wt = 0, 0, Fr(1)
        for i, a in enumerate(w):
            e += a; y += 3 ** i * pow(h, e, M); wt *= P[a]
        y %= M; ys[y] = ys.get(y, 0) + wt
    return M * sum(v * v for v in ys.values())

bad_pt = bad_avg = tested = wrong = 0
for _ in range(10):
    K = random.choice([2, 3, 4])
    P = [Fr(random.randint(0, 4), random.randint(1, 5)) for _ in range(K)]
    for n in (1, 2, 3):
        M = 3 ** n
        sg = sum(Qgm(g, K, P, n) for g in range(M) if g % 3 == 2)
        sh = sum(QH(K, P, n, h) for h in range(M) if h % 3 == 2)
        tested += 1; bad_avg += sg != sh
        for g in range(M):
            if g % 3 == 2:
                h = pow(g, -1, M); bad_pt += Qgm(g, K, P, n) != QH(K, P, n, h)
        splus = sum(Qgm(g, K, P, n) for g in range(M) if g % 3 == 1)
        wrong += splus != sh
print(f"sum_Qgm_eq: tested {tested}, BAD {bad_avg}; pointwise Qgm_eq_QH BAD {bad_pt}")
print(f"wrong variant (plus half): differs in {wrong}/{tested}")
