"""e456c: which arithmetic features of a small rational a/b carry the slow-mode density?  (duality.md section 10)
rho(x) = sum over the (exactly double) top nontrivial eigenspace of S_q of v(x)^2 (rotation-invariant density).
On rationals of height <= Hc: Spearman correlation of rho with sign(a/b), |a/b|, log height, v2(b), v3(a), v3(b), v2(a),
distance to -1 and to 0 in R, and whether a/b lies in the real attractor hull [-1, 0].  Also prints the top 25 rationals.
Usage: python e456c_mode_features.py q Hc
"""
import sys, math, numpy as np
from math import gcd
from scipy.stats import spearmanr
q, Hc = int(sys.argv[1]), int(sys.argv[2])
h = pow(2, -1, q); x = np.arange(q); A = np.zeros((q, q)); A[x, x * h % q] += 0.5; A[x, (3 * x + 1) * h % q] += 0.5
w, V = np.linalg.eigh((A + A.T) / 2); U = V[:, -3:-1]; rho_all = (U ** 2).sum(1)
rats = sorted({(a // gcd(a, b), b // gcd(a, b)) for b in range(1, Hc + 1) for a in range(-Hc, Hc + 1) if gcd(a, b) == 1})
def v(p, n):
    if n == 0: return 9
    k = 0
    while n % p == 0: n //= p; k += 1
    return k
rho = np.array([rho_all[a * pow(b, -1, q) % q] for a, b in rats]) * q
val = np.array([a / b for a, b in rats])
feats = {"sign(a/b)": np.sign(val), "|a/b|": np.abs(val), "height": np.array([max(abs(a), b) for a, b in rats]),
         "v2(b)": np.array([v(2, b) for a, b in rats]), "v3(b)": np.array([v(3, b) for a, b in rats]),
         "v2(a)": np.array([min(v(2, a), 5) for a, b in rats]), "v3(a)": np.array([min(v(3, a), 5) for a, b in rats]),
         "|a/b + 1|": np.abs(val + 1), "|a/b|  (dist to 0)": np.abs(val), "in [-1,0]": ((val >= -1) & (val <= 0)).astype(float),
         "b": np.array([b for a, b in rats])}
print(f"q={q}, {len(rats)} rationals of height <= {Hc}; rho = q * eigenspace density (uniform = 2)")
for k, f in feats.items():
    r, p = spearmanr(rho, f); print(f"   Spearman(rho, {k:20s}) = {r:+.3f}  (p = {p:.1e})")
top = np.argsort(-rho)[:25]; print("   top 25:", ", ".join(f"{rats[i][0]}/{rats[i][1]}:{rho[i]:.0f}" for i in top))
low = np.argsort(rho)[:12]; print("   bottom 12:", ", ".join(f"{rats[i][0]}/{rats[i][1]}:{rho[i]:.2f}" for i in low))
# Z[1/6] test and paired sign test
def s_unit(b):
    while b % 2 == 0: b //= 2
    while b % 3 == 0: b //= 3
    return b == 1
for Hc2 in (9, 20):
    rr = sorted({(a // gcd(a, b), b // gcd(a, b)) for b in range(1, Hc2 + 1) for a in range(-Hc2, Hc2 + 1) if gcd(a, b) == 1})
    rh = {r: rho_all[r[0] * pow(r[1], -1, q) % q] * q for r in rr}
    inZ6 = [rh[r] for r in rr if s_unit(r[1])]; out = [rh[r] for r in rr if not s_unit(r[1])]
    pairs = [(rh[(-a, b)], rh[(a, b)]) for (a, b) in rr if a > 0 and (-a, b) in rh]
    neg_wins = np.mean([n > p for n, p in pairs]); ratio = np.exp(np.mean([math.log(n / p) for n, p in pairs]))
    print(f"   Hc={Hc2}: mean rho on Z[1/6] rationals ({len(inZ6)}): {np.mean(inZ6):.1f};  denominators with a prime >= 5 ({len(out)}): {np.mean(out):.1f};"
          f"  paired sign test: rho(-r) > rho(r) in {neg_wins:.2f} of {len(pairs)} pairs, geometric mean ratio {ratio:.2f}")
