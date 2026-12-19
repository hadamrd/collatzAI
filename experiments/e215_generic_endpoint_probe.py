"""Probe: is 'A_2(P) = 1 => Q_n unbounded' true for finitely supported letter laws? Exact law mod 3^n (float64)."""
import numpy as np, sys
def Qs(P, nmax):
    nu = np.array([1.0]); out = []
    for n in range(1, nmax + 1):
        M = 3 ** n; x = np.arange(M); new = np.zeros(M)
        for a, p in P.items():
            t = (pow(2, a, M) * x) % M; v = (t % 3) == 1
            new[v] += p * nu[(t[v] // 3) % (3 ** (n - 1))]
        nu = new; out.append(M * float((nu ** 2).sum()))
    return out
cases = {"uniform{1,2,3}": {1: 1/3, 2: 1/3, 3: 1/3},
         "uniform{1,2,4}": {1: 1/3, 2: 1/3, 4: 1/3},
         "uniform{1,3,5}": {1: 1/3, 3: 1/3, 5: 1/3}}
# 4 letters with sum p^2 = 1/3: p = (1/2, 1/6+d, 1/6, 1/6-d) -> solve d
import math
d = math.sqrt((1/3 - 1/4 - 3/36) / 2) if 1/3 - 1/4 - 3/36 > 0 else 0.0
p4 = [0.5, 1/6 + d, 1/6, 1/6 - d]
cases[f"4 letters {{1,2,3,4}} p={[round(v,4) for v in p4]}"] = dict(zip([1, 2, 3, 4], p4))
for name, P in cases.items():
    A2 = 3 * sum(v * v for v in P.values())
    print(f"{name}: A2={A2:.6f}  Q_1..: " + " ".join(f"{q:.3f}" for q in Qs(P, int(sys.argv[1]))))

def exact_Q(P, nmax, q=2):
    from fractions import Fraction as Fr
    nu = {0: Fr(1)}; out = []
    for n in range(1, nmax + 1):
        M = 3 ** n; new = {}
        for x in range(M):
            s = Fr(0)
            for a, p in P.items():
                t = pow(2, a, M) * x % M
                if t % 3 == 1: s += p * nu.get(t // 3, Fr(0))
            if s: new[x] = s
        nu = new; out.append((3 ** (n * (q - 1)) * sum(v ** q for v in nu.values()), len(nu)))
    return out
if len(sys.argv) > 2:
    from fractions import Fraction as Fr
    for q in (2, 3):
        print(f"uniform{{1,3,5}} exact q={q}: (M_q, support size) =", exact_Q({1: Fr(1, 3), 3: Fr(1, 3), 5: Fr(1, 3)}, 6, q))
