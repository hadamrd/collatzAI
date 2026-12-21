"""e330: class-averaged layer energy = 2-D energy of the joint law of (L, zeta) at the base point (l2_geometry 7.8e (P)).

Setting: level n, N = 3^(n-1); Y mod 3^(n-1); W = 1+3Y mod 3^n; L = log_4 W in Z/N; kappa = law of L;
layer energy E(g) = sum_{u in Z/N, 3∤u} |kappa^(u)|^4.
Class: g_t = g0 (1 + 3^h t), t in Z/M, M = 3^(n-1-h), with 2h >= n-1.

Claim (PROVED paper below, checked here exactly):
  * x = 1+3^h t, A >= 1:  x^{-A} = 1 - A 3^h t  mod 3^{2h}, hence Y_t = Y0 - 3^h t Z  mod 3^(n-1),
    Z = sum_i 3^i A_{i+1} g0^{-A_{i+1}}  (derivative variable; (Y,Z) = g^{-a}(1+3Y', a(1+3Y') + 3Z')).
  * W_t = W0 (1 - 3^{h+1} t Z/W0) mod 3^n and log_4(1 + 3^{h+1} y) is linear in y mod 3^{2h+1} >= 3^{n-1}, so
    L_t = L0 - 3^h t zeta mod N, with zeta := -dl(1 - 3^{h+1} Z W0^{-1}) / 3^h  mod M.
  * E_t |kappa_t^(u)|^4 = E[e(-u dL/N) 1(d zeta = 0 mod M)]  (3∤u), i.e.
        mean_t E(g_t) = (1/M) sum_{3∤u} sum_{v mod M} |mu^(u,v)|^4,   mu = joint law of (L0 mod N, zeta mod M).
Check: brute force over the M class members (e260.level_laws per g_t) vs the 2-D formula from the exact joint law
of (Y mod 3^(n-1), Z mod 3^m) at g0 (recursion over letters a mod 2*3^(n-1), geometric weights).
Wrong variant (must fail): drop the zeta constraint (= energy of kappa at g0 alone).
Usage: python e330_class_energy.py n h theta g0 [g0 ...]
"""
import sys
import numpy as np
from e260_poisson_identity import level_laws


def dl_table(n):
    """dl[x] = log_4 x in Z/3^(n-1) for x = 1 mod 3, x mod 3^n."""
    Mn = 3 ** n; dl = -np.ones(Mn, np.int64); p = 1
    for j in range(3 ** (n - 1)):
        dl[p] = j; p = p * 4 % Mn
    return dl


def joint_law(g, th, j, m):
    """exact law of (Y mod 3^j, Z mod 3^m), m <= j, as array [3^j, 3^m]."""
    P = np.ones((1, 1))  # level 0
    for lev in range(1, j + 1):
        mm = min(lev, m)
        My, Mz = 3 ** lev, 3 ** mm
        T = 2 * 3 ** lev  # period of a -> (a mod 3^mm, g^{-a} mod 3^lev)
        w = (1 - th) * th ** np.arange(T) / (1 - th ** T)
        yp, zp = np.nonzero(P >= 0)  # all states of previous level
        pv = P[yp, zp]
        # previous level moduli
        My0 = 3 ** (lev - 1); Mz0 = 3 ** min(lev - 1, m)
        new = np.zeros((My, Mz))
        gi = pow(g, -1, My * Mz * 3)
        G = 1
        for r in range(1, T + 1):
            G = G * gi % (My * Mz * 3)
            Wp = 1 + 3 * yp              # 1+3Y' mod 3^lev (Y' known mod 3^(lev-1))
            y = (G * Wp) % My
            # Z = g^{-a}(a(1+3Y') + 3Z') mod 3^mm ; needs Y', Z' mod 3^(mm-1)
            z = (G * (r * Wp + 3 * zp)) % Mz
            np.add.at(new, (y, z), w[r - 1] * pv)
        P = new
    return P


def layer_energy_1d(kap):
    F = np.fft.fft(kap); u = np.arange(len(kap))
    return float((np.abs(F[u % 3 != 0]) ** 4).sum())


def main():
    n, h = int(sys.argv[1]), int(sys.argv[2]); th = float(sys.argv[3])
    gs = [int(x) for x in sys.argv[4:]]
    if 2 * h < n - 1: print("WARNING: 2h < n-1, linearization hypothesis violated (control run)")
    N = 3 ** (n - 1); M = 3 ** (n - 1 - h); Mn = 3 ** n
    dl = dl_table(n)
    for g0 in gs:
        # brute force class average
        Es = []
        for t in range(M):
            gt = g0 * (1 + 3 ** h * t) % (3 ** (n + 3))
            if gt % 3 != 2:
                gt += 3 ** (n + 3)
            nu = level_laws(gt, th, n - 1)[n - 1]          # law of Y mod 3^(n-1)
            y = np.arange(3 ** (n - 1)); L = dl[(1 + 3 * y) % Mn]
            kap = np.zeros(N); np.add.at(kap, L, nu)
            Es.append(layer_energy_1d(kap))
        bf = np.mean(Es)
        # 2-D formula at g0
        m = n - 1 - h
        P = joint_law(g0, th, n - 1, m)                    # (Y mod 3^(n-1), Z mod 3^m)
        Yi, Zi = np.nonzero(P > 0); pv = P[Yi, Zi]
        W0 = (1 + 3 * Yi) % Mn
        L0 = dl[W0]
        W0inv = np.array([pow(int(x), -1, Mn) for x in W0])
        arg = (1 - 3 ** (h + 1) * (Zi % Mn) * W0inv) % Mn
        sh = dl[arg]
        assert np.all(sh % 3 ** h == 0)
        zeta = (-(sh // 3 ** h)) % M
        mu = np.zeros((N, M)); np.add.at(mu, (L0, zeta), pv)
        F = np.fft.fft2(mu); u = np.arange(N)
        form = float((np.abs(F[u % 3 != 0, :]) ** 4).sum()) / M
        # wrong variant: no zeta constraint (energy at g0 only)
        nu0 = level_laws(g0, th, n - 1)[n - 1]
        kap0 = np.zeros(N); np.add.at(kap0, dl[(1 + 3 * np.arange(3 ** (n - 1))) % Mn], nu0)
        wrong = layer_energy_1d(kap0)
        # sanity: marginal of joint law in Y equals level_laws
        marg = P.sum(axis=1); merr = np.abs(marg - nu0).max()
        print(f"n={n} h={h} M={M} th={th} g0={g0}: class-mean E = {bf:.12e}  2-D formula = {form:.12e}  "
              f"rel.err {abs(bf-form)/bf:.1e} | wrong (g0 only) {wrong:.6e} rel {abs(bf-wrong)/bf:.1e} | Y-marginal err {merr:.1e}")
        sys.stdout.flush()


if __name__ == '__main__':
    main()
