"""e380: Fourier decomposition of the charged coefficient at theta = 1/2 (half_ae_lq.md §8).
Identity (PROVED paper): Phi_Delta is affine on G = Z/3^m x Z/3^(m-1) (m = r-1), so by Parseval
  C(Phi) = sum_z nu(z) nu(Phi z) = |G|^-1 sum_xi conj(nu^(xi)) (nu o Phi)^(xi),
and the xi = 0 term is exactly 1/|G| = 3^-(2r-3). Hence R_r = 1 + E_r, where E_r = normalized
nonzero-frequency part. We split E_r into
  V: pure value frequencies (xi_D = 0, xi_Y != 0),
  J: derivative frequencies (xi_D != 0), also split by v3(xi_D).
Checks: (a) f'_r from the Delta-sum equals e371 fsplit; (b) the Fourier sum equals the direct C(Phi).
Wrong variant: Phi without the (Delta/3) term must break (a).
Results (VERIFIED, theta = 1/2, shell-1 classes, r = 5..7; identity error <= 2.4e-15, wrong variant off by 2.2e-3):
  V in [0.28, 0.73], flat in r; V <= 0.28 (Q_(r-1) - 1) (PROVED bound: V <= Q_(r-1) - 1 by Cauchy-Schwarz).
  J carries all the growth of max R: +1.91, +2.33, +3.04 on the R1b branch (r = 5, 6, 7); J = -1.2..-1.3 on the lowest classes.
  The v3(xi_D) layers of J are O(1) with mixed signs: no single layer carries the excess.
Usage: python e380_charge_fourier.py R G1 G2 ...   (lens classes g; r <= 7)."""
import sys, numpy as np
exec(open(__file__.replace("e380_charge_fourier", "e371_charge_mod6")).read().split("\nth = float")[0])

def joint_law(r, h0, th):
    """nu_{r-1}: law of (Y mod 3^(r-1), Y' mod 3^(r-2)), index Y + 3^(r-1) D (as in e349/e371)."""
    L = 2 * 3 ** (r - 1); xs = np.arange(1, L + 1)
    G = (1 - th) * th ** (xs - 1) / (1 - th ** L); G2 = (1 - th) ** 2 * th ** (2 * (xs - 1)) / (1 - th ** (2 * L))
    hp = [pow(h0, int(x), 3 ** r) for x in xs]; hm = [pow(h0, int(x) - 1, 3 ** r) for x in xs]
    law = np.ones(1)
    for k in range(r - 1):
        q = 3 ** (k + 1); qd = 3 ** k; idx = np.arange(law.size); pk = 3 ** k
        Y = idx % pk; D = idx // pk; base = 1 + 3 * Y; new = np.zeros(q * qd)
        for i, x in enumerate(xs):
            np.add.at(new, (hp[i] * base) % q + q * ((int(x) * hm[i] * base + 3 * hp[i] * D) % qd), G[i] * law)
        law = new
    return law, G, G2, xs

def run(r, g, th=0.5, wrong=False):
    M = 3 ** r; h = pow(g, -1, M); m1 = 3 ** (r - 1); m2 = 3 ** (r - 2)
    nu, G, G2, xs = joint_law(r, h, th); L = len(xs)
    idx = np.arange(nu.size); Y = idx % m1; D = idx // m1
    # pair weights by Delta mod L (a - b), off-diagonal only
    w = np.zeros(L)
    for i in range(L):
        w[(i - np.arange(L)) % L] += G[i] * G
    w[0] -= G2.sum()
    nuF = np.fft.fft2(nu.reshape(m2, m1))   # axes: [D-frequency, Y-frequency]
    fp = 0.0; parts = np.zeros(3); Jv = np.zeros(r - 2)
    kD = np.arange(m2); vD = np.array([0 if k == 0 else 99 for k in kD])
    for k in range(1, m2):
        t, v = k, 0
        while t % 3 == 0: t //= 3; v += 1
        vD[k] = v                                  # v3 of the D-frequency: v = 0 sees the finest digit of Y', v = r-3 only Y' mod 3   # zero, V, J (in units of f')
    for dl in range(0, L, 6):
        if w[dl] == 0: continue
        hd = pow(h, dl, M); hd1 = pow(h, dl - 1, M)
        Yn = ((hd * (1 + 3 * Y) - 1) // 3) % m1      # exact: hd = 1 mod 9
        Dn = (hd * D + (0 if wrong else (dl // 3) * hd1 * (1 + 3 * Y))) % m2
        u = nu[Yn + m1 * Dn]
        C = float(nu @ u)
        uF = np.fft.fft2(u.reshape(m2, m1)); prod = (np.conj(nuF) * uF).real / nu.size
        assert abs(prod.sum() - C) < 1e-12 * max(1, C) + 1e-15
        z = prod[0, 0]; V = prod[0, 1:].sum(); J = prod[1:, :].sum()
        fp += M * w[dl] * C; parts += M * w[dl] * np.array([z, V, J])
        for v in range(r - 2): Jv[v] += M * w[dl] * prod[vD == v, :].sum()
    fa, f6, W6 = fsplit(r, h, th)
    unit = 27 * W6 * 3.0 ** -r
    print(f"r={r} g={g}: f'={fp:.6e} e371={fa:.6e} diff={abs(fp-fa):.1e} | R={fp/unit:.3f} = "
          f"{parts[0]/unit:.3f} (xi=0) + {parts[1]/unit:+.3f} (value V) + {parts[2]/unit:+.3f} (jet J)", flush=True)
    print("   J by v3(xi_D):", " ".join(f"v{v}:{Jv[v]/unit:+.3f}" for v in range(r - 2)), flush=True)

if __name__ == "__main__":
    r = int(sys.argv[1])
    if "--wrong" in sys.argv: run(r, int(sys.argv[2]), wrong=True); sys.exit()
    for g in sys.argv[2:]: run(r, int(g))
