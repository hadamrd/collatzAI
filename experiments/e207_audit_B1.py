"""e207 audit of Theorem B1 (gc_attack_B.md section 3) and Lemma C2 (gc_attack_C.md section 2.2) on exact small cases.
Independent code.  For given theta, kappa, kappa', n:
  - joint law of (O_k mod 3^n, A_k), k = floor(kappa n), exact for every class l <= LMAX (letters <= LMAX); the mass of
    classes l > LMAX is put in the gate complement G^c (allowed by both inequalities).
  - head/tail identity: sum_l P_l (nu_l * tau_l) == mu mod 3^n restricted to l <= LMAX  (checked against the e207_audit_dj law).
  - spiky-mass lemma per class; identity sum_l P_l Dx_l = Delta_n - log(3/2).
  - the B1 step-3 inequality LHS <= 2 P(G^c) + sum_l P_l [2 sigma_l + delta* (3^n sum (nu_l^F)^2)^(1/2)], exact delta*.
  - the C2 (A3_p) inequality for p = 1.25, 1.5, 2.
  - new lower bound Delta_n >= KL_n + I(Y mod 3^n ; A_k)  (H(O|A) <= H(O+T|A) <= H(Y) - I).
usage: python e207_audit_B1.py theta kappa kappa' beta n1 n2 ...
"""
import sys
import numpy as np
from e207_audit_dj import laws, H, delta

LOG3 = np.log(3.0)


def head_joint(theta, n, k, LMAX):
    """P[x, l] = P(O_k = x mod 3^n, A_k = l), l <= LMAX, letters a <= LMAX (exact for these classes)."""
    p = np.array([0.0] + [(1 - theta) * theta ** (a - 1) for a in range(1, LMAX + 1)])
    M0 = 3 ** (n - k)
    P = np.zeros((M0, LMAX + 1))
    P[0, 0] = 1.0
    for i in range(1, k + 1):
        Mo = 3 ** (n - k + i - 1)
        M = 3 * Mo
        inv2 = pow(2, -1, M)
        base = (3 * np.arange(Mo, dtype=np.int64) + 1) % M
        new = np.zeros((M, LMAX + 1))
        u = 1
        for a in range(1, LMAX + 1):
            u = (u * inv2) % M
            idx = (base * u) % M  # injective Z/3^{M-1} -> Z/3^M
            new[idx, a:] += p[a] * P[:, :LMAX + 1 - a]
        P = new
    return P


def main():
    theta, kap, kap2, beta = map(float, sys.argv[1:5])
    ns = list(map(int, sys.argv[5:]))
    N = max(ns)
    mus, _ = laws(theta, N)
    dl = {j: delta(mus[j], j) for j in range(1, N + 1)}
    rho = 1 / (1 - theta)
    Hth = (-(1 - theta) * np.log(1 - theta) - theta * np.log(theta)) / (1 - theta)
    print(f"theta={theta} H={Hth:.4f} kappa={kap} (kappa*H-log3={kap*Hth-LOG3:+.4f}) kappa'={kap2} beta={beta}")
    for n in ns:
        k = int(np.floor(kap * n)); m = int(np.floor(kap2 * n))
        sd = np.sqrt(k * theta) / (1 - theta)
        LMAX = int(k * rho + 7 * sd + 6)
        P = head_joint(theta, n, k, LMAX)
        M = 3 ** n
        Pl = P.sum(0)
        Gc = 1 - Pl.sum()
        mu = mus[n]
        KLn = n * LOG3 - H(mu)
        # exact LHS ||f_n - E[f_n|F_m]||_1
        f = M * mu
        fm = np.repeat(f.reshape(-1, 3 ** m).mean(0)[None, :], 3 ** (n - m), axis=0).reshape(-1)
        # reshape(-1, 3^m): row index = high digits, column = x mod 3^m  -> mean over rows = cell average
        LHS = float(np.abs(f - fm).mean())
        dstar = max(dl[j] for j in range(m - k + 1, n - k + 1)) if n - k >= m - k + 1 else 0.0
        thr = np.exp(beta * n) / M
        mix = np.zeros(M); HO = 0.0; HY = 0.0; spiky_ok = True; sumDx = 0.0
        B1rhs = 2 * Gc; C2rhs = {pp: 2 * Gc for pp in (1.25, 1.5, 2.0)}
        mu_tail = mus[n - k]
        z = np.arange(3 ** (n - k), dtype=np.int64)
        for l in range(LMAX + 1):
            if Pl[l] <= 0:
                continue
            nu = P[:, l] / Pl[l]
            Hn = H(nu); HO += Pl[l] * Hn
            assert nu[np.arange(M) % 3 == 0].sum() == 0  # head law on units
            Dx = (n * LOG3 + np.log(2 / 3)) - Hn
            sumDx += Pl[l] * Dx
            S = nu > thr
            sig = float(nu[S].sum())
            if sig * (beta * n - np.log(1.5) - 1) > Dx + 1e-12:
                spiky_ok = False
            nuF = np.where(S, 0.0, nu)
            B1rhs += Pl[l] * (2 * sig + dstar * np.sqrt(M * (nuF ** 2).sum()))
            for pp in C2rhs:
                t = 2 * (1 - 1 / pp)
                Fp = M ** (pp - 1) * float((nu ** pp).sum())
                C2rhs[pp] += Pl[l] * 2 ** (1 - t) * dstar ** t * Fp ** (1 / pp)
            # tau_l: law of 3^k 2^{-l} Y' mod 3^n; class law of Y = nu * tau_l
            u = pow(2, -l, 3 ** (n - k))
            tau = np.zeros(3 ** (n - k)); tau[(z * u) % 3 ** (n - k)] = mu_tail
            # convolution on Z/3^n: x + 3^k y
            cl = np.zeros(M)
            for y in np.nonzero(tau)[0]:
                cl += tau[y] * np.roll(nu, int(3 ** k * y))
            HY += Pl[l] * H(cl)
            mix += Pl[l] * cl
        HO /= Pl.sum(); HY /= Pl.sum()
        Delta = n * LOG3 - HO
        I = H(mix / mix.sum()) - HY
        recon = float(np.abs(mix - mu).sum())
        print(f" n={n} k={k} m={m} LMAX={LMAX} P(Gc)={Gc:.1e} |sum_l P_l nu_l*tau_l - mu|_1={recon:.1e} (<= P(Gc)?)")
        print(f"   Delta_n={Delta:.4f}  Delta_n/n={Delta/n:.4f}  KL_n={KLn:.4f}  I(Y_n;A_k)={I:.4f}  KL+I={KLn+I:.4f}"
              f"  [Delta>=KL+I: {Delta >= KLn + I - 1e-9}]  tail-added entropy H(Y|A)-H(O|A)={HY-HO:.4f}")
        print(f"   spiky lemma all classes: {spiky_ok}; sum P_l Dx_l={sumDx/Pl.sum():.6f} vs Delta-log1.5={Delta-np.log(1.5):.6f}")
        print(f"   LHS={LHS:.5f}  delta*={dstar:.3e}  B1-rhs={B1rhs:.5f} [{LHS <= B1rhs + 1e-12}]  "
              + "  ".join(f"C2(p={pp})={v:.5f}[{LHS <= v + 1e-12}]" for pp, v in C2rhs.items()))
        sys.stdout.flush()


if __name__ == "__main__":
    main()
