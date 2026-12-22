"""e374: is the layer spectrum of kappa_hat_g concentrated at archimedean-small frequencies?

Context (paper/openai_atg_review.md, addendum): the OpenAI "two-error" principle and transcendence methods give
mixed archimedean/p-adic Diophantine control: an integer u*ell = m + 3^k t with |m| small (archimedean error) and
3^k t (divisible error). In the Poisson identity Q_n(g) = sum_xi W_theta(e(xi ell/N)) |kappa_hat_g(xi)|^2 such
control could only matter if, on layer k (xi = 3^{n-k} u, 3 !| u), the mass |kappa_hat|^2 sat at small centered |u|:
then resonance <=> ell is 3-adically close to a rational m/u of small height.

Claim checked: within each layer the share of |kappa_hat|^2 at |u| <= max(2, 3^{k/4}) equals the uniform share
(no archimedean concentration), so the phase map sees only 3-adic structure of ell (the -1 pole), not small-height
rational approximations. g = 2 (ell = 1, height 1 at every level) has the same layer quotient as random g.
Control (must show concentration): a synthetic archimedean-smooth kappa(j) = 1 + cos(2 pi j/N) + 0.5 cos(4 pi j/N).
Usage: python e374_layer_archimedean.py [theta] [n]
"""
import numpy as np, sys
th = float(sys.argv[1]) if len(sys.argv) > 1 else 0.6
n = int(sys.argv[2]) if len(sys.argv) > 2 else 10
N = 3 ** n; M1 = 3 ** (n + 1); r2 = th * th; rng = np.random.default_rng(1)


def law(g, A=120):  # law of Y_g mod 3^n, letters truncated at A (theta^A < 1e-26 at theta = 0.6)
    mu = np.array([1.0])
    for m in range(1, n + 1):
        M = 3 ** m; base = (1 + 3 * np.arange(3 ** (m - 1))) % M
        new = np.zeros(M); ginv = pow(int(g), -1, M); ga = 1
        for a in range(1, A + 1):
            ga = ga * ginv % M
            np.add.at(new, base * ga % M, (1 - th) * th ** (a - 1) * mu)
        mu = new
    return mu


LT = np.zeros(M1, dtype=np.int64); p = 1
for j in range(N):
    LT[p] = j; p = p * 4 % M1


def layers(kap, ell):
    P = np.abs(np.fft.fft(kap)) ** 2; rows = []
    for k in range(2, n + 1):
        K = 3 ** k; u = np.arange(K); u = u[u % 3 != 0]; w = P[(3 ** (n - k) * u) % N]
        if w.sum() < 1e-300:
            continue
        uc = np.where(u > K // 2, u - K, u); small = np.abs(uc) <= max(2, int(K ** 0.25))
        ph = (u * ell % K) / K; W = (1 - r2) / np.abs(1 - r2 * np.exp(2j * np.pi * ph)) ** 2
        mc = (u * ell) % K; mc = np.where(mc > K // 2, mc - K, mc)
        rows.append((k, w[small].sum() / w.sum(), small.mean(), (W * w).sum() / w.sum(),
                     int(np.min(np.maximum(np.abs(uc), np.abs(mc))))))
    return rows


gs = [('g=2', 2), ('g=5', 5), ('g=2^-1', pow(2, -1, M1)), ('g=-1+3^4', 3 ** 4 - 1)] + \
     [(f'rand{i}', int(3 * rng.integers(0, M1 // 3) + 2)) for i in range(6)]
print(f'theta={th} n={n}: per layer k: share of |kappa_hat|^2 at small |u| / uniform share; lam/A2; h_k')
excess = []
for name, g in gs:
    mu = law(g); kap = np.zeros(N); kap[LT[(1 + 3 * np.arange(N)) % M1]] = mu
    ell = int(LT[g * g % M1]); rows = layers(kap, ell)
    ratio = [s / u for k, s, u, lam, h in rows if k >= 4]
    excess.append(max(ratio))
    print(f'{name:9s} ell={ell:6d}  ' + '  '.join(f'k{k}:{s/u:.2f}/{lam:.3f}/h{h}' for k, s, u, lam, h in rows if k >= 4))
j = np.arange(N); ctrl = 1 + np.cos(2 * np.pi * j / N) + 0.5 * np.cos(4 * np.pi * j / N)
rows = layers(ctrl, 1)
print('CONTROL smooth kappa: share/uniform per layer: ' + '  '.join(f'k{k}:{s/u:.1f}' for k, s, u, lam, h in rows))
print(f'max share/uniform over real g, k>=4: {max(excess):.2f} (control: {min(s/u for k, s, u, lam, h in rows):.1f})')
