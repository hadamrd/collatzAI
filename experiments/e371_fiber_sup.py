"""e371: sup over directions of the nearby fiber at -1: is R_j(u) bounded in j for every u (spatial truth value on
the fiber), or are there directions where it grows without bound (then CONJ Pole_theta fails)?

R_j(u) = 3^j P[T = u Z mod 3^j] (e361), T = A - A' (A = Y_{-1}), Z the derivative difference of j parity-matched
letter pairs.  (A_m, Z) for a matched pair obeys the self-affine law (A, Z) -> eps (1 + 3A, d (1 + 3A) + 3Z),
eps = (-1)^a (common parity), d = a - a' (PROVED: same unrolling as nu = law(A, B), e355, with a replaced by d).
Here A_m is the barrier variable of the matched pair's common parity sequence (same law as A).
Prints, for j <= JMAX: sup_u R_j(u), its argmax directions, the unit mean, and the unit mean from the energy formula of
e361 is NOT recomputed; control instead: R_j from this recursion against e361's dictionary DP for j <= 4 (exact).
Usage: python e371_fiber_sup.py THETA JMAX [L]
"""
import sys
import numpy as np

th = float(sys.argv[1]); JMAX = int(sys.argv[2]); L = int(sys.argv[3]) if len(sys.argv) > 3 else 30
pw = np.array([(1 - th) * th ** (a - 1) for a in range(1, L + 1)]); pw /= pw.sum()
pi = sum(pw[x] * pw[y] for x in range(L) for y in range(L) if (x - y) % 2 == 0)


def law_A(j):
    M = 3 ** j; lw = np.zeros(M); lw[0] = 1.0; y = np.arange(M)
    for _ in range(j):
        new = np.zeros(M)
        for a in range(1, L + 1):
            new += np.bincount(((-1) ** a * (1 + 3 * y)) % M, weights=pw[a - 1] * lw, minlength=M)
        lw = new
    return lw


def law_Z(j):
    M = 3 ** j; W = {}
    for x in range(L):
        for y in range(L):
            if (x - y) % 2: continue
            k = ((x - y) % M, x % 2)            # x = a - 1, so a odd <=> x even
            W[k] = W.get(k, 0.0) + pw[x] * pw[y] / pi
    lw = np.zeros(M * M); lw[0] = 1.0; idx = np.arange(M * M); A = idx % M; Z = idx // M
    for _ in range(j):
        new = np.zeros(M * M)
        for (d, xpar), w in W.items():
            e = -1 if xpar == 0 else 1          # a = x + 1 odd -> eps = -1
            nA = (e * (1 + 3 * A)) % M; nZ = (e * (d * (1 + 3 * A) + 3 * Z)) % M
            new += np.bincount(nA + M * nZ, weights=w * lw, minlength=M * M)
        lw = new
    return lw.reshape(M, M).sum(1)             # marginal of Z


def R_all(j):
    M = 3 ** j; a = law_A(j); x = np.arange(M)
    tau = np.real(np.fft.ifft(np.abs(np.fft.fft(a)) ** 2)) # tau(t) = sum_x a(x) a(x - t)  (circular autocorrelation)
    z = law_Z(j); u = np.arange(M)
    out = np.zeros(M)
    for v in np.nonzero(z > 0)[0]:
        out += z[v] * tau[(u * v) % M]
    return M * out


print(f"theta={th} letters<={L} 3pi={3 * pi:.5f}", flush=True)
if JMAX >= 1:
    sys.argv = ['e361', str(th), '1', str(L)]
    src = open('e361_nearby_fiber.py').read().split('print(f"theta=')[0]; ns = {}; exec(src, ns)
    for j in range(1, min(4, JMAX) + 1):
        print(f"  control j={j}: max |R(this) - R(e361)| = {np.abs(R_all(j) - ns['R'](j)).max():.2e}", flush=True)
prev = None
for j in range(1, JMAX + 1):
    Rj = R_all(j); M = 3 ** j; un = np.array([u for u in range(M) if u % 3])
    top = un[np.argsort(-Rj[un])[:4]]
    print(f"  j={j}: sup_u R_j = {Rj[un].max():.5f} at u = {list(top)} (mod 3^{j}); unit mean {Rj[un].mean():.5f}"
          + (f"; sup increment {Rj[un].max() - prev:.5f}" if prev is not None else ""), flush=True)
    prev = Rj[un].max()
