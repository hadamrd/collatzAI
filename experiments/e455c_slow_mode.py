"""e455c: what is the slow undirected mode of the Collatz pair mod a prime q? (duality.md section 9)
Full space l2(Z/q), A = (P0 + P1)/2 with P0 f(x) = f(x/2), P1 f(x) = f((3x+1)/2).  Top nontrivial eigenvector of (A + A^T)/2;
correlation with archimedean functions of the centred representative x in (-q/2, q/2): log|x|, |x|, 1/|x|, and with a
control (a random function).  Usage: python e455c_slow_mode.py q
"""
import sys, numpy as np, math
q = int(sys.argv[1]); h = pow(2, -1, q); x = np.arange(q)
A = np.zeros((q, q)); A[x, x * h % q] += 0.5; A[x, (3 * x + 1) * h % q] += 0.5
w, V = np.linalg.eigh((A + A.T) / 2); v = V[:, -2]; print(f"q={q}: top nontrivial sym eigenvalue {w[-2]:.5f}, 1/log2 q = {1 / math.log2(q):.5f}, gap*log2 q = {(1 - w[-2]) * math.log2(q):.3f}")
c = np.where(x > q // 2, x - q, x).astype(float); a = np.abs(c); a[a == 0] = 0.5
# the 3n+1 map has a fixed structure near x = -1 too: centre also at -1
cm = np.where((x + 1) % q > q // 2, (x + 1) % q - q, (x + 1) % q).astype(float); am = np.abs(cm); am[am == 0] = 0.5
rng = np.random.default_rng(0)
for name, f in [("log|x|", np.log(a)), ("|x|", a), ("log|x+1|", np.log(am)), ("log|x|+log|x+1|", np.log(a) + np.log(am)), ("random", rng.standard_normal(q))]:
    f = f - f.mean(); print(f"   corr(v, {name:16s}) = {abs(f @ v) / np.linalg.norm(f):.3f}")
# localisation: mass of v^2 on small |x| and small |x+1| (archimedean neighbourhoods of the fixed points 0 and -1)
for R in (int(q ** 0.25), int(q ** 0.5), q // 8):
    m0 = (v[a <= R] ** 2).sum(); m1 = (v[am <= R] ** 2).sum(); print(f"   mass on |x|<={R}: {m0:.3f}, on |x+1|<={R}: {m1:.3f} (uniform share {2 * R / q:.3f} each)")
print(f"   inverse participation ratio q*sum v^4 = {q * (v ** 4).sum():.2f} (1 = delocalised, Gaussian = 3)")
order = np.argsort(-v ** 2)[:12]; print("   top entries x (centred):", [int(c[i]) for i in order])
# height of the top entries: smallest max(|a|, b) with a/b = x mod q, b <= 60
def height(xx):
    best = None
    for b in range(1, 61):
        aa = xx * b % q; aa = aa - q if aa > q // 2 else aa
        hgt = max(abs(aa), b)
        if best is None or hgt < best[0]: best = (hgt, aa, b)
    return best
top = np.argsort(-v ** 2)[:30]; hs = [height(int(i)) for i in top]
print("   top-30 entries as rationals a/b:", [f"{a}/{b}" for _, a, b in hs[:16]])
rand = rng.choice(q, 30, replace=False); print(f"   median height top-30: {np.median([t[0] for t in hs]):.0f}; random-30: {np.median([height(int(i))[0] for i in rand]):.0f} (typical ~ sqrt(q) = {math.isqrt(q)})")
