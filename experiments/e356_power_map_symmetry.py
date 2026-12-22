"""e356: is Q_n invariant (exactly or approximately) under the power maps sigma_c(g) = -(-g)^c, c a 3-adic unit?

Motivation (I37 follow-up): e354 found that closing is almost a function of the shell s = v3(g+1). The shells are the
orbits of the unit group Z3^x acting on l = log(g^2) by scaling, i.e. on g by sigma_c. An exact symmetry
Q_n(sigma_c g) = Q_n(g) would make the shells orbits and reduce Lemma D to one variable per orbit.
Check: for random g = 2 mod 3 (mod 3^n) and c in {-1, 2, 4, 5, 7, 8, 10} (c = -1: g -> 1/g), compare Q_n(sigma_c g) with Q_n(g) exactly
(letters <= L, renormalized geometric law). Control: Q_n(g) against Q_n(g') for a random g' in the same shell
(what "no symmetry" looks like). sigma_c keeps the shell (v3(sigma_c g + 1) = v3(g + 1) for 3 not dividing c).
Usage: python e356_power_map_symmetry.py THETA n [samples]
"""
import sys, random
import numpy as np

th = float(sys.argv[1]); n = int(sys.argv[2]); S = int(sys.argv[3]) if len(sys.argv) > 3 else 30; L = 40
pw = np.array([(1 - th) * th ** (a - 1) for a in range(1, L + 1)]); pw /= pw.sum()
M = 3 ** n


def Q(g):
    gi = pow(g % M, -1, M); lw = np.zeros(M); lw[0] = 1.0; y = np.arange(M)
    for _ in range(n):
        new = np.zeros(M)
        for a in range(1, L + 1):
            new += np.bincount((pow(gi, a, M) * (1 + 3 * y)) % M, weights=pw[a - 1] * lw, minlength=M)
        lw = new
    return M * float(np.dot(lw, lw))


def shell(g):
    s = 0; x = (g + 1) % M
    while x % 3 == 0 and s < n: x //= 3; s += 1
    return s


rng = random.Random(356)
rel = {c: [] for c in (-1, 2, 4, 5, 7, 8, 10)}; ctrl = []
for _ in range(S):
    g = rng.randrange(M // 3) * 3 + 2; q = Q(g); s = shell(g)
    for c in rel:
        gc = (-pow((-g) % M, c, M)) % M
        assert shell(gc) == s
        rel[c].append(abs(Q(gc) - q) / q)
    while True:
        g2 = rng.randrange(M // 3) * 3 + 2
        if shell(g2) == s and g2 != g: break
    ctrl.append(abs(Q(g2) - q) / q)
print(f"theta={th} n={n} samples={S}")
for c, v in rel.items():
    print(f"  c={c:2d}: median rel |Q(sigma_c g) - Q(g)| = {np.median(v):.3e}, max {max(v):.3e}")
print(f"  control (random g' in the same shell): median {np.median(ctrl):.3e}, max {max(ctrl):.3e}")
