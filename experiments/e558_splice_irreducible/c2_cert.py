"""phd_C2: irreducibility certificates (mod-p factor-degree sets, same method as e556_review/r4.py) of h_m, k = 12,
for m in [m0, m1] with m = 3, 5 mod 6 (the range left open by the explicit bound of c2_proof_checks.py).
Usage: python3 c2_cert.py m0 m1"""
import sys, time
import sympy as sp
sys.path.insert(0, '.')
from c2_proof_checks_lib import hcoef
y = sp.symbols('y')
m0, m1 = int(sys.argv[1]), int(sys.argv[2])
primes = list(sp.primerange(5, 600))
for m in range(m0, m1 + 1):
    if m % 6 not in (3, 5): continue
    t = time.time(); h = hcoef(m); n = len(h) - 1
    poss = set(range(n + 1)); used = []
    for p in primes:
        if h[0] % p == 0: continue
        Hp = sp.Poly(h, y, modulus=p)
        if sp.degree(sp.gcd(Hp, Hp.diff()), y) > 0: continue
        s = {0}
        for f, e in Hp.factor_list()[1]:
            dd = sp.degree(f, y) * e; s |= {u + dd for u in s}
        poss &= s; used.append(p)
        if poss == {0, n}: break
    print(f"m={m} deg h={n} irreducible={poss == {0, n}} primes={used} ({time.time()-t:.1f}s)", flush=True)
