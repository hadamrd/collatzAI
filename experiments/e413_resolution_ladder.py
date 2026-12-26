"""e413: the resolution ladder (I56).  Every digit-peeling count in e409/e411/e412 has per-digit cost 3*coll_L(theta),
coll_L = sum_r P(a = r mod L)^2, where L is the resolution at which the condition sees the new letter.  By Lucas, a Taylor
jet of order n on a shell ball sees a mod 2*3^e(n), which is the multiplicative order of g mod 3^(s+1+e) (outline l.594).
Prints:
 (1) thresholds theta_L (3 coll_L = 1); L=2 must give the -1 barrier factor 3q = 5/3 at theta=1/2 (Q_n = (5/3) Q_{n-1});
 (2) the ball-family amortization: balls of radius 3^-l with Gauss depth j = m*l cost Lambda_m^l,
     Lambda_m = 3 * prod_{n<=m} 3 c_n (c_n as in e411); theta(m) solves Lambda_m = 1;
 (3) m*(theta) = least m with Lambda_m < 1, against the -1 renewal scale 1/(1-A2).
Usage: python e413_resolution_ladder.py
"""
import math
from scipy.optimize import brentq
def coll(th, L, AM=6000):
    q = [0.0] * L
    for a in range(1, AM): q[a % L] += (1 - th) * th ** (a - 1)
    return sum(x * x for x in q)
def e_of(n):
    e = 0
    while 3 ** e <= n - 1: e += 1
    return e
def c(th, n, _cache={}):
    k = (th, 1 if n == 1 else e_of(n))
    if k not in _cache: _cache[k] = coll(th, 2) if n == 1 else (coll(th, 2 * 3 ** k[1]) if k[1] < 6 else (1 - th) / (1 + th))
    return _cache[k]
def logLam(th, m): return math.log(3) + sum(math.log(3 * c(th, n)) for n in range(1, m + 1))
print("(1) 3*coll_2 at theta=1/2:", 3 * coll(0.5, 2), "(barrier 5/3 =", 5 / 3, ")")
for L in (2, 4, 6, 9, 12, 18):
    try: t = brentq(lambda th: 3 * coll(th, L) - 1, 0.5000001, 0.99, xtol=1e-10); print(f"    theta_L L={L}: {t:.7f}")
    except ValueError: print(f"    theta_L L={L}: 3coll>1 on all (1/2,0.99)")
print("(2) theta(m): Lambda_m = 1")
for m in (1, 2, 3, 4, 10, 30, 100, 300, 1000, 3000):
    f = lambda th: logLam(th, m)
    try: print(f"    m={m:5d}: theta(m) = {brentq(f, 0.5000001, 0.999, xtol=1e-9):.7f}")
    except ValueError: print(f"    m={m:5d}: Lambda_m > 1 on (1/2, 0.999)")
print("(3) m*(theta) vs 1/(1-A2), and log(Lambda_entry)/(1-A2)")
for th in (0.5002, 0.501, 0.5025, 0.51, 0.55, 0.6):
    A2 = 3 * (1 - th) / (1 + th); m = 1
    while logLam(th, m) >= 0 and m < 10 ** 6: m += 1 if m < 100 else max(1, m // 200)
    ent = logLam(th, 3)
    print(f"    theta={th}: m* ~ {m:7d}   1/(1-A2) = {1/(1-A2):9.1f}   log Lambda_3 /(-log A2) = {ent/(-math.log(A2)):9.1f}")
