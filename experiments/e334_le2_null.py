"""e334: Gaussian independent-phase null for LE2-W windows (l2_geometry 7.8f/g).
Null: Phi_k(m) ~ N(0, pi_k(m)) independently over residues m mod 3^k (Phi_k depends on m mod 3^k only) (real Gaussian: Phi real since p_{-u} = p_u), using
the data's own pi_k (PI from an e324 npz).  Same shell-1 classes and windows as e333.  Compares max / p99 / median
of V_{w,k}/V_{w-1,k-1} under the null (R repetitions) with the data.
Usage: python e334_le2_null.py file.npz [R] [--rot]   (--rot: rotation null, the fair one; default: per-residue independent)
"""
import sys, math
import numpy as np

d = np.load(sys.argv[1]); R = int(sys.argv[2]) if len(sys.argv) > 2 and not sys.argv[2].startswith('--') else 5
K = int(d['K']); base = d['base']; F1 = d['F1']; PI = d['PI']
MK = 3 ** K; dl = -np.ones(MK, np.int64); p = 1
for j in range(3 ** (K - 1)):
    dl[p] = j; p = p * 4 % MK
m = dl[(-base) % MK]
rng = np.random.default_rng(1)


def V(X, w, k):
    M0 = 3 ** (k - w); key = m % M0; cnt = np.bincount(key, minlength=M0); s1 = (np.arange(M0) % 3 != 0)
    return (np.bincount(key, weights=X ** 2, minlength=M0) / np.maximum(cnt, 1))[s1]


ROT = '--rot' in sys.argv


def draw(k):
    if ROT:
        return draw_rot(k)
    return draw_ind(k)


def draw_rot(k):
    """rotation null (fair, 7.8g review): complex Gaussian A_+ per residue r mod 3^{k-1}, E|A|^2 = pi/2,
    Phi_k(r + t 3^{k-1}) = 2 Re(A omega^t)  (top digit = cube-root rotation, 7.8)."""
    M1 = 3 ** (k - 1)
    A = (rng.standard_normal(M1) + 1j * rng.standard_normal(M1)) / 2.0   # E|A|^2 = 1/2
    r = m % M1; t = (m // M1) % 3
    return 2 * np.real(A[r] * np.exp(2j * np.pi * t / 3)) * np.sqrt(PI[:, k])


def draw_ind(k):
    """one Gaussian per residue m mod 3^k (Phi_k depends on m mod 3^k only), variance pi_k(m)."""
    z = rng.standard_normal(3 ** k)
    return z[m % 3 ** k] * np.sqrt(PI[:, k])


def stats(Xk, Xk1, w, k):
    r = V(Xk, w, k) / V(Xk1, w - 1, k - 1)
    return r.max(), np.quantile(r, .99), np.median(r)


print(f"e334 K={K} R={R}   (data | null mean [null min..max of the max])")
for c in (0, 1, 2):
    print(f" window w = ceil(k/2)+{c}")
    for k in range(7, K):
        w = math.ceil(k / 2) + c
        if w > k - 1:
            continue
        dm, dp, dmed = stats(F1[:, k], F1[:, k - 1], w, k)
        nm = []
        for _ in range(R):
            Xk = draw(k); Xk1 = draw(k - 1)
            nm.append(stats(Xk, Xk1, w, k))
        nm = np.array(nm)
        print(f"  k={k:2d} w={w}: data max {dm:.3f} p99 {dp:.3f} med {dmed:.3f} | null max {nm[:,0].mean():.3f} [{nm[:,0].min():.3f}..{nm[:,0].max():.3f}] p99 {nm[:,1].mean():.3f} med {nm[:,2].mean():.3f}")
for wf in (4, 6):
    print(f" fixed w = {wf}")
    for k in range(wf + 1, K):
        dm, dp, dmed = stats(F1[:, k], F1[:, k - 1], wf, k)
        nm = np.array([stats(draw(k), draw(k - 1), wf, k) for _ in range(R)])
        print(f"  k={k:2d}: data max {dm:.3f} med {dmed:.3f} | null max {nm[:,0].mean():.3f} [{nm[:,0].min():.3f}..{nm[:,0].max():.3f}] med {nm[:,2].mean():.3f}")
