"""e474: audit for BetLawZ3.toZModPow_Phi.  Phi_c(w) = sum_i 3^i c^{S_i}, S_i = w_0+...+w_i; mod 3^n it equals the
finite sum over i < n.  Check with exact integers: truncate the 3-adic series at i < M (M > n), reduce mod 3^n.
Wrong variant: S_i = w_0+...+w_{i-1} (off by one) must fail.  Usage: python e474_lawz3_audit.py"""
import random
random.seed(474)
bad = badw = 0
for _ in range(2000):
    n = random.randint(1, 8); M = n + random.randint(0, 6); N = 3 ** n
    c = random.randrange(1, 3 ** 9); w = [random.randint(0, 9) for _ in range(M)]
    S = [sum(w[:i + 1]) for i in range(M)]; Sw = [sum(w[:i]) for i in range(M)]
    full = sum(3 ** i * pow(c, S[i], 3 ** 12) for i in range(M)) % N
    fin = sum(3 ** i * pow(c % N, S[i], N) for i in range(n)) % N
    finw = sum(3 ** i * pow(c % N, Sw[i], N) for i in range(n)) % N
    bad += full != fin; badw += full != finw
print(f"toZModPow_Phi: fails {bad}/2000 | wrong variant (S off by one): {badw}/2000")
