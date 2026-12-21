"""e282: statement audit for experiments/lean/BetLayerProduct.lean (layer product law, resolvent form).

Claim (LEAN statements mirrored here, infinite geometric letters P(a) = (1-th) th^(a-1), g = 2 mod 3, 0 <= th < 1):
  f_m = law of Y_g mod 3^m (index = residue y < 3^m; e260 `level_laws`, confirmed = lawInf by e277).
  hv:        h(y) = f_{n+1}(y) - f_n(y mod 3^n)/3,  y < 3^{n+1}.
  hv_orth:   sum_y h(y) G(y mod 3^n) = 0 for all G   <=>  every fibre sum of h vanishes.
  delta_layer:       Q_{n+1} - Q_n = 3^{n+1} ||h||^2.
  Ov:        (O u)(y) = sum_{a odd} P(a) u(T_{a//2} y) at level m = n+1, T_c(y) = (g^{2c}(3y+1) mod 3^{m+1}) // 3.
  Ov_orth:   O h has vanishing fibre sums.
  delta_layer_succ:  Q_{n+2} - Q_{n+1} = 3^{n+2} (1+th^2) ||O h||^2.
Check: float64, g in {2, 5, 8, 11, 26, 17, 53}, th in {0, 0.3, 0.5, 0.6}, n = 0..5; O by the literal odd-letter
  series truncated at a < 400. Controls: the banked resolvent identity Q_{m+1} = 3^{m+1}(1+th^2)||O_m f_m||^2
  (BetGeomResInf) and the paper sec. 6 Poisson-metric Rayleigh quotient lambda_k (Fourier layer of the discrete-log
  law, e260 conventions), to test that delta_{n+2}/delta_{n+1} is lambda_k with k = n+1 (the docstring's reading).
Wrong variants (must fail):
  W1  h without the 1/3 (h' = f_{n+1} - f_n(y mod 3^n)) in delta_layer;
  W2  O applied to f_{n+1} instead of h in delta_layer_succ (this gives Q_{n+2}, not the increment);
  W3  factor (1+th) instead of (1+th^2) (coincides at th = 0 only, where both factors are 1);
  W4  even letters instead of odd in O (gives th^2 times the right answer; coincides at no th in [0,1) since
      delta > 0, but at th = 0 even letters give 0);
  W5  index shift: delta_{n+2}/delta_{n+1} compared with the sec. 6 lambda_{k} at k = n instead of k = n+1
      (coincides when th = 0, every lambda = 3, and when g^2 = 1 mod 3^{n+2}, i.e. U = I on both layers so
      lambda_n = lambda_{n+1} = 3 rho0 = 3(1+th^2)/(1+th)^2, the g = -1 barrier; the script lists these).
Usage: python e282_layer_product_audit.py
"""
import numpy as np
from e260_poisson_identity import level_laws

AMAX = 400


def Oop(u, g, m, th, parity=1):
    """Literal series sum_{a<AMAX, a = parity mod 2, a>=1} P(a) u(T_{a//2} y) at level m (len(u) = 3^m)."""
    M3 = 3 ** (m + 1)
    y = np.arange(3 ** m, dtype=np.int64)
    out = np.zeros(3 ** m)
    for a in range(1, AMAX):
        if a % 2 != parity:
            continue
        c = a // 2
        T = (pow(g, 2 * c, M3) * (3 * y + 1) % M3) // 3
        out += (1 - th) * th ** (a - 1) * u[T]
    return out


def lam_sec6(laws, g, th, k):
    """sec. 6 lambda_k = <v_k, W v_k>/||v_k||^2 on the order-3^k Fourier layer of the dlog law of f_k."""
    M, N = 3 ** (k + 1), 3 ** k
    dlog = np.empty(M, dtype=np.int64)
    p = 1
    for j in range(N):
        dlog[p] = j
        p = (p * 4) % M
    y = np.arange(N)
    kappa = np.zeros(N)
    np.add.at(kappa, dlog[(1 + 3 * y) % M], laws[k])
    spec = np.abs(np.fft.fft(kappa)) ** 2
    ell = dlog[(g * g) % M]
    xi = np.arange(N)
    z = np.exp(2j * np.pi * xi * ell / N)
    A2 = 3 * (1 - th) / (1 + th)
    W = A2 * (1 - th ** 4) / np.abs(1 - th ** 2 * z) ** 2
    lay = xi % 3 != 0
    return np.sum(W[lay] * spec[lay]) / np.sum(spec[lay])


