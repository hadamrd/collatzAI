"""Exp 13: stationary measure of the limit chain of the Krasikov-Lagarias system.

On U = {y in Z_3 : y = 2 mod 3}:  y -> y/4 (p1),  (3y+2)/4 (p2),  (3y+1)/2 (p3),
with  g(lam) = lam^-2 + (lam^(alpha-2) + lam^(alpha-1))/3,  p1 = lam^-2/g,  p2 = lam^(alpha-2)/(3g),  p3 = lam^(alpha-1)/(3g).
At lam = 2: (p1, p2, p3) = (1/4, 1/4, 1/2).  All maps are well defined mod 3^n, so the projection of the
stationary measure nu to residues mod 3^n is the stationary law of the finite chain (exact).
Density of nu on a class r mod 3^n:  d_n(r) = 3^(n-1) * nu(r).  Reduction (paper/LOG.md): continuous density bounded
below for lam near 2  =>  lambda_k -> 2  =>  pi_a(x) >= x^(1-eps).  We report min/max of d_n as n grows.
Low memory: n <= 12 (177,147 states).
"""
import sys, os, math, json
import numpy as np

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
ALPHA = math.log2(3)


def probs(lam):
    g = lam ** -2 + (lam ** (ALPHA - 2) + lam ** (ALPHA - 1)) / 3
    return lam ** -2 / g, lam ** (ALPHA - 2) / (3 * g), lam ** (ALPHA - 1) / (3 * g)


def stationary(n, lam=2.0, iters=200000, tol=1e-15):
    N = 3 ** n
    y = 3 * np.arange(N // 3, dtype=np.int64) + 2           # states y = 2 mod 3, index (y-2)/3
    inv4, inv2 = pow(4, -1, N), pow(2, -1, N)
    t1 = (y * inv4) % N
    t2 = ((3 * y + 2) * inv4) % N
    t3 = ((3 * y + 1) * inv2) % N
    i1, i2, i3 = (t1 - 2) // 3, (t2 - 2) // 3, (t3 - 2) // 3
    p1, p2, p3 = probs(lam)
    nu = np.full(N // 3, 3.0 / N)
    for it in range(iters):
        new = np.zeros_like(nu)
        np.add.at(new, i1, p1 * nu); np.add.at(new, i2, p2 * nu); np.add.at(new, i3, p3 * nu)
        if np.abs(new - nu).sum() < tol:
            nu = new; break
        nu = new
    d = nu * (N // 3)
    return d, it


def main():
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 11
    rows = []
    for lam in (2.0, 1.95, 1.9):
        print(f"lambda = {lam}: (p1,p2,p3) = {tuple(round(p, 4) for p in probs(lam))}")
        for n in range(2, nmax + 1):
            d, it = stationary(n, lam)
            q = np.percentile(d, [0.1, 1, 50, 99, 99.9])
            amin = int(3 * np.argmin(d) + 2); amax = int(3 * np.argmax(d) + 2)
            rows.append(dict(lam=lam, n=n, min=float(d.min()), max=float(d.max()), q=q.tolist(), argmin=amin, argmax=amax))
            print(f"  n={n:>2} states={3 ** (n - 1):>7}  density min {d.min():.4f}  max {d.max():.4f}  "
                  f"q0.1% {q[0]:.4f}  median {q[2]:.4f}  q99.9% {q[4]:.4f}   argmin y={amin}  argmax y={amax}  (iters {it})",
                  flush=True)
    json.dump(rows, open(os.path.join(HERE, 'data', 'e13_results.json'), 'w'), indent=1)


if __name__ == '__main__':
    main()
