"""e364: the off-diagonal energy of the blow-up measure nu (I37/I38) is a sheared collision, with a closed recursion.

nu = law(A, B), maps x -> eps_a (3 U_a x + (1, a)), eps_a = (-1)^a, U_a = [[1,0],[a,1]] (e355, e357, e363).
Claim 1 (PROVED, one line: first coordinate forces equal parity, second forces 3 | a - a'):
  roff_n = 3 * sum_{a != a', a = a' mod 6} P_a P_a' * E_{n-1}(0, k)-type sheared collision, precisely
  roff_n = 3 sum P_a P_a' * 3^(n-1) P(A = A', B' - B = k (1 + 3A) mod 3^(n-1)),  k = (a - a')/3.
Claim 2 (PROVED, same computation one level down): E_n(al, be) := 3^n P(A = A', B' - B = al + be*A mod 3^n) obeys
  E_n(al, be) = 3 sum_{a, a' same parity, eps*al + be = d mod 3} P_a P_a' E_{n-1}((eps*al + be - d)/3, be - d),
  d = a' - a, eps = (-1)^a;  E_0 = 1;  r_n = E_n(0,0) (e357's energy).
Check: both against the exact law of nu (letters <= L, renormalized), n <= 6; rel. error printed.
Wrong variant (must fail): shift k instead of k(1+3A) in claim 1; drop eps in claim 2.
Usage: python e364_nu_shear_recursion.py THETA NMAX
"""
import sys
from functools import lru_cache
import numpy as np

th = float(sys.argv[1]); NMAX = int(sys.argv[2]); L = 40
pw = np.array([(1 - th) * th ** (a - 1) for a in range(1, L + 1)]); pw /= pw.sum(); A2 = 3 * (pw ** 2).sum()


def law(n):
    lw = np.ones(1); m = 1
    for _ in range(n):
        m3 = m * 3; idx = np.arange(m * m); Ap = idx % m; Bp = idx // m; new = np.zeros(m3 * m3)
        for a in range(1, L + 1):
            sg = -1 if a % 2 else 1
            new += np.bincount((sg * (1 + 3 * Ap)) % m3 + m3 * ((sg * (a * (1 + 3 * Ap) + 3 * Bp)) % m3),
                               weights=pw[a - 1] * lw, minlength=m3 * m3)
        lw = new; m = m3
    return lw.reshape(m, m)  # [B, A]


def E_law(Ln, n, al, be):
    M = 3 ** n; Ai = np.arange(M); Bi = np.arange(M)[:, None]
    return M * (Ln * Ln[(Bi + (al + be * Ai)[None, :]) % M, Ai[None, :]]).sum()


# pair weights by (parity eps, d): W[eps][d] = sum_{a of parity, a' = a + d >= 1} P_a P_a'
D = 2 * L
W = {}
for a in range(1, L + 1):
    for b in range(1, L + 1):
        if (a - b) % 2: continue
        key = (1 if a % 2 == 0 else -1, b - a); W[key] = W.get(key, 0.0) + pw[a - 1] * pw[b - 1]


def make_E(noeps=False):
    @lru_cache(maxsize=None)
    def E(n, al, be):
        if n == 0: return 1.0
        M = 3 ** (n - 1); tot = 0.0
        for (eps, d), w in W.items():
            e = 1 if noeps else eps
            x = e * al + be - d
            if x % 3: continue
            tot += w * E(n - 1, (x // 3) % M if M > 1 else 0, (be - d) % M if M > 1 else 0)
        return 3 * tot
    return E


E = make_E(); Ew = make_E(noeps=True)
worst = 0.0
for n in range(1, NMAX + 1):
    Ln = law(n); r = 3 ** n * (Ln ** 2).sum()
    rec = E(n, 0, 0); worst = max(worst, abs(rec - r) / r)
    # random sheared states
    rng = np.random.default_rng(n)
    for _ in range(4):
        al, be = map(int, rng.integers(0, 3 ** n, 2))
        x, y = E_law(Ln, n, al, be), E(n, al % 3 ** n, be % 3 ** n)
        worst = max(worst, abs(x - y) / max(x, 1e-300))
    print(f"n={n}: r_n law {r:.12e}  recursion {rec:.12e}  wrong(no eps) {Ew(n, 0, 0):.6e}", flush=True)
print(f"claim 2: max rel. error over (0,0) and 4 random (al,be) per n: {worst:.1e} ({'OK' if worst < 1e-10 else 'FAIL'})")
# claim 1 at n = NMAX
n = NMAX; Lm = law(n - 1); M = 3 ** (n - 1); Ai = np.arange(M); Bi = np.arange(M)[:, None]
roff = 3 ** n * (law(n) ** 2).sum() - A2 * M * (Lm ** 2).sum(); t1 = t2 = 0.0
for a in range(1, L + 1):
    for b in range(1, L + 1):
        if a == b or (a - b) % 6: continue
        k = (a - b) // 3; sh = (k * (1 + 3 * Ai)) % M
        t1 += pw[a - 1] * pw[b - 1] * (Lm * Lm[(Bi + sh[None, :]) % M, Ai[None, :]]).sum()
        t2 += pw[a - 1] * pw[b - 1] * (Lm * Lm[(Bi + k) % M, Ai[None, :]]).sum()
print(f"claim 1 (n={n}): roff {roff:.12e}  sheared {3 * M * t1:.12e}  rel {abs(roff - 3 * M * t1) / roff:.1e};  "
      f"wrong (shift k) {3 * M * t2:.6e}")
