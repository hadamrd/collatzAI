"""e481: audit for BetCEAff.ce_log_affine.  In Z/3^n, W(g) = 1 + 3 sum_{i<n} 3^i g^{-(a_0+..+a_i)}, Z = sum 3^i S_i g^{-S_i}.
Claim (n <= 2h): with 4^{3^h} = 1 + 3^{h+1} u, v u = 1 mod 3^{n-h-1}, e0 = dlog_4 W(g), y = -t Z W(g)^{-1} mod 3^n:
4^{e0 + 3^h v y} = W(g(1+3^h t)) mod 3^n.  Exact integers; random g, t, letters.
Wrong variants: n = 2h+1 (paper boundary, excluded here) and n = 2h+2 must fail somewhere.
Usage: python e481_ce_affine_audit.py"""
import random
random.seed(481)
def dlog4(w, n):
    N = 3 ** n; x = 1
    for e in range(2 * 3 ** (n - 1)):
        if x == w % N: return e
        x = x * 4 % N
    return None
def check(n, h, trials=300):
    N = 3 ** n; bad = 0
    u = ((pow(4, 3 ** h, 3 ** (n + h + 2)) - 1) // 3 ** (h + 1)) % 3 ** n
    M = 3 ** max(n - h - 1, 0); v = pow(u, -1, M) if M > 1 else 1
    for _ in range(trials):
        g = random.choice([x for x in range(2, 3 ** 6) if x % 3]); t = random.randrange(3 ** 6)
        a = [random.randint(1, 9) for _ in range(n)]
        def WZ(gg):
            ci = pow(gg, -1, N); S = 0; Y = 0; Z = 0
            for i in range(n):
                S += a[i]; Y += 3 ** i * pow(ci, S, N); Z += 3 ** i * S * pow(ci, S, N)
            return (1 + 3 * Y) % N, Z % N
        W0, Z0 = WZ(g); Wt, _ = WZ(g * (1 + 3 ** h * t))
        y = (-t * Z0 * pow(W0, -1, N)) % N
        e0 = dlog4(W0, n)
        bad += pow(4, e0 + 3 ** h * v * y, N) != Wt
    return bad
for (n, h) in [(2, 1), (3, 2), (4, 2), (5, 3), (6, 3), (7, 4), (8, 4)]:
    print(f"n={n} h={h} (n <= 2h): fails {check(n, h)}/300")
for (n, h) in [(3, 1), (5, 2), (7, 3), (4, 1), (6, 2)]:
    print(f"wrong variant n={n} h={h} (n = 2h+{n - 2*h}): fails {check(n, h)}/300")
