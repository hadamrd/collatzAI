"""e405: resonant multiplicity of the layer spectrum (large-sieve / multiplicity reading, I50).
kappa_g = law of the discrete log (base 4 on 1+3Z) of 1+3Y_g mod 3^n, an array on Z/3^(n-1); layer k = frequencies
xi = 3^(n-1-k) u, 3 !| u, p_u = |kappa_hat(xi)|^2 / layer sum.  l = log_4 g^2 = dlog_2(g) mod 3^(n-1).
The Poisson weight of u depends on m(u) = signed residue of u*l mod 3^k.  Resonant multiplicity at scale j:
  M_j(g; l) = p{ |m(u)| < 3^(k-j)/2 } / (fraction of layer frequencies with that property)   (= 1 for no alignment).
Self vs control: M_j(g; l_g) against M_j(g; l_g') for an independent g' of the same shell (the large-sieve average).
Control: the same statistic with an independent g' of the same shell; the flat-spectrum value of |P|*pi_k is 2.
Usage: python e405_resonant_multiplicity.py THETA N NG SHELL [seed]
"""
import sys, numpy as np
sys.path.insert(0, __import__('os').path.dirname(__file__))
from e403_fractional_moments import dlog_table, tab_level, pow_table
th = float(sys.argv[1]); N = int(sys.argv[2]); NG = int(sys.argv[3]); s = int(sys.argv[4])
rng = np.random.default_rng(int(sys.argv[5]) if len(sys.argv) > 5 else 405)
tab = dlog_table(N + 1); A = int(np.ceil(45 / -np.log(th))) + 2
def kappa(g, n):
    """law of 1+3Y mod 3^n on dlog indices e/2 in Z/3^(n-1) (z = 2^e, e even); also Q_{n-1}."""
    mu = np.ones(1)
    for lev in range(1, n + 1):
        M = 3 ** lev; phi = 2 * 3 ** (lev - 1)
        ys = np.arange(3 ** (lev - 1)); z = (1 + 3 * ys) % M
        nu = np.zeros(phi); np.add.at(nu, tab_level(tab, N + 1, lev, z), mu)
        if lev == n: break
        l = tab_level(tab, N + 1, lev, np.array([g % M]))[0]
        k = np.zeros(phi); a = np.arange(1, A + 1); np.add.at(k, (a * l) % phi, (1 - th) * th ** (a - 1))
        F = np.maximum(np.real(np.fft.ifft(np.fft.fft(nu) * np.conj(np.fft.fft(k)))), 0)
        mu = np.zeros(M); mu[pow_table(lev)] = F
    assert np.all(nu[1::2] < 1e-12)
    return nu[0::2]
def ell(g, n): return int(tab_level(tab, N + 1, n, np.array([g % 3 ** n]))[0]) % 3 ** (n - 1)
def sample(): 
    while True:
        u = int(rng.integers(1, 3 ** (N + 1)))
        if u % 3: return (-1 + 3 ** s * u) % 3 ** (N + 1)
gs = [sample() for _ in range(NG)]; gc = [sample() for _ in range(NG)]
L = N - 1; res = {}
for g, h in zip(gs, gc):
    kap = kappa(g, N); kh = np.abs(np.fft.fft(kap)) ** 2; lg, lh = ell(g, N), ell(h, N)
    for k in range(3, L + 1):
        u = np.arange(3 ** k); u = u[u % 3 != 0]; p = kh[(3 ** (L - k) * u) % 3 ** L]; p = p / p.sum()
        for tag, l in (("self", lg), ("ctrl", lh)):
            m = (u * l) % 3 ** k; m = np.minimum(m, 3 ** k - m)
            for j in (1, 2, 3):
                if k - j < 1: continue
                sel = m < 3 ** (k - j) / 2; res.setdefault((tag, k, j), []).append(p[sel].sum() / sel.mean())
        res.setdefault(("pi", k, 0), []).append((p ** 2).sum() * len(p))
print(f"theta={th} N={N} shell={s} NG={NG}")
print(" k   j   M_j self (mean / median / max)        M_j ctrl (mean / max)     |P|*pi_k (mean)")
for k in range(3, L + 1):
    for j in (1, 2, 3):
        if ("self", k, j) not in res: continue
        a = np.array(res[("self", k, j)]); b = np.array(res[("ctrl", k, j)])
        print(f"{k:2d}  {j}   {a.mean():.4f} / {np.median(a):.4f} / {a.max():.3f}      {b.mean():.4f} / {b.max():.3f}      {np.mean(res[('pi',k,0)]):.3f}")
