"""e212 (route W): anatomy of the worst-case one-step vector of Lambda_{k,1} (see e212_W_opnorm.py).
Reports: the spectral profile of u = T_k x (level k+1) against t, the physical localisation of u
(participation ratio, mass by W mod 27 / 81, mass near special points), and the Rayleigh quotient split.
usage: python e212_W_eigvec.py theta k
"""
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import e212_W_opnorm as op

theta = float(sys.argv[1]); k = int(sys.argv[2])
lam, uw = op.Lambda(k, 1, theta)
x = op.proj(op.Gpow(op.proj(uw, k), k, theta, -0.5), k)
u = op.proj(op.T(x, k, theta), k + 1)          # level k+1 vector in s'-coords, s' in Z/3^(k+1)
n = 3 ** (k + 1)
F = np.abs(np.fft.fft(u)) ** 2 / n
t = np.arange(n) / n
tt = np.minimum(t, 1 - t)
g = op.gsym(k + 1, theta)
print(f"theta={theta} k={k}  Lambda_(k,1)={lam:.6f}  Rayleigh check={float((g*F).sum()/F.sum()):.6f}")
for d in (0.001, 0.003, 0.01, 0.03, 0.1, 0.2):
    print(f"  spectral share |t|<{d}: {F[tt<d].sum()/F.sum():.4f}   (character share {np.mean(tt<d):.4f})")
print(f"  spectral share where g>1: {F[g>1].sum()/F.sum():.4f}  (char share {np.mean(g>1):.4f})")
# physical side: W = 4^s' mod 3^(k+2)
mod = 3 ** (k + 2)
W = np.empty(n, dtype=np.int64); w = 1
for s in range(n):
    W[s] = w; w = (w * 4) % mod
p = u ** 2 / (u ** 2).sum()
pr = 1.0 / (p ** 2).sum()
print(f"  participation ratio = {pr:.1f} of {n} ({pr/n:.4f})")
for q in (9, 27, 81):
    cls = W % q
    tab = {int(c): float(p[cls == c].sum()) for c in np.unique(cls)}
    top = sorted(tab.items(), key=lambda z: -z[1])[:8]
    print(f"  mass by W mod {q}: " + ", ".join(f"{c}:{m:.3f}" for c, m in top))
# 3-adic distance of y = (W-1)/3 to -1 and to other fixed points 1/(2^b-3)
y = (W - 1) // 3
modk = 3 ** (k + 1)
def v3(z):
    z = z % modk
    out = np.zeros_like(z)
    cur = z.copy()
    for _ in range(k + 1):
        m = (cur % 3 == 0) & (cur != 0)
        out[m] += 1
        cur = np.where(m, cur // 3, cur)
    out[z == 0] = k + 1
    return out
for b in (1, 2, 3, 4):
    xb = (pow(2 ** b - 3, -1, modk)) % modk          # fixed point of phi_b: 1/(2^b - 3)
    vv = v3(y - xb)
    print(f"  fixed point of phi_{b}: mass with v3(y - x_b) >= 2,3,4: "
          + ", ".join(f"{p[vv >= r].sum():.3f}" for r in (2, 3, 4)))
# sign/oscillation structure in s: autocorrelation of u at small shifts in s'
ac = [float(np.dot(u, np.roll(u, e)) / np.dot(u, u)) for e in range(1, 7)]
print("  <u, u(.+e)>/|u|^2, e=1..6: " + " ".join(f"{a:+.3f}" for a in ac))
