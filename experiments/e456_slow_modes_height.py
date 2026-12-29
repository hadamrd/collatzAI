"""e456: anatomy of the slow eigenvectors of the Collatz graph mod a prime q (duality.md section 10, I84).
A = (P0 + P1)/2 on l2(Z/q), P0 f(x) = f(x/2), P1 f(x) = f((3x+d)/2), d = +1 (or -1).  S = (A + A^T)/2.
For each residue x: its height H(x) = min max(|a|, b) over a/b = x mod q (Gauss lattice reduction), and its rational a/b.
Measurements, for the top nontrivial modes of S:
 (a) mass profile by height: share of v^2 on {H <= h} against the uniform share;
 (b) "real-chart" test: on low-height residues (H <= Hmax), bin by the real value a/b and measure R^2 of v explained by
     bin means; control: the same with bins assigned at random (and a shuffled v);
 (c) d = -1: the modes are the negation images (PROVED: x -> -x conjugates); check numerically;
 (d) the directed operator: height localisation of the top left/right eigenvectors.
Usage: python e456_slow_modes_height.py q [nmodes]
"""
import sys, math, numpy as np
q = int(sys.argv[1]); nm = int(sys.argv[2]) if len(sys.argv) > 2 else 4
h2 = pow(2, -1, q); x = np.arange(q)
def ops(d):
    A = np.zeros((q, q)); A[x, x * h2 % q] += 0.5; A[x, (3 * x + d) * h2 % q] += 0.5; return A
def ratl(xx):  # shortest (a, b) with a = xx*b mod q, Gauss reduction of {(q,0),(xx,1)}
    u, v = np.array([q, 0]), np.array([xx, 1])
    if u @ u < v @ v: u, v = v, u
    while True:
        m = round((u @ v) / (v @ v)); u = u - m * v
        if u @ u >= v @ v: break
        u, v = v, u
    a, b = int(v[0]), int(v[1])
    if b < 0: a, b = -a, -b
    return a, b
R = [ratl(int(t)) for t in x]; a = np.array([r[0] for r in R]); b = np.array([r[1] for r in R])
assert all((a[i] - x[i] * b[i]) % q == 0 for i in range(0, q, 97))
H = np.maximum(np.abs(a), b); val = a / np.where(b == 0, 1, b)
print(f"q={q}: heights: median {np.median(H):.0f}, max {H.max()} (sqrt q = {math.isqrt(q)})")
A = ops(+1); S = (A + A.T) / 2; w, V = np.linalg.eigh(S)
rng = np.random.default_rng(1)
Hmax = int(math.isqrt(q) / 3); low = H <= Hmax
order = np.argsort(val[low]); nb = 40
bins = np.empty(low.sum(), int); bins[order] = np.arange(low.sum()) * nb // low.sum()
def r2(vv, bb):
    mu = np.bincount(bb, vv, nb) / np.maximum(np.bincount(bb, None, nb), 1); return 1 - ((vv - mu[bb]) ** 2).sum() / ((vv - vv.mean()) ** 2).sum()
for i in range(1, nm + 1):
    v = V[:, -1 - i]; lam = w[-1 - i]
    prof = [f"H<={hh}: {(v[H <= hh] ** 2).sum() / max((H <= hh).mean(), 1e-9):.1f}x" for hh in (3, 6, 12, 25, Hmax)]
    vl = v[low]; rr = r2(vl, bins); rc = r2(vl, rng.permutation(bins)); rs = r2(rng.permutation(vl), bins)
    print(f" mode {i}: lam={lam:.5f} (1-lam)log2q={(1 - lam) * math.log2(q):.3f} IPR={q * (v ** 4).sum():.1f} | mass/uniform " + ", ".join(prof))
    print(f"          real-chart R^2 on H<={Hmax} ({low.sum()} residues, {nb} bins by a/b): {rr:.3f}  (random bins {rc:.3f}, shuffled v {rs:.3f})")
# (c) d = -1 conjugacy
Am = ops(-1); wm, Vm = np.linalg.eigh((Am + Am.T) / 2); vm = Vm[:, -2]; v1 = V[:, -2]
print(f" (c) d=-1: top nontrivial eigenvalue {wm[-2]:.6f} vs d=+1 {w[-2]:.6f}; |<v_-1(x), v_+1(-x)>| = {abs(vm @ v1[(-x) % q]):.4f}")
# (d) directed operator
ev, R_ = np.linalg.eig(A); k = np.argsort(-abs(ev))[1]; rv = np.abs(R_[:, k]) ** 2; rv /= rv.sum()
evl, L_ = np.linalg.eig(A.T); kl = np.argsort(-abs(evl))[1]; lv = np.abs(L_[:, kl]) ** 2; lv /= lv.sum()
for name, f in [("right", rv), ("left", lv)]:
    print(f" (d) directed {name} eigvec of |lam|={abs(ev[k]):.4f}: mass on H<=6 = {f[H <= 6].sum() / (H <= 6).mean():.1f}x uniform, IPR {q * (f ** 2).sum():.1f}")
np.savez(f"/tmp/claude-0/s/775821608553/scratchpad/e456_{q}.npz", a=a, b=b, H=H, V=V[:, -1 - nm:], w=w[-1 - nm:])
