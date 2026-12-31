"""e473: statement audit for BetHaar502 / BetDigitAE.
(1) Gr g0 N (pre N w) = g0 + 27*sum_{i<N} w_i 3^i is the residue mod 3^(N+3) of the 3-adic g = g0 + 27*sum_i w_i 3^i,
    lies in C(N+3, g0) = {g < 3^(N+3) : g % 27 = g0}, and v -> Gr is a bijection (Fin N -> Fin 3) -> C(N+3, g0)
    (so the uniform digit measure is Haar on the coset, level by level).  Wrong variant: base-2 digits are not onto.
(2) Gr_succ_mod: Gr(N+1) % 3^(N+3) = Gr(N).
(3) The cylinder mass 3^-k: the fraction of prefixes of length k fixing a given prefix of length j <= k is 3^-j.
Usage: python e473_haar502_audit.py"""
import itertools, random
random.seed(473)
ok = True
for g0 in (5, 14, 23):
    for N in range(0, 6):
        img = sorted(g0 + 27 * sum(v[i] * 3 ** i for i in range(N)) for v in itertools.product(range(3), repeat=N))
        C = [g for g in range(3 ** (N + 3)) if g % 27 == g0]
        ok &= img == C
        wrong = sorted(set(g0 + 27 * sum(v[i] * 2 ** i for i in range(N)) for v in itertools.product(range(3), repeat=N)))
        if N >= 2 and wrong == C: print("WRONG VARIANT PASSED", g0, N); ok = False
    for _ in range(200):
        w = [random.randrange(3) for _ in range(12)]; N = random.randrange(0, 11)
        G = lambda M: g0 + 27 * sum(w[i] * 3 ** i for i in range(M))
        ok &= G(N + 1) % 3 ** (N + 3) == G(N)
        ok &= G(11) % 3 ** (N + 3) == G(N)
print("parametrization/bijection/succ_mod:", "OK" if ok else "FAIL")
