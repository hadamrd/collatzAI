"""Exp 11: Krasikov-Lagarias difference-inequality LP  L_k^NT(lambda)  solved by nonlinear Perron-Frobenius
power iteration, to push k beyond the published k = 11  (pi_a(x) >= x^0.84175, lambda_11 = 1.7922310).

Source: Krasikov & Lagarias, Acta Arith. 109 (2003), arXiv:math/0205002, Prop. 2.1, LP (2.7)-(2.14), Thm 2.2.
Variables c_m, m in [3^k] = {m mod 3^k : m = 2 mod 3};  aux a_{m'} = min(c_{m'}, c_{m'+3^{k-1}}, c_{m'+2*3^{k-1}}).
   m = 2 (9):  c_m <= lam^-2 c_{4m} + lam^(alpha-2) a_{(4m-2)/3}
   m = 5 (9):  c_m <= lam^-2 c_{4m}
   m = 8 (9):  c_m <= lam^-2 c_{4m} + lam^(alpha-1) a_{(2m-1)/3}
F_lam(c) := right-hand sides; F is monotone, 1-homogeneous, concave.  Feasible  <=>  exists c > 0 with c <= F(c)
(Collatz-Wielandt).  Certificate: a vector c > 0 with min_m F(c)_m / c_m >= 1.  Then Thm 2.2 gives
pi_a(x) >= x^{log2 lam} for large x.
Usage: e11_kl_powerit.py kmin kmax
"""
import sys, os, math, json, time
import numpy as np

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
ALPHA = math.log2(3)


def build(k):
    N = 3 ** k
    n = N // 3                                  # number of classes m = 3i+2
    m = 3 * np.arange(n, dtype=np.int64) + 2
    idx4 = (((4 * m) % N) - 2) // 3             # index of 4m
    r9 = m % 9
    Nk1 = N // 3                                 # 3^(k-1)
    # aux index: m' in [3^(k-1)], m' = 3j+2, j < 3^(k-2); its lifts m', m'+3^(k-1), m'+2*3^(k-1) mod 3^k
    nk1 = Nk1 // 3
    mp = 3 * np.arange(nk1, dtype=np.int64) + 2
    lifts = np.stack([(mp + t * Nk1 - 2) // 3 for t in range(3)])   # indices into c
    sel2 = np.nonzero(r9 == 2)[0]; sel8 = np.nonzero(r9 == 8)[0]
    aux2 = ((((4 * m[sel2] - 2) // 3) % Nk1) - 2) // 3
    aux8 = ((((2 * m[sel8] - 1) // 3) % Nk1) - 2) // 3
    return dict(n=n, idx4=idx4, lifts=lifts, sel2=sel2, sel8=sel8, aux2=aux2, aux8=aux8)


def F(c, S, lam):
    a = np.minimum(np.minimum(c[S['lifts'][0]], c[S['lifts'][1]]), c[S['lifts'][2]])
    out = c[S['idx4']] * lam ** -2
    out[S['sel2']] += lam ** (ALPHA - 2) * a[S['aux2']]
    out[S['sel8']] += lam ** (ALPHA - 1) * a[S['aux8']]
    return out


def spectral(S, lam, c=None, iters=4000, tol=1e-13):
    c = np.ones(S['n']) if c is None else c.copy()
    lo = hi = None
    for it in range(iters):
        f = F(c, S, lam)
        ratio = f / c
        lo, hi = ratio.min(), ratio.max()
        c = f / f.max()
        if hi - lo < tol * hi:
            break
    return lo, hi, c, it


def solve_k(k, lam0=1.5, c0=None):
    S = build(k)
    if c0 is not None and len(c0) * 3 == S['n']:
        c0 = np.tile(c0, 3)                       # lift solution from k-1 (c_{m + j 3^(k-1)} := c_m)
    c = c0
    lo_l, hi_l = lam0 - 0.02, 2.0
    # bisection on lambda using certified lower Collatz-Wielandt ratio
    best = None
    for step in range(40):
        lam = 0.5 * (lo_l + hi_l)
        lo, hi, c_new, it = spectral(S, lam, c)
        if lo >= 1.0:                              # certificate: F(c) >= c  => feasible
            lo_l, best, c = lam, (lam, c_new.copy(), lo, hi), c_new
        elif hi < 1.0:                             # spectral radius < 1 (upper CW bound) => infeasible
            hi_l, c = lam, c_new
        else:                                      # undecided: refine iterations
            lo2, hi2, c_new, it = spectral(S, lam, c_new, iters=40000)
            if lo2 >= 1.0:
                lo_l, best, c = lam, (lam, c_new.copy(), lo2, hi2), c_new
            else:
                hi_l, c = lam, c_new
        if hi_l - lo_l < 1e-8:
            break
    return S, best, hi_l


def main():
    kmin, kmax = int(sys.argv[1]), int(sys.argv[2])
    published = {2: 1.3534010, 3: 1.5275960, 4: 1.6122870, 5: 1.6627590, 6: 1.6944520, 7: 1.7201900,
                 8: 1.7449630, 9: 1.7615320, 10: 1.7771270, 11: 1.7922310}
    rows, c_prev, lam_prev = [], None, 1.3
    for k in range(kmin, kmax + 1):
        t0 = time.time()
        S, best, upper = solve_k(k, lam_prev, c_prev)
        lam, c, lo, hi = best
        cmax = float(c.max() / c.min())
        # independent re-check of the certificate at the certified lambda
        f = F(c, S, lam)
        cert = float((f / c).min())
        row = dict(k=k, lam_cert=lam, lam_upper=upper, gamma=math.log2(lam), cert_min_ratio=cert, Cmax=cmax,
                   published=published.get(k), secs=time.time() - t0)
        rows.append(row)
        print(f"k={k:>2} vars={S['n']:>9,}  lambda in [{lam:.7f}, {upper:.7f}]  gamma={math.log2(lam):.5f}  "
              f"min F(c)/c={cert:.12f}  Cmax={cmax:9.2f}  published={published.get(k)}  ({time.time() - t0:.0f}s)",
              flush=True)
        c_prev, lam_prev = c, lam
        json.dump(rows, open(os.path.join(HERE, 'data', f'e11_kl_{kmin}_{kmax}.json'), 'w'), indent=1)
        np.save(os.path.join(HERE, 'data', f'e11_c_k{k}.npy'), c.astype(np.float64))


if __name__ == '__main__':
    main()
