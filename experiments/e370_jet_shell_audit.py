"""e370: statement audit for lean/BetJetShell.lean (shell valuation law; paper/half_ae_lq.md §7 claim 2).

Exact integers, BetT1 conventions. T_k = sum_{i<n} 3^i ((-1)^{E i} C(E i,k) - (-1)^{F i} C(F i,k)).
(1) Dh_taylor: Dh(-1+x) = sum_{k<M} (-1)^k T_k x^k                         random E, F, x.
(2) shell_lower: 3^s | x, b = min_k v3(T_k) + k s  =>  3^b | Dh(-1+x).
(3) shell_exact: x = 3^s u, 3 !| u, min attained at a unique k0  =>  v3(Dh(-1+x)) = b exactly.
WRONG variants (must fail): (1') T_k without the (-1)^k sign; (3') exactness claimed even when the min is tied;
(2') bound with k s replaced by k (s+1).
Usage: python e370_jet_shell_audit.py      (seconds)
"""
import random
from math import comb
def v3(x):
    if x == 0: return 10**9
    v = 0
    while x % 3 == 0: x //= 3; v += 1
    return v
def Dh(E, F, n, h): return sum(3**i * (h**E[i] - h**F[i]) for i in range(n))
random.seed(360)
fail = [0]*4; wrong = [0]*3; uniq = tied = 0
for _ in range(3000):
    n = random.randint(1, 6)
    E = [random.randint(0, 10) for _ in range(n)]; F = [random.randint(0, 10) for _ in range(n)]
    M = max(E + F) + 1
    T = [sum(3**i * ((-1)**E[i] * comb(E[i], k) - (-1)**F[i] * comb(F[i], k)) for i in range(n)) for k in range(M)]
    x = random.randint(-300, 300)
    lhs = Dh(E, F, n, -1 + x)
    if lhs != sum((-1)**k * T[k] * x**k for k in range(M)): fail[1] += 1
    if lhs != sum(T[k] * x**k for k in range(M)): wrong[0] += 1
    s = random.randint(0, 4); u = random.choice([u for u in range(-40, 41) if u % 3])
    xs = 3**s * u; d = Dh(E, F, n, -1 + xs)
    vals = [v3(T[k]) + k*s if T[k] else 10**9 for k in range(M)]; b = min(vals)
    if b < 10**9:
        if d % 3**b: fail[2] += 1
        if vals.count(b) == 1:
            uniq += 1
            if v3(d) != b: fail[3] += 1
        else:
            tied += 1
            if v3(d) != b: wrong[1] += 1
        b2 = min(v3(T[k]) + k*(s+1) if T[k] else 10**9 for k in range(M))
        if d % 3**b2: wrong[2] += 1
print(f"failures (1)-(3): {fail[1:]} (must be 0); unique-min cases {uniq}, tied {tied}; wrong variants (1'),(3'),(2'): {wrong} (each must be > 0)")
