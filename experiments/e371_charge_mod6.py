"""e371: Split e349's charged coefficient f'_r by first-letter difference mod 6.
Claim (PROVED paper, r >= 2): a charged pair has a - b = 0 mod 6. So the part with a-b != 0 mod 6 must vanish.
Usage: python e371_charge_mod6.py THETA RMAX   (e.g. 0.5 6; ~2 min)
Then compare f'_r with the 'equidistributed twisted correlation' prediction 27 * W6 * 3^(-r):
R_r = f'_r / (27 W6 3^-r), W6 = sum_{a != b, a = b mod 6} P_a P_b."""
import sys, numpy as np, glob
fn = glob.glob("/home/criteo/work/collatzAI/experiments/e349_*.py")[0]
src = open(fn).read().split("\ndef fprime")[0]; ns = {}; exec(src, ns)
def fsplit(r, h0, th):
    P = 3 ** r; mod_d = 3 ** (r - 1); L = 2 * 3 ** (r - 1)
    xs = np.arange(1, L + 1)
    G = (1 - th) * th ** (xs - 1) / (1 - th ** L); G2 = (1 - th) ** 2 * th ** (2 * (xs - 1)) / (1 - th ** (2 * L))
    law = np.ones(1); k = 0
    hp = [pow(h0, int(x), 3 ** r) for x in xs]; hm = [pow(h0, int(x) - 1, 3 ** r) for x in xs]
    def step(law, k, final=False):
        q = 3 ** (k + 1); qd = (3 ** k) if not final else mod_d
        idx = np.arange(law.size); pk = 3 ** k; Y = idx % pk; D = idx // pk; base = 1 + 3 * Y
        return [(hp[i] * base) % q + q * ((int(x) * hm[i] * base + 3 * hp[i] * D) % qd) for i, x in enumerate(xs)], q * qd
    for _ in range(r - 1):
        tg, n = step(law, k); new = np.zeros(n)
        for i in range(len(xs)): np.add.at(new, tg[i], G[i] * law)
        law = new; k += 1
    tg, n = step(law, k, final=True)
    tot = {c: np.zeros(n) for c in range(6)}; diag = {c: 0.0 for c in range(6)}
    for i, x in enumerate(xs):
        nu = np.bincount(tg[i], weights=law, minlength=n); c = int(x) % 6
        tot[c] += G[i] * nu; diag[c] += G2[i] * float(nu @ nu)
    alltot = sum(tot.values())
    f_all = P * (float(alltot @ alltot) - sum(diag.values()))
    f6 = P * sum(float(tot[c] @ tot[c]) - diag[c] for c in range(6))
    W6 = sum(G[xs % 6 == c].sum() ** 2 for c in range(6)) - G2.sum()
    return f_all, f6, W6
th = float(sys.argv[1]); RMAX = int(sys.argv[2])
for r in range(2, RMAX + 1):
    reps = [g for g in range(3 ** (r - 1)) if g % 3 == 2 and (r < 3 or (g + 1) % 9)]
    rows = [fsplit(r, pow(g0, -1, 3 ** r), th) for g0 in reps]
    fa = np.array([x[0] for x in rows]); f6 = np.array([x[1] for x in rows]); W6 = rows[0][2]
    R = fa / (27 * W6 * 3.0 ** -r)
    print(f"r={r} shell1 cosets={len(reps)}  max|f_all - f_6| = {np.abs(fa - f6).max():.2e}  W6={W6:.5f}  "
          f"R: mean={R.mean():.3f} med={np.median(R):.3f} max={R.max():.3f}", flush=True)
