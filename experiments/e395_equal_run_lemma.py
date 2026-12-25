"""e395: equal-run lemma for the -1 chain (I42 P1).

Claim (PROVED, short): with D fixed (equal letter pairs only, x = y), a passing state (k, D) survives t further digits
with total weight E_t(k, D) <= (t+1)^c kappa0^t, c = v3(D) (kappa0 = 3 sum_{x odd} p_x^2 >= kappa_e = 3 sum_{x even} p_x^2).
Proof: an equal odd pair passes iff 3 | k, an equal even pair iff 3 | k - D; both pass only if 3 | D and m = min(v3 k,
v3(k-D)) >= 1, and m <= c.  At each step every branch has weight <= kappa0.  When both pass, one branch strictly lowers m
(decrement lemma, e389), so a path uses at most c "second branches"; there are <= sum_{j<=c} C(t, j) <= (t+1)^c
branch patterns.  Hence the bound.  Consequence: the untied rate can exceed kappa0 only through letter changes
(d != 0) and 3-divisibility of D: "untied rate < 1" reduces to a moment bound on (t+1)^(v3 D) along the D-walk.
CORRECTION 2026-12-25 (fresh review): the bound is attained (ratio 1) only at c = 0 (odd lock, E = kappa0^t), where it
is trivial; for c >= 1 it is far from sharp (worst ratio 0.096 at c = 1, t = 12; 1.9e-5 at c = 4, t = 18), and the
data look like E_t ~ C^c kappa0^t with C ~ 1.25 (CONJ), so the "(t+1)^(v3 D) moment" reduction is weaker than needed
(DRAFT/INFERENCE).  At D = 0 the bound is vacuous; the refined form (t+1)^m(k,D) kappa0^t holds there too.
Check: exact max over k (|k| <= K) of E_t(k, D) for D in a range, against the bound (ratio must be <= 1), and the
wrong variant without the (t+1)^c factor (must be violated for some D with 3 | D).
Usage: python e395_equal_run_lemma.py [theta=0.5] [t=12]
"""
import sys
from functools import lru_cache

TH = float(sys.argv[1]) if len(sys.argv) > 1 else 0.5
TT = int(sys.argv[2]) if len(sys.argv) > 2 else 12
k0 = 3 * (1 - TH) ** 2 / (1 - TH ** 4)
ke = k0 * TH ** 2


def v3(x):
    if x == 0:
        return 99
    v = 0
    while x % 3 == 0:
        x //= 3; v += 1
    return v


@lru_cache(maxsize=None)
def E(k, D, t):
    if t == 0:
        return 1.0
    s = 0.0
    if k % 3 == 0:                      # equal odd pair: k -> -k/3
        k2 = -k // 3
        if not (k2 == 0 and D == 0):
            s += k0 * E(k2, D, t - 1)
    if (k - D) % 3 == 0:                # equal even pair: k -> (k + 2D)/3
        k2 = (k + 2 * D) // 3
        if not (k2 == 0 and D == 0):
            s += ke * E(k2, D, t - 1)
    return s


worst = 0.0; worst_wrong = 0.0; arg = None
for D in range(-2 * 3 ** 5, 2 * 3 ** 5 + 1, 2):
    if D == 0:
        continue
    c = v3(D)
    for k in range(-300, 301, 2):
        if (3 * k - D) % 8:             # reachable sector (c even)
            continue
        e = E(k, D, TT)
        r = e / ((TT + 1) ** c * k0 ** TT)
        if r > worst:
            worst, arg = r, (k, D, c)
        worst_wrong = max(worst_wrong, e / k0 ** TT)
print(f"e395 theta={TH}, t={TT}: max E_t/((t+1)^c kappa0^t) = {worst:.4f} at (k,D,c)={arg} (must be <= 1)")
print(f"  wrong variant (no (t+1)^c factor): max E_t/kappa0^t = {worst_wrong:.3f} (must exceed 1)")
