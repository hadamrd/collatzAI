"""e344: statement audit for lean/BetPlancherel.lean (autocorr_plancherel, C_plancherel).

(1) EXACT: the discrete log iota(y) = log_4(1+3y) mod 3^{n+1} (an element of Z/3^n) is a bijection [0,3^n) -> Z/3^n and
    conjugates the twist T_c(y) = g^{2c}(3y+1) mod 3^{n+1} // 3 (BetTwist.twist) to the shift by c*s, s = log_4(g^2):
    the hypotheses hinj, hsurj, htw of C_plancherel hold (g = 2, 5, 8, 26, 80; n <= 6; c <= 5).
    WRONG variant: s + 1 in place of s must fail htw.
(2) NUMERIC (mpmath, 40 digits): C_n(c) = sum_y syrg_n(y) syrg_n(T_c y) (syrg exact in fractions, as BetDefs) equals
    N^{-1} sum_k Fk(k) Fk(-k) e(k c s / N), with Fk(k) = sum_j e(-jk/N) kappa(j), kappa(iota y) = syrg_n(y).
    WRONG variants: (a) no N^{-1}; (b) Fk(k)^2 in place of Fk(k) Fk(-k); (c) e(k (c s + 1)/N).  Each must fail.
Usage: python e344_plancherel_audit.py
"""
from fractions import Fraction as F
import mpmath as mp
mp.mp.dps = 40


def dlog4(x, n):  # log_4 of x = 1 mod 3 in (Z/3^{n+1})^*, returned in Z/3^n
    M = 3 ** (n + 1); tab = {}; p = 1
    for j in range(3 ** n):
        tab[p] = j; p = p * 4 % M
    return tab[x % M]


def syrg(g, L, P, n):
    tab = {0: F(1)}
    for m in range(n):
        M = 3 ** (m + 1); cur = {}
        for x in range(M):
            s = sum((P(a) * tab.get(pow(g, a, M) * x % M // 3, F(0)) for a in range(L) if pow(g, a, M) * x % M % 3 == 1), F(0))
            if s: cur[x] = s
        tab = cur
    return tab


def twist(g, n, c, y):
    return pow(g, 2 * c) * (3 * y + 1) % 3 ** (n + 1) // 3


fails = 0; checks = 0
for g in [2, 5, 8, 26, 80]:
    for n in range(1, 7):
        N = 3 ** n; M = 3 ** (n + 1)
        logs = {}; p = 1
        for j in range(N):
            logs[p] = j; p = p * 4 % M
        iota = [logs[(1 + 3 * y) % M] for y in range(N)]
        checks += 1; fails += (sorted(iota) != list(range(N)))
        s = logs[g * g % M]
        for c in range(6):
            good = all(twist(g, n, c, y) < N and iota[twist(g, n, c, y)] == (iota[y] + c * s) % N for y in range(N))
            bad = all(iota[twist(g, n, c, y)] == (iota[y] + c * (s + 1)) % N for y in range(N))
            checks += 2; fails += (not good) + (bad and c % N != 0)  # wrong variant is vacuous when c = 0 mod N
print(f"(1) exact transport hypotheses: {checks} checks, {fails} failures")
f1 = fails
th = F(1, 2); L = 10; P = lambda a: F(0) if a == 0 else (1 - th) * th ** (a - 1)
worst = mp.mpf(0); wrong = [mp.mpf('inf')] * 3
for g in [2, 5, 26]:
    for n in range(1, 5):
        N = 3 ** n; M = 3 ** (n + 1)
        logs = {}; p = 1
        for j in range(N):
            logs[p] = j; p = p * 4 % M
        sy = syrg(g, L, P, n)
        kap = [mp.mpf(0)] * N
        for y in range(N):
            kap[logs[(1 + 3 * y) % M]] = mp.mpf(sy.get(y, F(0)).numerator) / sy.get(y, F(0)).denominator if y in sy else mp.mpf(0)
        e = lambda t: mp.exp(2j * mp.pi * t / N)
        Fk = [mp.fsum(e(-j * k) * kap[j] for j in range(N)) for k in range(N)]
        s = logs[g * g % M]
        for c in range(4):
            C = sum((sy.get(y, F(0)) * sy.get(twist(g, n, c, y), F(0)) for y in range(N)), F(0))
            Cm = mp.mpf(C.numerator) / C.denominator
            rhs = mp.fsum(Fk[k] * Fk[(-k) % N] * e(k * c * s) for k in range(N)) / N
            worst = max(worst, abs(rhs - Cm))
            w = [abs(rhs * N - Cm), abs(mp.fsum(Fk[k] ** 2 * e(k * c * s) for k in range(N)) / N - Cm),
                 abs(mp.fsum(Fk[k] * Fk[(-k) % N] * e(k * (c * s + 1)) for k in range(N)) / N - Cm)]
            if n >= 2:
                wrong = [min(a, b) for a, b in zip(wrong, w)]
print(f"(2) Plancherel: max |RHS - C_n(c)| = {mp.nstr(worst, 3)} over g in {{2,5,26}}, n <= 4, c <= 3")
print(f"    wrong variants (min error over n >= 2, must be >> 0): no 1/N {mp.nstr(wrong[0], 3)}; F^2 {mp.nstr(wrong[1], 3)}; shifted phase {mp.nstr(wrong[2], 3)}")
fails = f1 + (worst > mp.mpf('1e-30')) + sum(x < mp.mpf('1e-6') for x in wrong)
print("FAILURES", fails)
