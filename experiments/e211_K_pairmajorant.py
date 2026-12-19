"""e211_K_pairmajorant.py -- route K (bet1prime_K.md).

Compares, for primitive xi mod 3^m:
  chi_m(xi)  = E e(xi Y / 3^m)                        (exact recursion over one letter)
  F_m(xi)    = sum_b P(b) |T_m(xi, b-1)| F_{m-2}(xi 2^-b mod 3^{m-2})   (pair majorant)
where P(b) = (b-1)(1-th)^2 th^(b-2) is the law of a1+a2 and
  T_m(xi, L) = (1/L) sum_{u=1}^{L} e(xi 2^-u / 3^m).
Fact (PROVED in bet1prime_K.md, Lemma K1): |chi_m(xi)| <= F_m(xi).
F is the best bound that Tao's pair decoupling + the triangle inequality can give.
Also prints rho_m = max_xi sum_b P(b)|T_m(xi,b-1)| (one-pair sup factor; the wedge drives it to 1).
Truncation: letters a <= Amax, pair sums b <= Bmax; the neglected mass is added to F (keeps F an upper bound)
and reported for chi.
Usage: python e211_K_pairmajorant.py J theta [theta ...]
"""
import sys
import numpy as np

TWO_PI_I = 2j * np.pi


def run(J, th):
    tol = 1e-14
    # letter truncation for chi
    Amax = int(np.ceil(np.log(tol) / np.log(th))) + 1
    # pair-sum truncation for F: tail sum_{b>B} P(b) < tol
    B = 2
    tail = 1.0
    while True:
        tail -= (B - 1) * (1 - th) ** 2 * th ** (B - 2)
        if tail < tol:
            break
        B += 1
    Bmax = B
    pa = (1 - th) * th ** np.arange(Amax)            # pa[a-1] = P(a)
    chi = {0: np.ones(1, dtype=np.complex128)}
    F = {0: np.ones(1)}
    out = []
    for m in range(1, J + 1):
        q = 3 ** m
        inv2 = pow(2, -1, q)
        eta = np.arange(q, dtype=np.int64)
        # ---- exact chi recursion (one letter)
        w = eta.copy()
        acc = np.zeros(q, dtype=np.complex128)
        prev = chi[m - 1]
        qm1 = 3 ** (m - 1)
        for a in range(1, Amax + 1):
            w = (w * inv2) % q
            acc += pa[a - 1] * np.exp(TWO_PI_I * w / q) * prev[w % qm1]
        chi[m] = acc
        # ---- pair majorant
        if m == 1:
            # single last letter: |sum_a p_a e(eta 2^-a / 3)|
            F[1] = np.abs(chi[1])
        else:
            qm2 = 3 ** (m - 2)
            prevF = F[m - 2]
            w = eta.copy()
            C = np.zeros(q, dtype=np.complex128)
            accF = np.zeros(q)
            acc1 = np.zeros(q)
            tailmass = 1.0
            for b in range(2, Bmax + 1):
                # C currently = sum_{u=1}^{b-2}; add u = b-1
                w = (w * inv2) % q                       # w = eta 2^-(b-1)
                C += np.exp(TWO_PI_I * w / q)
                wb = (w * inv2) % q                      # eta 2^-b
                Pb = (b - 1) * (1 - th) ** 2 * th ** (b - 2)
                Tabs = np.abs(C) / (b - 1)
                accF += Pb * Tabs * prevF[wb % qm2]
                acc1 += Pb * Tabs
                tailmass -= Pb
            F[m] = accF + max(tailmass, 0.0)
            rho = (acc1 + max(tailmass, 0.0))[eta % 3 != 0].max()
        units = (np.arange(q) % 3) != 0
        Mchi = np.abs(chi[m][units]).max()
        MF = F[m][units].max()
        argF = int(np.arange(q)[units][F[m][units].argmax()])
        out.append((m, Mchi, MF, rho if m >= 2 else float('nan'), argF))
        # free memory of levels no longer needed
        for k in list(chi):
            if k < m - 1:
                del chi[k]
        for k in list(F):
            if k < m - 2:
                del F[k]
    return out, Amax, Bmax


def main():
    J = int(sys.argv[1])
    ths = [float(t) for t in sys.argv[2:]]
    for th in ths:
        out, Amax, Bmax = run(J, th)
        print(f"theta={th}  Amax={Amax} Bmax={Bmax}")
        print(" m   max|chi|     maxF        rho_m(1-pair sup)  argmaxF  log2(argF)-m*log2(3)")
        for (m, Mc, MF, rho, arg) in out:
            d = np.log2(arg) - m * np.log2(3) if arg > 0 else float('nan')
            print(f"{m:2d}  {Mc:.4e}  {MF:.4e}  {rho:.6f}  {arg:9d}  {d:+.2f}")
        # local rates over two levels (pairs) for F, one level for chi
        print(" local rates c = -log(M_m/M_{m-2})/2:")
        for i in range(2, len(out)):
            m = out[i][0]
            cchi = -np.log(out[i][1] / out[i - 2][1]) / 2
            cF = -np.log(out[i][2] / out[i - 2][2]) / 2
            print(f"   m={m:2d}  c_chi={cchi:.3f}  c_F={cF:.3f}")
        sys.stdout.flush()


if __name__ == "__main__":
    main()
