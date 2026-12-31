"""e477: audit for BetSingM1.  D_n = {sum_{i<n} 3^i (+-1)} mod 3^n has exactly 2^n elements (n <= 10), and the
support of Y_{-1} mod 3^n (exact words, letters 1..2n) equals D_n.  Wrong variant: for x = 2 (not -1) the support of
Y_x mod 3^n is NOT inside a 2^n-set (it has > 2^n residues for n >= 2), so the singularity is specific to -1.
Usage: python e477_m1_singular_audit.py"""
import itertools
for n in range(1, 11):
    N = 3 ** n
    D = {sum(3 ** i * e for i, e in enumerate(es)) % N for es in itertools.product((1, -1), repeat=n)}
    assert len(D) == 2 ** n
    if n <= 6:
        def supp(x):
            c = pow(x, -1, N); S = set()
            for w in itertools.product(range(1, 2 * n + 1), repeat=n):
                s, t = 0, 0
                for i, a in enumerate(w):
                    t += a; s += 3 ** i * pow(c, t, N)
                S.add(s % N)
            return S
        Sm1 = supp(N - 1); S2 = supp(2)
        print(f"n={n}: |D|={len(D)}=2^n, supp(Y_-1)==D: {Sm1 == D} | wrong variant x=2: |supp|={len(S2)} > 2^n: {len(S2) > 2 ** n}")
    else:
        print(f"n={n}: |D|={len(D)}=2^n")