def main():
    gs = [2, 5, 8, 11, 26, 17, 53]
    ths = [0.0, 0.3, 0.5, 0.6]
    NMAX = 5
    worst = dict(orth=0, Oorth=0, res=0, dl=0, dls=0, lam=0)
    wmin = dict(W1=np.inf, W2=np.inf, W3=np.inf, W4=np.inf, W5=np.inf)
    w3_th0 = 0.0
    w5_coinc = []
    count = 0
    for g in gs:
        assert g % 3 == 2
        for th in ths:
            laws = level_laws(g, th, NMAX + 2)
            Q = [3 ** m * np.sum(laws[m] ** 2) for m in range(NMAX + 3)]
            for m in range(NMAX + 2):  # control: banked resolvent identity
                Qr = 3 ** (m + 1) * (1 + th ** 2) * np.sum(Oop(laws[m], g, m, th) ** 2)
                worst['res'] = max(worst['res'], abs(Qr - Q[m + 1]) / Q[m + 1])
            lam_prev = None
            for n in range(NMAX + 1):
                f1, f0 = laws[n + 1], laws[n]
                yy = np.arange(3 ** (n + 1))
                lift = f0[yy % 3 ** n]
                h = f1 - lift / 3
                fib = np.zeros(3 ** n); np.add.at(fib, yy % 3 ** n, h)
                worst['orth'] = max(worst['orth'], np.abs(fib).max())
                Oh = Oop(h, g, n + 1, th)
                fibO = np.zeros(3 ** n); np.add.at(fibO, yy % 3 ** n, Oh)
                worst['Oorth'] = max(worst['Oorth'], np.abs(fibO).max())
                d1 = Q[n + 1] - Q[n]
                d2 = Q[n + 2] - Q[n + 1]
                worst['dl'] = max(worst['dl'], abs(3 ** (n + 1) * np.sum(h ** 2) - d1) / d1)
                rhs2 = 3 ** (n + 2) * (1 + th ** 2) * np.sum(Oh ** 2)
                worst['dls'] = max(worst['dls'], abs(rhs2 - d2) / d2)
                # wrong variants
                wmin['W1'] = min(wmin['W1'], abs(3 ** (n + 1) * np.sum((f1 - lift) ** 2) - d1) / d1)
                wmin['W2'] = min(wmin['W2'], abs(3 ** (n + 2) * (1 + th ** 2) * np.sum(Oop(f1, g, n + 1, th) ** 2) - d2) / d2)
                e3 = abs(3 ** (n + 2) * (1 + th) * np.sum(Oh ** 2) - d2) / d2
                if th == 0.0:
                    w3_th0 = max(w3_th0, e3)
                else:
                    wmin['W3'] = min(wmin['W3'], e3)
                Oe = Oop(h, g, n + 1, th, parity=0)
                wmin['W4'] = min(wmin['W4'], abs(3 ** (n + 2) * (1 + th ** 2) * np.sum(Oe ** 2) - d2) / d2)
                # sec. 6 lambda: ratio delta_{n+2}/delta_{n+1} vs lambda_{n+1}
                ratio = 3 * (1 + th ** 2) * np.sum(Oh ** 2) / np.sum(h ** 2)
                lam = lam_sec6(laws, g, th, n + 1)
                worst['lam'] = max(worst['lam'], abs(ratio - lam), abs(d2 / d1 - lam))
                if lam_prev is not None:
                    e5 = abs(ratio - lam_prev)
                    if e5 < 1e-9:
                        w5_coinc.append((g, th, n))
                    else:
                        wmin['W5'] = min(wmin['W5'], e5)
                lam_prev = lam
                count += 1
            print(f"g={g:3d} th={th}: Q_1..Q_{NMAX+2} = " + " ".join(f"{q:.5f}" for q in Q[1:]))
    print(f"\n{count} (g, th, n) cases, n = 0..{NMAX}, a < {AMAX}")
    print(f"hv_orth   max |fibre sum h|      = {worst['orth']:.2e}")
    print(f"Ov_orth   max |fibre sum O h|    = {worst['Oorth']:.2e}")
    print(f"control   resolvent identity rel = {worst['res']:.2e}")
    print(f"delta_layer       max rel err    = {worst['dl']:.2e}")
    print(f"delta_layer_succ  max rel err    = {worst['dls']:.2e}")
    print(f"ratio vs sec.6 lambda_(n+1)  max abs err = {worst['lam']:.2e}")
    print("wrong variants (min rel/abs error over cases; must be >> 1e-12):")
    for k, v in wmin.items():
        print(f"  {k}: {v:.3e}")
    print(f"  W3 at th = 0 (expected coincidence, 1+th = 1+th^2 = 1): max err {w3_th0:.1e}")
    print(f"  W5 coincidences (lambda_n = lambda_(n+1) exactly), {len(w5_coinc)} cases: {w5_coinc}")
    print("     expected: th = 0 (point mass, every lambda = 3) and g with g^2 = 1 mod 3^(n+2) (U = I on both")
    print("     layers, lambda = 3 rho0); W5 must fail in every other case (min above).")
    bad5 = [c for c in w5_coinc if not (c[1] == 0.0 or pow(c[0], 2, 3 ** (c[2] + 2)) == 1)]
    ok = not bad5 and max(worst.values()) < 1e-10 and min(wmin.values()) > 1e-6
    print("PASS" if ok else "FAIL")


if __name__ == "__main__":
    main()
