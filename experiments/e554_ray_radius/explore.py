"""explore: radii from (a) Re + per-class sums, (b) Re + exact DP sup, (c) best functional per d, at s = R e^{i pi p/q}."""
import math, sys
import numpy as np

def Vsup(R, f, N, iters=60):
    """f: (A, N) >= 0. sup over finite strictly increasing r >= 1 of sum_k 3^-k R^{r_k} f(r_k mod N). returns (A,)"""
    A = f.shape[0]
    V = np.zeros((A, N)); RN = R ** N
    Rp = R ** np.arange(0, 2 * N + 1)
    for _ in range(iters):
        W = np.zeros((A, N))
        for t in range(N):
            best = np.zeros(A)
            for r in range(t + 1, t + N + 1):
                vr = V[:, r] if r < N else RN * V[:, r - N]
                best = np.maximum(best, (Rp[r] * f[:, r % N] + vr) / 3)
            W[:, t] = best
        V = W
    return V[:, 0]

def classsum(R, f, N):
    return sum(f[:, c % N] * R ** c for c in range(1, N + 1)) / (3 - R ** N)

def h(R, phi, alpha, N, mode):
    r = np.arange(N)
    f = np.maximum(0.0, np.cos(r[None, :] * phi - alpha[:, None]))
    V = Vsup(R, f, N) if mode == 'dp' else classsum(R, f, N)
    return np.cos(alpha) + V

def ok(R, phi, N, mode, alphas):
    lo = -h(R, phi, np.array([math.pi]), N, mode)[0]
    worst = 9; dw = None; aw = None
    hp = h(R, phi, alphas + math.pi, N, mode)
    for d in range(1, 400):
        if d > N and R ** d * 3 / (3 - R) < lo: break
        m = -hp - R ** d * h(R, phi, alphas - d * phi, N, mode)
        i = int(np.argmax(m))
        if m[i] < worst: worst, dw, aw = m[i], d, alphas[i]
    return worst, dw, aw

def radius(phi, N, mode, alphas, lo=0.5, hi=0.999):
    for _ in range(26):
        mid = (lo + hi) / 2
        if ok(mid, phi, N, mode, alphas)[0] > 1e-10: lo = mid
        else: hi = mid
    return lo, ok(hi, phi, N, mode, alphas)

if __name__ == '__main__':
    al = np.linspace(0, 2 * math.pi, 1441)[:-1]
    for (p, q) in [(1, 2), (1, 3), (2, 3), (1, 4), (3, 4), (1, 6), (5, 6), (1, 1), (0, 1)]:
        phi = math.pi * p / q
        N = 2 * q
        r_a = radius(phi, N, 'cls', np.array([0.0]))
        r_b = radius(phi, N, 'dp', np.array([0.0]))
        r_c = radius(phi, N, 'dp', al)
        print(f"phi = {p}pi/{q}: Re+classes {r_a[0]:.6f} (d={r_a[1][1]}), Re+DP {r_b[0]:.6f} (d={r_b[1][1]}),"
              f" best functional {r_c[0]:.6f} (d={r_c[1][1]}, alpha={r_c[1][2]:.4f});  (3/4)^(1/{q}) = {0.75**(1/q):.6f}", flush=True)
