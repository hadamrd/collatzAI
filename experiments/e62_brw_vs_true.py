"""Exp 62: does the SHARED digit (one 3-adic digit of x per generation, I21) give the covering adversary extra power?

Decoupled model (Lagarias-Weiss with the exact local rule): a node of type tau = y mod 3 in {1,2} uses letters
a0 + 2i (a0 = 2 if tau = 1 else 1), i = 0,1,2,...; child_{a+2} = 4 child_a + 1, so child types cycle c0, c0+1, c0+2
(mod 3) and type 0 is dead. In the true tree c0 is fixed by x; here c0 is FRESH uniform per node (independent).
Exact recursion for q_n(tau, L) = P(Lmin_n >= L):
    q_n(tau, L) = (1/3) sum_{c0} prod_{i : (c0+i)%3 != 0} q_{n-1}((c0+i)%3, L - a0(tau) - 2i),   q_0 = [L <= 0].
Prediction for the TRUE max over 3^n residues if roots were independent: largest L with
    (3^n * 2/3) * P(Lmin_n >= L) >= 1   (number of unit residues times tail).
Compare with Exp 48 (exact, all residues): max Lmin_n = 2n+4 (n <= 9), 2n+5 (n = 10..14); mean slope ~1.75.
Usage: python e62_brw_vs_true.py NMAX
"""
import sys
import numpy as np

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 40
LMAX = 3 * NMAX + 20
A0 = {1: 2, 2: 1}
q = {t: (np.arange(LMAX + 1) <= 0).astype(float) for t in (1, 2)}      # q_0(tau, L) = 1 if L <= 0
ETA = 1.641794120772480
print(" n | mean  | median | pred. max over 3^n indep. roots | (pred - eta* n) | true max (Exp 48)")
true_max = {n: 2 * n + 4 for n in range(1, 10)} | {n: 2 * n + 5 for n in range(10, 15)}
for n in range(1, NMAX + 1):
    new = {}
    for tau in (1, 2):
        acc = np.zeros(LMAX + 1)
        for c0 in range(3):
            prod = np.ones(LMAX + 1)
            for i in range(0, LMAX // 2 + 2):
                ct = (c0 + i) % 3
                if ct == 0:
                    continue
                shift = A0[tau] + 2 * i
                if shift > LMAX:
                    break
                prev = np.ones(LMAX + 1)                    # q_{n-1}(ct, L - shift); L - shift <= 0 -> 1
                prev[shift:] = q[ct][:LMAX + 1 - shift]
                prod *= prev
            acc += prod / 3
        new[tau] = acc
    q = new
    tail = (q[1] + q[2]) / 2                                 # root type uniform on {1, 2}
    pmf = tail[:-1] - tail[1:]
    mean = float((np.arange(LMAX) * pmf).sum())
    med = int(np.argmax(tail < 0.5)) - 1
    units = 2 * 3 ** (n - 1)
    ok = np.nonzero(units * tail >= 1)[0]
    pred = int(ok.max()) if len(ok) else -1
    tm = true_max.get(n, "")
    print(f"{n:3d} | {mean:6.2f} | {med:4d} | {pred:4d} | {pred - ETA * n:6.2f} | {tm}")
