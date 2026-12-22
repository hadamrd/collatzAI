"""e375: statement audit for lean/BetLayerFourier.lean (layer_parseval, low_parseval).

Lean: for g = 2 mod 3, kappa_{n+1}(x) = law_{n+1}(unlog_{n+1} x) on ZMod 3^{n+1}, unlog(x) = (4^x.val mod 3^{n+2}) // 3,
  sum_{3 !| k} |F kappa_{n+1}(k)|^2 = Q_{n+1} - Q_n,   sum_{3 | k} |F kappa_{n+1}(k)|^2 = Q_n,
with F f(k) = sum_j e(-jk/N) f(j) (unnormalized), Q_m = 3^m sum_y law_m(y)^2.
(1) EXACT law (fractions; normalized finite geometric letters a = 1..L, so the marginals are exact), DFT in mpmath
    (40 digits): both identities, g in {2, 5, 8, 26, 80}, n+1 <= 6, theta in {1/2, 3/5}.
(2) FLOAT infinite geometric law (letters truncated at 400): theta in {0.3, 0.51, 0.8}, n+1 <= 8.
WRONG variants (each must fail somewhere): (a) 9 !| k in place of 3 !| k; (b) a random bijection in place of unlog
(coordinates not compatible with reduction mod 3^n); (c) Q_{n+1} - Q_{n-1} as right-hand side.
NOTE: raw coordinates (kappa = law itself) also satisfy the identity (any coordinate map compatible with reduction
does); printed as an information line, not a wrong variant.
(3) lean/BetLayerPoisson.lean, layer_poisson: delta_{n+2} = sum_{3 !| k} W(e(k ell/N)) |F kappa_{n+1}(k)|^2, N = 3^{n+1},
    ell = log_4 g^2 mod N, W(z) = 3(1-theta)^2(1+theta^2)/|1-theta^2 z|^2; float infinite law, theta in {0.3, 0.51, 0.8}.
    WRONG variants: (d) ell+1; (e) all k (gives Q_{n+2}, not delta); (f) raw coordinates (here the log coordinates
    matter: must fail).
Usage: python e375_layer_parseval_audit.py
"""
from fractions import Fraction as F
import numpy as np, mpmath as mp, random
mp.mp.dps = 40
random.seed(5)


def law_exact(g, m, th, L):
    Z = sum(th ** (a - 1) for a in range(1, L + 1)); P = {a: th ** (a - 1) / Z for a in range(1, L + 1)}
    mu = {0: F(1)}
    for lev in range(1, m + 1):
        M = 3 ** lev; new = {}
        for y, w in mu.items():
            for a, p in P.items():
                x = (1 + 3 * y) * pow(g, -a, M) % M
                new[x] = new.get(x, F(0)) + p * w
        mu = new
    return [mu.get(x, F(0)) for x in range(3 ** m)]


def law_float(g, m, th, A=400):
    mu = np.array([1.0])
    for lev in range(1, m + 1):
        M = 3 ** lev; base = (1 + 3 * np.arange(3 ** (lev - 1))) % M; new = np.zeros(M); gi = pow(g, -1, M); ga = 1
        for a in range(1, A + 1):
            ga = ga * gi % M; np.add.at(new, base * ga % M, (1 - th) * th ** (a - 1) * mu)
        mu = new
    return mu


