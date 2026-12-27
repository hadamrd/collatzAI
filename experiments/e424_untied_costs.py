"""e424: per-digit worst-case cost over NON-tied states (wall.md 7.6).
c*_A = max over u != u' (mod L) and targets t of P(F_A(u+a) - F_A(u'+b) = t),  F_A(x) = (C(x,m)(-1)^(x-m) mod 3)_{m in A},
L = 2*3^e (Lucas period of A).  Compared with the all-state max c_A (attained at the tie u = u', t = 0).  If 3 c*_A < 1 at
theta = 1/2 for the component sets met at depth, untied digits contract and only Z = 0 visits (A2 renewal per visit) and
folds (superexponential) remain.
Usage: python e424_untied_costs.py THETA
"""
import sys
from math import comb
from collections import defaultdict
th = float(sys.argv[1])
def q(L):
    d = defaultdict(float); p = 1 - th
    for a in range(1, 3000):
        d[a % L] += p; p *= th
        if p < 1e-20: break
    return d
def costs(A):
    e = 0
    while 3 ** e <= max(A): e += 1
    L = 2 * 3 ** e; Q = q(L); FV = {r: tuple(comb(L * 50 + r, m) * (-1) ** ((L * 50 + r - m) % 2) % 3 for m in A) for r in range(L)}
    best_all = best_untied = 0.0; arg = None
    for u in range(L):
        for up in range(L):
            d = defaultdict(float)
            for ra, wa in Q.items():
                fa = FV[(u + ra) % L]
                for rb, wb in Q.items():
                    fb = FV[(up + rb) % L]; d[tuple((x - y) % 3 for x, y in zip(fa, fb))] += wa * wb
            mx = max(d.values()); best_all = max(best_all, mx)
            if u != up and mx > best_untied: best_untied = mx; arg = (u, up)
    return L, best_all, best_untied, arg
print(f"theta={th}  Sigma p^2 = {(1-th)/(1+th):.4f}")
for A in ([0], [0, 1], [0, 1, 2], [0, 1, 2, 3], [1], [1, 2], [1, 2, 3], [1, 2, 3, 4]):
    L, ca, cu, arg = costs(A)
    print(f" A={A} (mod {L}): all-state max {ca:.4f} (3x={3*ca:.4f})   untied max {cu:.4f} (3x={3*cu:.4f}) at u,u'={arg}")

# --- tied-state exits and tie entry (two-state bound ingredients) ---
def tie_exit(A):
    e = 0
    while 3 ** e <= max(A): e += 1
    L = 2 * 3 ** e; Q = q(L); FV = {r: tuple(comb(L * 50 + r, m) * (-1) ** ((L * 50 + r - m) % 2) % 3 for m in A) for r in range(L)}
    best = 0.0
    for u in range(L):
        d = defaultdict(float)
        for ra, wa in Q.items():
            for rb, wb in Q.items():
                if ra == rb: continue          # a != b mod L (a = b mod L with a != b is a fold: weight theta^L, added below)
                d[tuple((x - y) % 3 for x, y in zip(FV[(u + ra) % L], FV[(u + rb) % L]))] += wa * wb
        best = max(best, max(d.values()))
    fold = sum(wa * wa for wa in Q.values()) - sum(((1 - th) * th ** (a - 1)) ** 2 for a in range(1, 3000))
    return best + fold
pi1 = th * (1 - th) / (1 + th)
print(f" tie entry: max_d!=0 P(a-b=d) = {pi1:.4f} (3x={3*pi1:.4f});  full-resolution untied limit 3*pi1 = {3*pi1:.4f}")
for A in ([0, 1], [0, 1, 2, 3], [1, 2, 3], [1, 2, 3, 4]):
    print(f" tied-state exit A={A}: max_t P(collision, a != b) = {tie_exit(A):.4f} (3x={3*tie_exit(A):.4f})")
