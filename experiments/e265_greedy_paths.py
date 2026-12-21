"""e265: Baire test. Greedy 3-adic paths in shell 1: at depth k choose digit k of g to maximize (or minimize)
lambda_k (the layer-k spectrum is already fixed by g mod 3^k; the digit only rotates phases).
If greedy-max keeps mean log lambda > log A2 + margin (or > 0), unbounded-Q points are dense => B is dense G_delta.
Usage: e265 theta K start mode(max|min|rand)
"""
import sys, numpy as np
th, K, g, mode = float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
A2 = 3*(1-th)/(1+th); r = th*th
rng = np.random.default_rng(g)
def step(nu, g, n):            # law of Y mod 3^n from law mod 3^{n-1}; needs g mod 3^n
    M = 3**n; T = 2*3**(n-1); ginv = pow(g, -1, M)
    base = (1 + 3*np.arange(3**(n-1))) % M
    new = np.zeros(M); w = (1-th)*th**np.arange(T)/(1-th**T); gp = ginv
    for i in range(T):
        np.add.at(new, (gp*base) % M, w[i]*nu); gp = (gp*ginv) % M
    return new
def lam(law_k, g, k):
    Mk, Nk = 3**(k+1), 3**k
    dl = np.empty(Mk, dtype=np.int64); p=1
    for j in range(Nk): dl[p]=j; p=(p*4)%Mk
    kappa = np.zeros(Nk); np.add.at(kappa, dl[(1+3*np.arange(Nk))%Mk], law_k)
    spec = np.abs(np.fft.fft(kappa))**2
    u = np.array([x for x in range(Nk) if x%3]); s = spec[u]
    z = np.exp(2j*np.pi*u*dl[(g*g)%Mk]/Nk)
    return ((A2*(1-r*r)/np.abs(1-r*z)**2)*s).sum()/s.sum()
nu = np.array([1.0]); g = g % 9; logs = []
nu = step(nu, g, 1)
for k in range(1, K+1):
    if k >= 2:
        nu = step(nu, g, k)          # law mod 3^k, uses g mod 3^k
    cands = [g + j*3**(k) if k >= 2 else g for j in (range(3) if k >= 2 else [0])]
    ls = [lam(nu, c, k) for c in cands]
    i = int(np.argmax(ls)) if mode=='max' else int(np.argmin(ls)) if mode=='min' else int(rng.integers(len(ls)))
    g = cands[i]; logs.append(np.log(ls[i]))
    print(f"k={k} g mod 3^{k+1}={g} lambda={ls[i]:.4f} options={[round(x,4) for x in ls]} cum mean log={np.mean(logs[1:]) if k>1 else 0:+.4f}", flush=True)
print(f"theta={th} mode={mode} log A2={np.log(A2):+.4f}  mean log lambda_2..K={np.mean(logs[1:]):+.4f}")