def unlog(m):
    return [pow(4, x, 3 ** (m + 1)) // 3 for x in range(3 ** m)]


def spec_mp(f):
    N = len(f); fm = [mp.mpf(v.numerator) / v.denominator if isinstance(v, F) else mp.mpf(v) for v in f]
    out = []
    for k in range(N):
        s = mp.fsum(mp.expj(-2 * mp.pi * j * k / N) * fm[j] for j in range(N) if fm[j] != 0)
        out.append(abs(s) ** 2)
    return out


def Q(law, m):
    return 3 ** m * sum(v * v for v in law)


fails = 0; worst = 0; wrong = {'a': 0, 'b': 0, 'c': 0}; raw_err = 0
for th in [F(1, 2), F(3, 5)]:
    for g in [2, 5, 8, 26, 80]:
        for m in range(2, 7):  # m = n+1
            lm, lp = law_exact(g, m, th, 8), law_exact(g, m - 1, th, 8)
            ul = unlog(m); assert sorted(ul) == list(range(3 ** m))
            S = spec_mp([lm[ul[x]] for x in range(3 ** m)])
            hi = mp.fsum(S[k] for k in range(3 ** m) if k % 3); lo = mp.fsum(S[k] for k in range(3 ** m) if k % 3 == 0)
            Qm, Qp = Q(lm, m), Q(lp, m - 1)
            e = max(abs(hi - (mp.mpf(Qm.numerator) / Qm.denominator - mp.mpf(Qp.numerator) / Qp.denominator)),
                    abs(lo - mp.mpf(Qp.numerator) / Qp.denominator))
            worst = max(worst, e); fails += e > 1e-30
            d = mp.mpf((Qm - Qp).numerator) / (Qm - Qp).denominator
            wrong['a'] = max(wrong['a'], abs(mp.fsum(S[k] for k in range(3 ** m) if k % 9) - d))
            perm = list(range(3 ** m)); random.shuffle(perm)
            Sb = spec_mp([lm[perm[x]] for x in range(3 ** m)])
            wrong['b'] = max(wrong['b'], abs(mp.fsum(Sb[k] for k in range(3 ** m) if k % 3) - d))
            if m >= 3:
                lpp = law_exact(g, m - 2, th, 8); Qpp = Q(lpp, m - 2)
                wrong['c'] = max(wrong['c'], abs(hi - mp.mpf((Qm - Qpp).numerator) / (Qm - Qpp).denominator))
            if m <= 4:
                Sr = spec_mp(lm); raw_err = max(raw_err, abs(mp.fsum(Sr[k] for k in range(3 ** m) if k % 3) - d))
print(f'(1) exact law: max error {mp.nstr(worst, 3)}, failures {fails}')
print(f'    wrong variants (max error, must be >> 0): 9!|k {mp.nstr(wrong["a"], 3)}; random coords {mp.nstr(wrong["b"], 3)}; Q_(n+1)-Q_(n-1) {mp.nstr(wrong["c"], 3)}')
print(f'    info: raw coordinates also satisfy it, error {mp.nstr(raw_err, 3)}')
w2 = 0
for th in [0.3, 0.51, 0.8]:
    for g in [2, 5, 26, 3 ** 7 - 1]:
        for m in range(2, 9):
            lm, lp = law_float(g, m, th), law_float(g, m - 1, th); ul = np.array(unlog(m))
            S = np.abs(np.fft.fft(lm[ul])) ** 2; k = np.arange(3 ** m)
            w2 = max(w2, abs(S[k % 3 != 0].sum() - (Q(lm, m) - Q(lp, m - 1))) / Q(lm, m), abs(S[k % 3 == 0].sum() - Q(lp, m - 1)) / Q(lm, m))
print(f'(2) infinite law (float): max relative error {w2:.1e} (theta 0.3/0.51/0.8, g in 2,5,26,3^7-1, n+1 <= 8)')

ties = []; w3 = 0; wv = {'d': 1e9, 'e': 1e9, 'f': 1e9}
for th in [0.3, 0.51, 0.8]:
    for g in [2, 5, 26, 3 ** 7 - 1]:
        for m in range(2, 8):  # m = n+1
            N = 3 ** m; lm, l2, l1 = law_float(g, m, th), law_float(g, m + 1, th), law_float(g, m - 1, th)
            ul = np.array(unlog(m)); logs = {int(v): i for i, v in enumerate(pow(4, x, 3 ** (m + 1)) for x in range(N))}
            ell = logs[g * g % 3 ** (m + 1)]; k = np.arange(N)
            Wf = lambda e: 3 * (1 - th) ** 2 * (1 + th ** 2) / np.abs(1 - th ** 2 * np.exp(2j * np.pi * k * e / N)) ** 2
            S = np.abs(np.fft.fft(lm[ul])) ** 2; Sraw = np.abs(np.fft.fft(lm)) ** 2; hi = k % 3 != 0
            d2 = Q(l2, m + 1) - Q(lm, m)
            r = abs((Wf(ell) * S)[hi].sum() - d2) / d2
            if r > w3: w3, arg = r, (th, g, m, d2, Q(l2, m + 1))
            if (3 * ell) % N == 0:
                ties.append((g, m)); continue  # W constant on the layer: raw coordinates tie (vacuous case)
            wv['d'] = min(wv['d'], abs((Wf(ell + 1) * S)[hi].sum() - d2) / d2 if m >= 3 else 1e9)
            wv['e'] = min(wv['e'], abs((Wf(ell) * S).sum() - d2) / d2)
            wv['f'] = min(wv['f'], abs((Wf(ell) * Sraw)[hi].sum() - d2) / d2 if m >= 3 else 1e9)
print(f'(3) layer_poisson (float): max relative error {w3:.1e} at (theta, g, n+1, delta, Q) = {arg}')
print(f'    excluded from wrong variants (3 ell = 0 mod N, W constant on the layer): {ties}')
print(f'    wrong variants (MIN relative error over cases, must be >> 0): ell+1 {wv["d"]:.2e}; all k {wv["e"]:.2e}; raw coords {wv["f"]:.2e}')
