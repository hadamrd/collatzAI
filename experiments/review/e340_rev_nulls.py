import sys, numpy as np, time
import os; th = float(os.environ.get('TH', '0.5'))
K = int(sys.argv[1]) if len(sys.argv) > 1 else 11
NS = int(sys.argv[2]) if len(sys.argv) > 2 else 2000
MT = 3**(K+1)
dl_top = np.full(MT, -1, np.int64)
pw = np.array([1], np.int64); step = 4
while len(pw) < 3**K:
    pw = np.concatenate([pw, (pw*step) % MT]); step = step*step % MT
pw = pw[:3**K]; dl_top[pw] = np.arange(3**K)
rng = np.random.default_rng(7)
tabs = {}; rtabs = {}
for k in range(1, K+1):
    N = 3**(k-1); Mk = 3**k
    p4 = pw[:N] % Mk
    xs = np.stack([p4, (Mk-p4) % Mk])
    idx = dl_top[1+3*xs] % Mk
    tabs[k] = idx.reshape(-1)
    rtabs[k] = rng.permutation(Mk)[:2*N]
def run(ms, mode, B=100):
    """ms: m mod 3^K per sample. mode: true | randm | randphase | randinj"""
    out = np.zeros((len(ms), K+1))
    for b0 in range(0, len(ms), B):
        m = ms[b0:b0+B]; Bn = len(m)
        Kh = np.ones((Bn, 1), complex)
        mlev = [None] + [rng.integers(0, 3**K, Bn) for _ in range(K)]
        for k in range(1, K+1):
            N = 3**(k-1); Mk = 3**k; xi = np.arange(N)
            if mode == 'randm':
                mm = mlev[k]
            else:
                mm = m
            z = np.exp(2j*np.pi*((mm[:, None] % N)*xi[None, :] % N)/N)
            if mode == 'randphase' and N > 1:
                ph = rng.uniform(0, 1, (Bn, N)); ph[:, 0] = 0
                # conj symmetry: phi(-xi) = -phi(xi)
                ph[:, (N - xi[1:]) % N] = -ph[:, xi[1:]]
                # fix: for xi and N-xi distinct (N odd) assign half
                half = xi[1:(N+1)//2]
                ph2 = np.zeros((Bn, N)); ph2[:, half] = ph[:, half]; ph2[:, N-half] = -ph[:, half]
                z = np.exp(2j*np.pi*ph2)
            den = 1 - th*th*z*z
            nup = np.fft.ifft(Kh*((1-th)*th*z*z/den), axis=1).real
            num = np.fft.ifft(Kh*((1-th)*z/den), axis=1).real
            idx = rtabs[k] if mode == 'randinj' else tabs[k]
            kap = np.zeros((Bn, Mk)); kap[:, idx] = np.concatenate([nup, num], 1)
            Kh = np.fft.fft(kap, axis=1)
            u = np.arange(Mk); prim = u % 3 != 0
            S = (np.abs(Kh)**2)[:, prim]
            out[b0:b0+Bn, k] = (S**2).sum(1)/S.sum(1)**2
    return out
# validation vs stored e267 K=12 (first few g) is done separately with K=12 small sample
MK = 3**K
dl = -np.ones(MK, np.int64); p = 1
for j in range(3**(K-1)):
    dl[p] = j; p = p*4 % MK
if '--validate' in sys.argv:
    d = np.load('/home/criteo/work/collatzAI/experiments/data/e267_th0.6_K12.npz')
    assert int(d['K']) == K
    base = d['base']; PI = d['PI']
    sel = rng.choice(len(base), 30, replace=False)
    ms = dl[(-base[sel]) % MK]
    o = run(ms, 'true')
    print('validate max|dPI| =', np.abs(o[:, 1:] - PI[sel, 1:]).max(), ' max rel', (np.abs(o[:, 1:]-PI[sel, 1:])/PI[sel, 1:]).max())
    sys.exit()
# shell-1 sample of m
ms_all = np.arange(3**(K-1)); ms_all = ms_all[ms_all % 3 != 0]
ms = rng.choice(ms_all, NS, replace=False)
res = {}
for mode in ('true', 'randm', 'randphase', 'randinj'):
    t0 = time.time(); res[mode] = run(ms, mode); print(f'[{mode}] {time.time()-t0:.0f}s', flush=True)
# iid gaussian spectra with pairing, independent across k
def gauss_pi(k, n):
    M = 3**(k-1)  # number of independent pairs = |P_k|/2
    E = rng.exponential(1.0, (n, M))
    return (E**2).sum(1)/(2*E.sum(1)**2)
G = np.zeros((NS, K+1))
for k in range(1, K+1):
    G[:, k] = gauss_pi(k, NS) if k > 1 else 0.5
res['iidgauss'] = G
print(f"K={K} theta={th} shell-1 sample n={NS}")
print(" mode        k   mean X_k   sd X_k    corr(X_k,X_k-1)   mean R_k   sd R_k    max R_k   sdR ratio")
for mode, P in res.items():
    prev = None
    for k in range(4, K+1):
        X = P[:, k]*2*3**(k-1); Xp = P[:, k-1]*2*3**(k-2); R = P[:, k]/P[:, k-1]
        c = np.corrcoef(X, Xp)[0, 1]
        sr = R.std()
        print(f" {mode:10s} {k:2d}  {X.mean():.4f}   {X.std():.4f}   {c:+.3f}            {R.mean():.4f}   {sr:.5f}  {R.max():.4f}   {'' if prev is None else f'{sr/prev:.3f}'}")
        prev = sr
