"""Exp 71b: validate DiagL2.lean.
(1) diag_domination on random instances (random validity sets, bijective branch maps, nonnegative D, w).
(2) hbij for Collatz: for n <= 9 and a <= 30, x -> (2^a x - 1)/3 mod 3^(n-1) is a bijection from the valid units
    {x mod 3^n : 3 | 2^a x - 1} onto Z/3^(n-1).
(3) diag_factor numerically vs Exp 71 (diag/S_{n-1} = A exactly)."""
import random

random.seed(71)
bad = 0
for _ in range(3000):
    ny = random.randint(1, 8); nb = random.randint(1, 5); k = random.randint(1, 3)
    xs = list(range(ny * k))
    D = [random.random() * random.choice((0, 1, 5)) for _ in range(ny)]
    w = [random.random() for _ in range(nb)]
    valid = {}; f = {}
    for b in range(nb):                       # validity set of size ny, bijection onto range(ny)
        vs = random.sample(xs, ny); perm = random.sample(range(ny), ny)
        for x, y in zip(vs, perm):
            valid[(b, x)] = True; f[(b, x)] = y
    lhs = sum(wb ** 2 for wb in w) * sum(d ** 2 for d in D)
    rhs = sum(sum(w[b] * D[f[(b, x)]] for b in range(nb) if (b, x) in valid) ** 2 for x in xs)
    bad += lhs > rhs + 1e-9
print("(1) diag_domination violations:", bad, "of 3000")

bad = 0
for n in range(2, 10):
    N = 3 ** n; M = N // 3
    for a in range(1, 31):
        imgs = [((pow(2, a, 3 * N) * x - 1) // 3) % M for x in range(N) if x % 3 and (pow(2, a, 3) * x - 1) % 3 == 0]
        bad += sorted(imgs) != list(range(M))
print("(2) Collatz branch maps failing bijectivity:", bad, "of", 8 * 30)

for th in (0.4, 0.45, 0.5, 0.55, 0.6):
    c = th / (3 * (1 - th)); A = (1 / 3) * (th ** 2 / (1 - th ** 2)) / c ** 2
    print(f"(3) theta={th}: diag factor {A:.4f} vs 3(1-t)/(1+t) = {3 * (1 - th) / (1 + th):.4f}")
