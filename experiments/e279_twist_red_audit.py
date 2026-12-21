"""e279: statement audit for BetLayer.twist_red.
Lean (any g, n, c, y in N):  T^{(n+1)}_c(y) mod 3^n = T^{(n)}_c(y mod 3^n),  T^{(n)}_c(y) = (g^{2c}(3y+1) mod 3^{n+1}) // 3.
Exhaustive: g < 60 (all residues, incl. 3 | g), n <= 4, c <= 4, y < 3^{n+2} (beyond the level, as Lean allows).
WRONG variants (must FAIL): (i) reduce mod 3^{n+1} instead of 3^n; (ii) drop the outer reduction,
T^{(n+1)}_c(y) = T^{(n)}_c(y mod 3^n); (iii) T^{(n)}_{c+1}(y mod 3^n) on the right.
(Not a wrong variant: T^{(n)}_c(y) = T^{(n)}_c(y mod 3^n) is TRUE, T^{(n)} only sees y mod 3^n.)
Usage: python e279_twist_red_audit.py
"""
T = lambda g, n, c, y: pow(g, 2*c) * (3*y+1) % 3**(n+1) // 3
fails = checks = 0; w = [0, 0, 0]
for g in range(0, 60):
    for n in range(0, 5):
        for c in range(0, 5):
            for y in range(3**(n+2)):
                lhs = T(g, n+1, c, y) % 3**n; checks += 1
                fails += lhs != T(g, n, c, y % 3**n)
                w[0] += T(g, n+1, c, y) % 3**(n+1) != T(g, n, c, y % 3**n)
                w[1] += T(g, n+1, c, y) != T(g, n, c, y % 3**n)
                w[2] += lhs != T(g, n, c+1, y % 3**n)
print(f"checks={checks} failures={fails} (must be 0); wrong variants: {w} (all must be > 0)")
print("AUDIT", "PASSED" if fails == 0 and min(w) > 0 else "FAILED")
