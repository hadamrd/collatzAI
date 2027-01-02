"""Branch and bound (floats, exploratory): do the closures of Omega(s) = {1 + G} and s^d Omega(s) intersect?
G = sum_k 3^-k s^{r_k}, r strictly increasing >= 1.  DFS over exponents t = 1..M: (u takes t?, v takes t?);
prune a node if a direction w separates Delta + lam_u Omega0 from mu Omega0 (Omega0 = {G}, tails), via the exact
support function H of Omega0 (DP) on an angle grid (with a Lipschitz slack).
Usage: python3 bnb.py p q R d M"""
import sys, math, cmath
import numpy as np
p, q, R, d, M = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
phi = math.pi * p / q; N = 2 * q; s = R * cmath.exp(1j * phi)
NA = 720
alphas = np.linspace(0, 2 * math.pi, NA, endpoint=False)
def Vsup(f, iters=80):
    A = f.shape[0]; V = np.zeros((A, N)); RN = R ** N
    for _ in range(iters):
        W = np.zeros((A, N))
        for t in range(N):
            best = np.zeros(A)
            for r in range(t + 1, t + N + 1):
                vr = V[:, r] if r < N else RN * V[:, r - N]
                best = np.maximum(best, (R ** r * f[:, r % N] + vr) / 3)
            W[:, t] = best
        V = W
    return V[:, 0]
# H[a] = sup_{w in Omega0} Re(e^{-i alpha_a} w); Omega0 = {sum_k 3^-k s^{r_k}}
rr = np.arange(N)
H = Vsup(np.maximum(0.0, np.cos(rr[None, :] * phi - alphas[:, None])))
# |Omega0| <= R/(3-R); support functions are Lipschitz in alpha with constant R/(3-R)
slack = (R / (3 - R)) * (math.pi / NA)
def Hdir(lam):   # support of lam*Omega0 in the grid directions: |lam| H(alpha - arg lam)
    a = abs(lam)
    if a == 0: return np.zeros(NA)
    sh = cmath.phase(lam)
    idx = np.round((alphas - sh) / (2 * math.pi / NA)).astype(int) % NA
    # rounding the shift costs at most another slack
    return a * (H[idx] + 2 * slack)
E = np.exp(-1j * alphas)
stats = {'nodes': 0, 'leaves': 0}
best = [9.0, None]
sys.setrecursionlimit(10000)
def node(t, Du, ku, kv, su, sv):
    # Du = (1 + G_u) - s^d (1 + G_v) partial, exponents <= t used; ku, kv numbers of terms used
    stats['nodes'] += 1
    lam_u = s ** t / 3 ** ku          # u tail in lam_u * Omega0 (exponents > t, relative shift)
    lam_v = -(s ** d) * s ** t / 3 ** kv
    sup = np.real(E * Du) + Hdir(lam_u) + Hdir(lam_v)   # sup over node set of Re(e^{-i a} z)
    if np.min(sup) < 0:              # some direction has sup < 0: 0 not in the set
        return
    if t == M:
        stats['leaves'] += 1
        rad = abs(lam_u) * R / (3 - R) * 3 + abs(lam_v) * R / (3 - R) * 3
        if abs(Du) < best[0]: best[0] = abs(Du); best[1] = (su, sv, rad)
        return
    t1 = t + 1; z = s ** t1
    for a in (0, 1):
        for b in (0, 1):
            nd = Du + a * z / 3 ** (ku + 1) - b * (s ** d) * z / 3 ** (kv + 1)
            node(t1, nd, ku + a, kv + b, su + ((t1,) if a else ()), sv + ((t1,) if b else ()))
node(0, 1 - s ** d, 0, 0, (), ())
print(f"phi = {p}pi/{q}, R = {R}, d = {d}, M = {M}: nodes {stats['nodes']}, surviving leaves {stats['leaves']},",
      f"best |Delta| {best[0]:.3e} at u-exps {best[1][0] if best[1] else None} v-exps {best[1][1] if best[1] else None}")
