"""e434: exact sub-invariant-vector certificate for the D'-root Bellman operator of e433 (wall.md 7.19).
Claim: for components A = [1..6] (Lucas period L = 18) and rational theta in (1/2, 1), the vector V = 1 on residue-tied states
(u = u'), V = theta on untied states, satisfies  max_t sum_{a,b: F(u+a)-F(u'+b) = t} 3 P(a)P(b) V(u+a, u'+b) <= A2 V(u,u')  for
every state, with A2 = 3(1-theta)/(1+theta).  Hence lambda <= A2 (root part of E_H: 3^K P(flat_K) <= C A2^(K-11)).
Exact Fractions: residue masses q(r) = (1-theta) theta^(r-1) / (1 - theta^L) (r = 1..L, r = 0 taken as L).
Wrong variant that must fail: V = 1 everywhere (then untied rows exceed A2), and the claim at theta = 1/2 + with A2 replaced
by 0.99*A2.  Usage: python e434_root_certificate.py THETA_NUM THETA_DEN
"""
import sys
from fractions import Fraction as F
from math import comb
from collections import defaultdict
th = F(int(sys.argv[1]), int(sys.argv[2])); A = [1, 2, 3, 4, 5, 6]; L = 18; A2 = 3 * (1 - th) / (1 + th)
q = {r % L: (1 - th) * th ** (r - 1) / (1 - th ** L) for r in range(1, L + 1)}
assert sum(q.values()) == 1
FV = {r: tuple(comb(L * 50 + r, m) * (-1) ** ((L * 50 + r - m) % 2) % 3 for m in A) for r in range(L)}
def check(Vt, Vu, rhs_factor):
    worst = F(-10); arg = None
    for u in range(L):
        for up in range(L):
            g = defaultdict(F)
            for ra, wa in q.items():
                for rb, wb in q.items():
                    x, y = (u + ra) % L, (up + rb) % L
                    g[tuple((p - r) % 3 for p, r in zip(FV[x], FV[y]))] += 3 * wa * wb * (Vt if x == y else Vu)
            lhs = max(g.values()); rhs = rhs_factor * (Vt if u == up else Vu)
            if lhs - rhs > worst: worst = lhs - rhs; arg = (u, up, float(lhs), float(rhs))
    return worst, arg
if __import__("os").environ.get("SKIP_GUESS") != "1":
  w, arg = check(F(1), th, A2)
  print(f"theta={th}: A2={float(A2):.6f}  certificate V=(1,theta): max(lhs - A2 V) = {float(w):.3e} at {arg}  -> {'HOLDS' if w <= 0 else 'FAILS'}")
  w2, arg2 = check(F(1), F(1), A2)
  print(f"  wrong variant V=(1,1): max(lhs - A2 V) = {float(w2):.3e} -> {'HOLDS (bad)' if w2 <= 0 else 'fails, as it must'}")
  w3, _ = check(F(1), th, A2 * F(99, 100))
  print(f"  wrong variant rhs 0.99*A2: {float(w3):.3e} -> {'HOLDS (bad)' if w3 <= 0 else 'fails, as it must'}")

# --- e434b: Collatz-Wielandt certificate with the numerical eigenvector (exact check) ---
# For a monotone, positively homogeneous (max-linear) operator M and any V > 0: lambda(M) <= max_s (M V)_s / V_s.
Vf = {(u, up): 1.0 for u in range(L) for up in range(L)}
qf = {r: float(w) for r, w in q.items()}
groups = {}
for u in range(L):
    for up in range(L):
        g = defaultdict(list)
        for ra, wa in q.items():
            for rb, wb in q.items():
                x, y = (u + ra) % L, (up + rb) % L
                g[tuple((p - r) % 3 for p, r in zip(FV[x], FV[y]))].append((x, y, 3 * wa * wb))
        groups[(u, up)] = list(g.values())
gfl = {st: [[(x, y, float(w)) for x, y, w in gg] for gg in gs] for st, gs in groups.items()}
for it in range(400):
    NV = {st: max(sum(w * Vf[(x, y)] for x, y, w in gg) for gg in gs) for st, gs in gfl.items()}
    m = max(NV.values()); Vf = {k: v / m for k, v in NV.items()}
VQ = {k: F(round(v * 10 ** 12), 10 ** 12) for k, v in Vf.items()}
ratio = max(max(sum(w * VQ[(x, y)] for x, y, w in gg) for gg in gs) / VQ[st] for st, gs in groups.items())
print(f"  Collatz-Wielandt (exact, numerical eigenvector rounded to 1e-12): lambda <= {float(ratio):.8f}   A2 = {float(A2):.8f}   "
      f"-> {'root part certified < 1' if ratio < 1 else 'not < 1'}  (min V = {min(Vf.values()):.4f})")
