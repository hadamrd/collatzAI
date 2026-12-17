"""Exp 28: KL without the min. Z_n = L_lam^n 1, where
   (L c)(m) = lam^-2 c(4m) + [m=2 mod 9] lam^(a-2) c((4m-2)/3) + [m=8 mod 9] lam^(a-1) c((2m-1)/3),  m = 2 mod 3.
Z_n(m) is the lam-weighted size of the depth-n backward tree of the 3-adic root m; it depends on m mod 3^(n+1).
Claim tested: (i) at lam = lam_k (KL-feasible), Z_n >= 1/Cmax_k for all n;  (ii) min Z_n / g^n decays polynomially,
so min Z_n > 1 eventually for lam < 2.  Cheap: n <= 12 (531,441 states)."""
import sys, math, json
import numpy as np
sys.stdout.reconfigure(encoding='utf-8')
A = math.log2(3)

def g(lam): return lam ** -2 + (lam ** (A - 2) + lam ** (A - 1)) / 3

def step(Z, n, lam):
    """Z = Z_{n-1} on classes m = 2 mod 3 mod 3^n (index (m-2)/3)  ->  Z_n on classes mod 3^(n+1)."""
    N = 3 ** (n + 1); Np = 3 ** n
    m = 3 * np.arange(N // 3, dtype=np.int64) + 2
    out = lam ** -2 * Z[((4 * m) % Np - 2) // 3]
    s2 = m % 9 == 2; s8 = m % 9 == 8
    out[s2] += lam ** (A - 2) * Z[(((4 * m[s2] - 2) // 3) % Np - 2) // 3]
    out[s8] += lam ** (A - 1) * Z[(((2 * m[s8] - 1) // 3) % Np - 2) // 3]
    return out

def run(lam, nmax):
    Z = np.ones(1); res = []
    for n in range(1, nmax + 1):
        Z = step(Z, n, lam)
        res.append((n, Z.min(), Z.max(), Z.mean(), int(3 * Z.argmin() + 2)))
    return res

rows = json.load(open('data/e11_kl_2_11.json'))
print("(i) at lam = lam_k: min_n min_y Z_n  vs  1/Cmax_k   (theory: >=)")
for r in rows:
    if r['k'] in (4, 6, 8, 10):
        res = run(r['lam_cert'], 12)
        print(f"  k={r['k']} lam={r['lam_cert']:.5f}  min over n<=12 of min Z_n = {min(x[1] for x in res):.4f}   1/Cmax = {1 / r['Cmax']:.4f}")
print("\n(ii) min Z_n, and min d_n = min Z_n / g^n ; n*min d_n ; argmin")
for lam in (2.0, 1.95, 1.9, 1.8):
    gg = g(lam); res = run(lam, 12)
    print(f" lam={lam}  g={gg:.5f}")
    for n, mn, mx, mean, am in res:
        if n >= 4:
            print(f"   n={n:>2}  minZ={mn:.4f}  mean/g^n={mean / gg ** n:.4f}  min d={mn / gg ** n:.4f}  n*min d={n * mn / gg ** n:.3f}  "
                  f"max d={mx / gg ** n:9.2f}  argmin={am}")
