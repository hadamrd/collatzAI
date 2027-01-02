"""Exact arithmetic in K = Q(a), a = A^(1/n) > 0 real, x^n - A irreducible over Q (checked by caller's choice).
Elements: tuples of n Fractions (coefficients of 1, a, ..., a^{n-1}).  Exact sign via rational enclosures of a."""
from fractions import Fraction as Fr

class K:
    def __init__(self, n, A, prec=10**-60):
        self.n, self.A = n, Fr(A)
        lo, hi = Fr(0), max(Fr(1), self.A)
        while hi - lo > Fr(prec):
            mid = (lo + hi) / 2
            if mid ** n < self.A: lo = mid
            else: hi = mid
        self.lo, self.hi = lo, hi                 # lo < a <= hi
    def c(self, q):                             # rational constant
        return (Fr(q),) + (Fr(0),) * (self.n - 1)
    def gen(self):
        return (Fr(0), Fr(1)) + (Fr(0),) * (self.n - 2) if self.n > 1 else (self.A,)
    def add(self, x, y): return tuple(p + q for p, q in zip(x, y))
    def sub(self, x, y): return tuple(p - q for p, q in zip(x, y))
    def scal(self, q, x): return tuple(Fr(q) * p for p in x)
    def mul(self, x, y):
        n = self.n; out = [Fr(0)] * (2 * n)
        for i, p in enumerate(x):
            if p:
                for j, q in enumerate(y):
                    if q: out[i + j] += p * q
        for k in range(2 * n - 1, n - 1, -1):
            if out[k]: out[k - n] += self.A * out[k]; out[k] = Fr(0)
        return tuple(out[:n])
    def pow(self, x, e):
        r = self.c(1)
        for _ in range(e): r = self.mul(r, x)
        return r
    def inv(self, x):
        # solve x * y = 1 : matrix of multiplication by x, Gaussian elimination over Q
        n = self.n
        cols = [self.mul(x, tuple(Fr(int(i == j)) for i in range(n))) for j in range(n)]
        M = [[cols[j][i] for j in range(n)] + [Fr(int(i == 0))] for i in range(n)]
        for c in range(n):
            p = next(r for r in range(c, n) if M[r][c] != 0)
            M[c], M[p] = M[p], M[c]
            piv = M[c][c]; M[c] = [v / piv for v in M[c]]
            for r in range(n):
                if r != c and M[r][c] != 0:
                    f = M[r][c]; M[r] = [a - f * b for a, b in zip(M[r], M[c])]
        return tuple(M[i][n] for i in range(n))
    def div(self, x, y): return self.mul(x, self.inv(y))
    def enclose(self, x):
        lo = hi = Fr(0)
        for k, p in enumerate(x):
            a, b = p * self.lo ** k, p * self.hi ** k
            lo += min(a, b); hi += max(a, b)
        return lo, hi
    def sign(self, x):
        if all(p == 0 for p in x): return 0
        lo, hi = self.enclose(x)
        if lo > 0: return 1
        if hi < 0: return -1
        raise ArithmeticError("sign undecided at this precision")
    def fl(self, x): return float(sum(p * ((self.lo + self.hi) / 2) ** k for k, p in enumerate(x)))
