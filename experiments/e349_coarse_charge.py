"""e349: the polynomial ("coarse") version of Theorem A_r: is it still strong enough to beat theta* = 0.503973?

Lean-friendly variant of Theorem A_r (bet2prime_outline 5b) in h = g^{-1} coordinates, Y_w(h) = sum_i 3^i h^{S_i}:
for h, h' = h0 mod 3^(r-1), Delta(h) - Delta(h') = (h - h') U with U = Y_w'(h0) - Y_w''(h0) mod 3^(r-1)
(formal derivative; only S_A(h,h') = A h^(A-1) mod 3^(r-1) is used, no exp/log).  Pair (w, w') of r-blocks with
distinct first letters is
  * case (i)  if k = v3(Y_w'(h0) - Y_w''(h0)) < r-1: <= 3^k roots per coset, bounded contribution;
  * case (ii) if not (i) and Y_w(h0) != Y_w'(h0) mod 3^r: no collision at levels >= r;
  * charged'  otherwise (Y equal mod 3^r and Y' equal mod 3^(r-1)): Cauchy-Schwarz, 3^r Q_{m-r}.
f'_r(B) = 3^r * weight(charged') >= f_r(B) (the fine e224 charge, Y' mod 3^r up to the log correction).
Infinite geometric letters handled exactly by folding letters mod L = 2*3^(r-1) (h0^x mod 3^r and x mod 3^(r-1) are
L-periodic).  States (Y mod 3^k, Y' mod 3^(k-1)), recursion Y_{xw} = h^x (1 + 3Y_w), Y'_{xw} = x h^(x-1)(1+3Y_w) + 3h^x Y'_w.
Checks: (a) f'_r >= f_r against the e348 dump; (b) brute force over explicit blocks (letters <= 14, r = 3) vs the
folded recursion truncated the same way; (c) WRONG variant: Y' mod 3^r in place of 3^(r-1) must give f'' < f_r somewhere
(it is not a valid charge).
Usage: python e349_coarse_charge.py THETA RMAX [--dump data/e348_....json]
"""
import sys, json, itertools
import numpy as np


def fprime(r, h0, th, L=None, mod_d=None, letters=None):
    P = 3 ** r
    mod_d = 3 ** (r - 1) if mod_d is None else mod_d
    if letters is None:   # folded infinite letters: classes 1..L with exact class masses
        L = 2 * 3 ** (r - 1)
        xs = np.arange(1, L + 1)
        G = (1 - th) * th ** (xs - 1) / (1 - th ** L)
        G2 = (1 - th) ** 2 * th ** (2 * (xs - 1)) / (1 - th ** (2 * L))
    else:                 # explicit truncated letters 1..letters (for the brute-force control)
        xs = np.arange(1, letters + 1)
        G = (1 - th) * th ** (xs - 1); G2 = G ** 2
    # states: Y mod 3^k, D mod 3^(k-1) (k = current length), index Y + 3^k * D
    law = np.ones(1); k = 0
    hp = [pow(h0, int(x), 3 ** r) for x in xs]; hm = [pow(h0, int(x) - 1, 3 ** r) for x in xs]

    def step(law, k, final=False):
        q = 3 ** (k + 1); qd = (3 ** k) if not final else mod_d
        S = law.size; idx = np.arange(S); pk = 3 ** k
        Y = idx % pk; D = idx // pk
        base = 1 + 3 * Y
        tg = [(hp[i] * base) % q + q * ((int(x) * hm[i] * base + 3 * hp[i] * D) % qd) for i, x in enumerate(xs)]
        return tg, q * qd
    for _ in range(r - 1):
        tg, n = step(law, k); new = np.zeros(n)
        for i in range(len(xs)):
            np.add.at(new, tg[i], G[i] * law)
        law = new; k += 1
    tg, n = step(law, k, final=True)
    tot = np.zeros(n); diag = 0.0
    for i in range(len(xs)):
        nu = np.bincount(tg[i], weights=law, minlength=n)
        tot += G[i] * nu; diag += G2[i] * float(nu @ nu)
    return P * (float(tot @ tot) - diag)


def brute(r, h0, th, K):
    """Direct pair enumeration over r-blocks with letters 1..K (independent of the recursion)."""
    M = 3 ** r; Md = 3 ** (r - 1); cls = {}
    for w in itertools.product(range(1, K + 1), repeat=r):
        S = np.cumsum(w); wt = np.prod([(1 - th) * th ** (x - 1) for x in w])
        Y = sum(3 ** i * pow(h0, int(s), M) for i, s in enumerate(S)) % M
        D = sum(3 ** i * int(s) * pow(h0, int(s) - 1, M) for i, s in enumerate(S)) % Md
        cls.setdefault((Y, D), {}).setdefault(w[0], 0.0)
        cls[(Y, D)][w[0]] += wt
    tot = 0.0
    for d in cls.values():
        s = sum(d.values()); tot += s * s - sum(v * v for v in d.values())
    return M * tot


def main():
    th = float(sys.argv[1]); RMAX = int(sys.argv[2])
    A2 = 3 * (1 - th) / (1 + th); print(f"theta={th}  1-A2={1 - A2:.6e}")
    dump = json.load(open(sys.argv[sys.argv.index('--dump') + 1])) if '--dump' in sys.argv else {}
    # (b) control
    for g0 in (2, 5, 8):
        h0 = pow(g0, -1, 27)
        a = brute(3, h0, th, 10); b = fprime(3, h0, th, letters=10)
        print(f"(b) r=3 g0={g0}: brute {a:.12f} recursion {b:.12f} diff {abs(a - b):.1e}")
    bad = 0; wrong_below = 0
    for r in range(2, RMAX + 1):
        reps = [2] if r == 2 else [g for g in range(3 ** (r - 1)) if g % 3 == 2]
        fs = []; closes = 0
        for g0 in reps:
            h0 = pow(g0, -1, 3 ** r); fp = fprime(r, h0, th); fs.append(fp)
            closes += A2 + fp < 1
            key = f"{r},{g0}"
            if key in dump:
                bad += fp < dump[key][0] - 1e-12
                wrong_below += fprime(r, h0, th, mod_d=3 ** r) < dump[key][0] - 1e-9
        print(f"r={r}: min f' = {min(fs):.6f}  mean f' = {np.mean(fs):.6f}  closing share (coarse) = {closes / len(reps):.4f}", flush=True)
    if dump:
        print(f"(a) f' < f (must be 0): {bad};  (c) wrong variant Y' mod 3^r below f (expected > 0): {wrong_below}")


main()
