"""e382: Do charged collision polynomials have double roots in shell 1?

If a pair of words (a u, b u') with a != b, a = b mod 6 and equal total sums has a collision polynomial
D(h) = sum_{i<k} 3^i (h^{S_i} - h^{S'_i}) with a DOUBLE root h* (D(h*) = D'(h*) = 0) in shell 1
(h* = 2 mod 3, v3(h*+1) = 1), then the jet relation is the identity at h*. Every identical-tail continuation then
jet-collides, so f'_r >= 3^k P(au) P(bu') on h*'s branch for every r: the charge does NOT decay there, and the sup
form of CONJ C1/2 is false.
Test: gcd(D, D') over F_p for two large primes p, after removing the factors h, h-1, h+1, h^2+1 (roots outside
shell 1). Any surviving common factor is re-checked over Q (sympy), and its 3-adic roots are located in shell 1.
Usage: python e382_double_roots.py KMAX LMAX   (word length <= KMAX, letters <= LMAX)"""
import sys, itertools
from collections import defaultdict
PR = (1000003, 998244353)

def pmod(c, p): return [x % p for x in c]
def trim(a):
    while a and a[-1] == 0: a.pop()
    return a
def pdivmod(a, b, p):
    a = a[:]; q = [0] * max(0, len(a) - len(b) + 1); inv = pow(b[-1], p - 2, p)
    while len(a) >= len(b) and a:
        c = a[-1] * inv % p; s = len(a) - len(b); q[s] = c
        for i, y in enumerate(b): a[s + i] = (a[s + i] - c * y) % p
        trim(a)
    return q, a
def pgcd(a, b, p):
    a, b = trim(a[:]), trim(b[:])
    while b: a, b = b, pdivmod(a, b, p)[1]
    return a
def strip(c, p):   # remove factors h, (h-1), (h+1), (h^2+1) (all multiplicities)
    c = trim(pmod(c, p))
    while c and c[0] == 0: c = c[1:]
    for f in ([p - 1, 1], [1, 1], [1, 0, 1]):
        while len(c) > 1:
            q, r = pdivmod(c, f, p)
            if r: break
            c = trim(q)
    return c

def coeffs(u, v):
    S = list(itertools.accumulate(u)); T = list(itertools.accumulate(v)); c = [0] * (max(S[-1], T[-1]) + 1)
    for i in range(len(u)):
        c[S[i]] += 3 ** i; c[T[i]] -= 3 ** i
    return c

def main():
    KM, LM = int(sys.argv[1]), int(sys.argv[2])
    hits = []; n = 0
    for k in range(2, KM + 1):
        bysum = defaultdict(list)
        for w in itertools.product(range(1, LM + 1), repeat=k): bysum[sum(w)].append(w)
        for s, ws in bysum.items():
            for u in ws:
                for v in ws:
                    if u[0] - v[0] < 6 or (u[0] - v[0]) % 6: continue   # a > b, a = b mod 6 (the other order is symmetric)
                    c = coeffs(u, v); n += 1; bad = True
                    for p in PR:
                        cs = strip(c, p)
                        if len(cs) <= 1: bad = False; break
                        dc = [(i * cs[i]) % p for i in range(1, len(cs))]
                        if len(pgcd(cs, dc, p)) <= 1: bad = False; break
                    if bad: hits.append((u, v))
        print(f"k={k}: pairs tested so far {n}, F_p-candidates {len(hits)}", flush=True)
    if hits:
        import sympy as sp
        H = sp.symbols('h')
        for u, v in hits[:50]:
            c = coeffs(u, v); D = sum(ci * H ** i for i, ci in enumerate(c))
            g = sp.gcd(D, sp.diff(D, H)); print(u, v, "gcd over Q:", sp.factor(g))


def selftest():
    """Control: the F_p test must flag (h-5)^2 (h-7) and 3^2 (h-14)^2 (h+1)^3, and must not flag (h-5)(h-7) or (h+1)^2 (h-1)^3 h^4."""
    import sympy as sp
    H = sp.symbols('h')
    def flag(e):
        c = [int(x) for x in reversed(sp.Poly(sp.expand(e), H).all_coeffs())]
        for p in PR:
            cs = strip(c, p)
            if len(cs) <= 1: return False
            if len(pgcd(cs, [(i * cs[i]) % p for i in range(1, len(cs))], p)) <= 1: return False
        return True
    cases = [((H - 5) ** 2 * (H - 7), True), (9 * (H - 14) ** 2 * (H + 1) ** 3, True),
             ((H - 5) * (H - 7), False), ((H + 1) ** 2 * (H - 1) ** 3 * H ** 4, False)]
    for e, want in cases: print("selftest", e, "flagged" if flag(e) else "clean", "OK" if flag(e) == want else "FAIL")
if __name__ == "__main__":
    selftest() if sys.argv[1] == "selftest" else main()
