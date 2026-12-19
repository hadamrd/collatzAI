"""Check of the torsion lemma (outline 5b): if v3(g+1) >= s then Q_n(g) = (3 rho0)^n for n <= s,
rho0 = pi^2 + (1-pi)^2, pi = 1/(1+theta).  Law of Y mod 3^n by exact letter recursion (letters <= 60).
Wrong variant: at n = s+1 the identity must fail for some g with v3(g+1) = s exactly."""
import numpy as np
def Q(g, n, th, A=60):
    M = 3 ** n; h = pow(g, -1, M)
    law = np.zeros(M); law[0] = 1.0     # empty word: Y = 0; Y_{xu} = h^x (1 + 3 Y_u) mod 3^n, build n letters
    p = [(1 - th) * th ** (a - 1) for a in range(1, A + 1)]
    idx = np.arange(M)
    for _ in range(n):
        new = np.zeros(M)
        for a in range(1, A + 1):
            new += np.bincount((pow(h, a, M) * (1 + 3 * idx)) % M, weights=p[a - 1] * law, minlength=M)
        law = new
    return M * float(np.dot(law, law))
for th in (0.5, 0.6):
    pi = 1 / (1 + th); pred = 3 * (pi ** 2 + (1 - pi) ** 2)
    for s, g in ((3, 26), (4, 80), (4, 26 + 27)):
        sv = 0; x = g + 1
        while x % 3 == 0: x //= 3; sv += 1
        row = [(n, round(Q(g, n, th), 6), round(pred ** n, 6)) for n in range(1, sv + 2)]
        print(f"theta={th} g={g} v3(g+1)={sv}: (n, Q_n, (3rho0)^n) = {row}")
