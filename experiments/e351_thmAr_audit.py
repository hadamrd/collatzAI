"""e351: statement audit for lean/BetArBlock.lean + lean/BetArAvg.lean (coarse Theorem A_r, finite letters).

Lean objects transcribed literally (letters a in Fin K = 0..K-1, weights P, h-coordinates):
  Ew(w)_i = w_0+...+w_i;  Yh = sum_{i<n} 3^i h^{Ew_i};  col = [3^n | Yh(w)-Yh(w')];  QH_n(h) = 3^n sum wt wt col
  SB(c,h0,f,M) = sum_{x<3^M, 3^c | x-h0} f(x)
  Qblk = Ydh(Ew(a.v), c, h0) - Ydh(Ew(b.v'), c, h0), Ydh(E,n,h0) = sum_{i<n} 3^i E_i h0^(E_i - 1) (Nat subtraction)
  Dblk = Yh(Ew(a.v), c+1, h0) - Yh(Ew(b.v'), c+1, h0);  charged = 3^c | Qblk and 3^(c+1) | Dblk
  wch = sum over a != b, charged, of P_a wt(v) P_b wt(v')
Checks:
 (1) EXACT (Fractions): SBQ_rec  S_{c+t+1} <= 9 sum P^2 S_{c+t} + 3^{c+t+1}(wch 3^{c+1} S_t/3^t + 3^c), t >= c,
     random sub-probability weights, K = 3, c = 1, 2, h0 in several cosets.  WRONG variants: (a) drop "+3^c";
     (b) finer charge (derivative mod 3^(c+1)) with the constant dropped.  Report how often each is violated.
 (2) wch * 3^(c+1) equals e349's coarse f'_r(B) (letters 1..K-1, Pgeo, same h0) to float precision, c = 1, 2, 3.
 (3) thmAr_finite conclusion x_m <= 3^{2c}/(1-rho) at a weight with rho < 1 (c = 1, K = 3), m <= 6.
Usage: python e351_thmAr_audit.py   (about a minute)
"""
from fractions import Fraction as F
from itertools import product
import random, sys
sys.path.insert(0, '.')
random.seed(3)


def Ew(w):
    out = []; s = 0
    for x in w: s += x; out.append(s)
    return out


def Yh(E, n, h):
    return sum(3 ** i * h ** E[i] for i in range(n))


def Ydh(E, n, h0):
    return sum(3 ** i * E[i] * h0 ** max(E[i] - 1, 0) for i in range(n))


def law(P, K, n, h):
    M = 3 ** n; d = {}
    for w in product(range(K), repeat=n):
        wt = F(1)
        for x in w: wt *= P[x]
        if wt == 0: continue
        y = Yh(Ew(w), n, h) % M; d[y] = d.get(y, 0) + wt
    return d


def QH(P, K, n, h):
    return 3 ** n * sum(v * v for v in law(P, K, n, h).values())


def SB(c, h0, f, M):
    return sum(f(x) for x in range(3 ** M) if (x - h0) % 3 ** c == 0)


def charged(a, v, b, vp, c, h0, finer=False):
    E = Ew((a,) + v); Fq = Ew((b,) + vp)
    Q = Ydh(E, c, h0) - Ydh(Fq, c, h0); D = Yh(E, c + 1, h0) - Yh(Fq, c + 1, h0)
    return Q % 3 ** (c + (1 if finer else 0)) == 0 and D % 3 ** (c + 1) == 0


def wch(P, K, c, h0, finer=False):
    tot = 0
    for a in range(K):
        for b in range(K):
            if a == b: continue
            for v in product(range(K), repeat=c):
                for vp in product(range(K), repeat=c):
                    if charged(a, v, b, vp, c, h0, finer):
                        w = P[a] * P[b]
                        for x in v + vp: w *= P[x]
                        tot += w
    return tot


fails = 0; viol = {'a': 0, 'b': 0}; n1 = 0
for trial in range(6):
    K = 3
    raw = [F(random.randint(0, 6), 1) for _ in range(K)]; s = sum(raw) or 1
    P = [x / s * F(random.randint(7, 10), 10) for x in raw]
    for c in (1, 2):
        for h0 in [x for x in range(3 ** c) if x % 3 == 2][:2]:
            S = {m: SB(c, h0, lambda x, m=m: QH(P, K, m, x), m) for m in range(c, 2 * c + 3) if m <= 5}
            W = wch(P, K, c, h0); Wf = wch(P, K, c, h0, finer=True); s2 = sum(p * p for p in P)
            for t in range(c, 5):
                if c + t + 1 not in S or t not in S: continue
                rhs_core = 9 * s2 * S[c + t] + 3 ** (c + t + 1) * (W * 3 ** (c + 1) * S[t] / 3 ** t)
                lhs = S[c + t + 1]; n1 += 1
                fails += lhs > rhs_core + 3 ** (c + t + 1) * 3 ** c
                viol['a'] += lhs > rhs_core
                viol['b'] += lhs > 9 * s2 * S[c + t] + 3 ** (c + t + 1) * (Wf * 3 ** (c + 1) * S[t] / 3 ** t)
print(f"(1) SBQ_rec exact: {n1} cases, FAILURES {fails};  wrong variants violated: no constant {viol['a']}, finer charge + no constant {viol['b']}")
# (2)
import importlib.util
spec = importlib.util.spec_from_file_location('e349', 'e349_coarse_charge.py')
src = open('e349_coarse_charge.py').read().replace('\nmain()\n', '\n'); ns = {}
exec(compile(src, 'e349', 'exec'), ns)
th = 0.502; worst = 0
for c in (1, 2, 3):
    K = 7 if c < 3 else 5
    Pf = [0.0] + [(1 - th) * th ** (a - 1) for a in range(1, K)]
    for g0 in [g for g in range(3 ** c) if g % 3 == 2][:3]:
        h0 = pow(g0, -1, 3 ** (c + 1))
        lean = 3 ** (c + 1) * wch(Pf, K, c, h0)
        e = ns['fprime'](c + 1, h0, th, letters=K - 1)
        worst = max(worst, abs(lean - e))
print(f"(2) 3^(c+1) wch (Lean def) vs e349 f' (letters 1..K-1): max |diff| = {worst:.2e}")
fails += worst > 1e-12
# (3)
P = [F(0), F(1, 4), F(1, 8)]; K = 3; c = 1; h0 = 2
rho = 3 * sum(p * p for p in P) + 3 ** (c + 1) * wch(P, K, c, h0)
bound = F(3 ** (2 * c)) / (1 - rho) if rho < 1 else None
xs = [SB(c, h0, lambda x, m=m: QH(P, K, m, x), m) / F(3) ** (m - c) for m in range(c, 6)]
print(f"(3) rho = {float(rho):.4f}, bound {float(bound):.3f}, x_m = {[round(float(x), 4) for x in xs]}")
fails += bound is None or any(x > bound for x in xs)
print("FAILURES", fails)
