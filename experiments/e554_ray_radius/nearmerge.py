"""Near-merges on the rays pi/6 and 5pi/6: explicit word pairs whose difference polynomial has a root within a tiny
angle of the ray and of modulus well below the letter-scaling bound (3/4)^(1/6) = 0.95318.
Exponent sets come from the float branch and bound (bnb.py leaves)."""
import mpmath as mp
mp.mp.dps = 60
def words_from(Gu, Gv, d):
    """G-exponent sets (relative) and shift d -> words u, v of equal length and total, last letters 1 and 1+d."""
    assert len(Gu) == len(Gv)
    n = [0, 1] + [1 + r for r in Gu]; m = [0, 1 + d] + [1 + d + r for r in Gv]
    T = max(n[-1], m[-1]) + 1
    def letters(ex):   # ex[k] = T - S_{L-k}; letters from the end a_{L-k} = ex[k+1] - ex[k], a_1 = T - ex[-1]
        back = [ex[k + 1] - ex[k] for k in range(len(ex) - 1)]
        return tuple([T - ex[-1]] + back[::-1])
    u, v = letters(n), letters(m)
    assert len(u) == len(v) and sum(u) == sum(v) == T and u[-1] != v[-1] and min(u + v) >= 1
    return u, v
def D_coeffs(u, v):
    T = sum(u); c = [0] * (T + 1)
    S = 0
    for i, a in enumerate(u): S += a; c[T - S] += 3 ** i
    S = 0
    for i, a in enumerate(v): S += a; c[T - S] -= 3 ** i
    return c          # c[k] = coefficient of x^k
def newton_root(c, z0):
    f = lambda z: sum(ck * z ** k for k, ck in enumerate(c))
    fp = lambda z: sum(k * ck * z ** (k - 1) for k, ck in enumerate(c) if k)
    z = mp.mpc(z0)
    for _ in range(100):
        z = z - f(z) / fp(z)
    return z, abs(f(z))
cases = [
    ("5pi/6", 5, 6, 0.905, 5, (1, 6, 8, 12, 13, 14, 15, 21, 22, 23, 27, 28, 30),
     (2, 4, 9, 11, 15, 16, 18, 19, 20, 24, 25, 26, 28)),
    ("pi/6", 1, 6, 0.92, 1, (4, 5, 13, 14, 23, 28, 29, 100, 101, 102), (8, 9, 10, 17, 18, 21, 24, 25, 29, 30)),
]
for name, p, q, R, d, Gu, Gv in cases:
    u, v = words_from(Gu, Gv, d)
    c = D_coeffs(u, v)
    z, res = newton_root(c, R * mp.expjpi(mp.mpf(p) / q))
    print(f"{name}: u = {u}\n       v = {v}\n   (L = {len(u)}, T = {sum(u)}); root z with |z| = {mp.nstr(abs(z), 10)},"
          f" arg z - {name} = {mp.nstr(mp.arg(z) - mp.pi * p / q, 3)}, |D(z)| = {mp.nstr(res, 3)}")
