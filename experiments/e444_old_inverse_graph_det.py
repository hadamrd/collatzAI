"""e444: audit of an old note ("Theorem XI", inverse graph determinant mod n). Exact integer determinants (Bareiss) for gcd(n,6)=1, n<=300, against det = (2/n) * prod over cycles of U(x)=(x-1)/6 of (1-(-1)^len). Wrong variant: change the residue representative used for the i = 1 mod 3 test. See paper/old_notes_audit.md. (sympy not needed: Bareiss and Jacobi are defined in the runner of 2026-12-29.)"""
from sympy import Matrix, jacobi_symbol
from math import gcd
def A(n, rep=lambda i: i):
    M = [[0]*n for _ in range(n)]
    i3 = pow(3, -1, n)
    for i in range(n):
        M[i][(2*i) % n] += 1
        if rep(i) % 3 == 1: M[i][((i-1)*i3) % n] += 1
    return Matrix(M)
def predicted(n, rep=lambda i: i):
    i6 = pow(6, -1, n); U = {i: ((i-1)*i6) % n for i in range(n) if rep(i) % 3 == 1}
    seen = set(); prod = 1; odd = even = 0
    for s in U:
        if s in seen: continue
        path = []; x = s
        while x in U and x not in seen and x not in path: path.append(x); x = U[x]
        if x in path:
            L = len(path) - path.index(x); prod *= (1 - (-1)**L); odd += L % 2; even += 1 - L % 2
        seen.update(path)
    return jacobi_symbol(2, n) * prod, odd, even
bad = 0; sing = []
for n in range(5, 301):
    if gcd(n, 6) != 1: continue
    d = A(n).det(); p, o, e = predicted(n)
    if d != p: bad += 1; print('MISMATCH', n, d, p)
    if d == 0: sing.append(n)
print('n <= 300, gcd(n,6)=1: mismatches =', bad); print('singular n:', sing)
# wrong variant: use representative in (-n/2, n/2] for the "i = 1 mod 3" test -> the graph changes
alt = lambda i: i if i <= n // 2 else i - n
diff = 0
for n in range(5, 120):
    if gcd(n, 6) != 1: continue
    globals()['n'] = n
    if A(n, alt).det() != A(n).det(): diff += 1
print('n < 120: det changes when the residue representative changes, for', diff, 'values of n')
