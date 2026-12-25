"""e396: shape of the optimal (resolvent) potential of the untied -1 chain (I42 P1; e389/e390/e395 context).

Object: omega_rho(s) = sum_{t>=0} rho^(-t) E_t(s), E_t(s) = untied survival weight of t digits from the passing state
s = (k, D) (defect coordinates, e389; reachable sector D even, 3k - D = 0 mod 8; tied (0,0) absorbed).  omega_rho is the
SMALLEST function with P omega <= rho omega - ... (it satisfies omega = 1 + rho^-1 P omega), finite iff the untied
rate from s is < rho.  Computed by value iteration on the box |k| <= RK, |D| <= RD with the outside set to 0, so every
value is a LOWER bound of the true omega (monotone in the box); the control rerun with a smaller box shows stability.
Findings looked for (VERIFIED numerics, theta = 0.501, rho = 0.9):
  * on odd locks (0, D) and even locks (D, D), omega grows ~ geometrically in u = v3(D) with ratio ~ 1.2, i.e.
    polynomially in |D| (exponent ~ log_3 1.2 ~ 0.17): far below the equal-run worst case sum_t (t+1)^u (kappa0/rho)^t
    ~ u!/(1 - kappa0/rho)^(u+1) (e395 is sharp only at u = 0);
  * on the e390 obstruction family (2, -2 + 8*3^u) omega grows by ~ rho^-1 kappa0 theta^2 x omega(lock of depth u):
    omega is NOT a function of the depth m (those states have m = 0), confirming the e390 obstruction in the optimal
    potential itself.
Wrong variant (must differ): rho = 0.8 < untied rate 0.8193 -> iteration diverges (max omega grows without bound).
Usage: python e396_resolvent_shape.py [theta=0.501] [rho=0.9] [RK=600] [RD=1800] [iters=400]
"""
import sys
from collections import defaultdict
import numpy as np

TH = float(sys.argv[1]) if len(sys.argv) > 1 else 0.501
RHO = float(sys.argv[2]) if len(sys.argv) > 2 else 0.9
RK = int(sys.argv[3]) if len(sys.argv) > 3 else 600
RD = int(sys.argv[4]) if len(sys.argv) > 4 else 1800
IT = int(sys.argv[5]) if len(sys.argv) > 5 else 400
L = 40


def weights(th):
    p = [(1 - th) * th ** (x - 1) for x in range(1, L + 1)]
    wo, we = {}, {}
    for x in range(1, L + 1):
        for y in range(1, L + 1):
            if (x - y) % 2:
                continue
            t = wo if x % 2 else we
            t[y - x] = t.get(y - x, 0.0) + p[x - 1] * p[y - 1]
    return ({d: w for d, w in wo.items() if w > 1e-15}, {d: w for d, w in we.items() if w > 1e-15})


def resolvent(th, rho, rk, rd, it, verbose=False):
    wo, we = weights(th)
    K, D = np.meshgrid(np.arange(-rk, rk + 1), np.arange(-rd, rd + 1), indexing='ij')
    valid = (D % 2 == 0) & ((3 * K - D) % 8 == 0) & ~((K == 0) & (D == 0))
    trans = []
    for dct, odd in ((wo, 1), (we, 0)):
        for d, w in dct.items():
            if odd:
                ok = (d - K) % 3 == 0; k2 = (d - K) // 3
            else:
                ok = (K + 2 * D + d) % 3 == 0; k2 = (K + 2 * D + d) // 3
            D2 = D + d
            ok = ok & valid & ~((k2 == 0) & (D2 == 0)) & (np.abs(k2) <= rk) & (np.abs(D2) <= rd)
            src = np.nonzero(ok.ravel())[0]
            trans.append((src, ((k2 + rk) * (2 * rd + 1) + (D2 + rd)).ravel()[src], 3 * w))
    om = np.zeros(K.size); vr = valid.ravel()
    hist = []
    for i in range(it):
        new = np.zeros(K.size)
        for src, dst, w in trans:
            new[src] += w * om[dst]
        new = vr * (1 + new / rho)
        hist.append(new.max()); om = new
    return om.reshape(K.shape), hist


def v3(x):
    if x == 0:
        return 99
    v = 0
    while x % 3 == 0:
        x //= 3; v += 1
    return v


def report(O, rk, rd, lim):
    for name, kf in (("odd lock (0,D)", lambda D0: 0), ("even lock (D,D)", lambda D0: D0)):
        b = defaultdict(list)
        for D0 in range(-lim, lim + 1, 8):
            if D0 == 0 or abs(kf(D0)) > rk // 2:
                continue
            b[v3(D0)].append(O[kf(D0) + rk, D0 + rd])
        print(f"  {name}: by u = v3(D): " + "  ".join(f"u={u}: mean {np.mean(b[u]):.3f} max {max(b[u]):.3f} (n={len(b[u])})"
                                                   for u in sorted(b)))
    fam = [(u, O[2 + rk, -2 + 8 * 3 ** u + rd]) for u in range(8) if 8 * 3 ** u <= lim]
    print("  obstruction family (2, -2+8*3^u): " + "  ".join(f"u={u}: {w:.3f}" for u, w in fam))


def main():
    k0 = 3 * (1 - TH) ** 2 / (1 - TH ** 4)
    print(f"e396  theta={TH}, rho={RHO}, kappa0={k0:.5f}, kappa0 theta^2/rho={k0 * TH ** 2 / RHO:.4f}")
    O, h = resolvent(TH, RHO, RK, RD, IT)
    print(f" box RK={RK}, RD={RD}: converged max omega {h[-1]:.6f} (change over last 50 iters {h[-1] - h[-51]:.2e})")
    report(O, RK, RD, 880)
    O2, h2 = resolvent(TH, RHO, RK // 2, RD * 2 // 3, IT)
    print(f" control box RK={RK // 2}, RD={RD * 2 // 3}: max omega {h2[-1]:.6f}")
    report(O2, RK // 2, RD * 2 // 3, 880)
    _, h3 = resolvent(TH, 0.8, RK // 2, RD * 2 // 3, 200)
    print(f" wrong variant rho=0.8 (< untied rate): max omega after 50/100/200 iters = {h3[49]:.3e} / {h3[99]:.3e} / {h3[199]:.3e} (must keep growing)")


if __name__ == '__main__':
    main()
