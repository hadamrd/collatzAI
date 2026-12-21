"""e263: layer Rayleigh quotients lambda_k(g) and the product law.
Claim: delta_{k+1}(g) = lambda_k(g) delta_k(g), delta_k = Q_k - Q_{k-1}, lambda_k = <W>_{order-k layer}.
Criterion: sum_k E_g |lambda_k - Mbar_k| < inf  =>  Q bounded a.e. for theta > 1/2.
Enumerates all g = 2 mod 3 mod 3^n (all shells) or shell 1 only.  Usage: e263 theta n [all|s1]
"""
import sys, numpy as np
from importlib.machinery import SourceFileLoader
m = SourceFileLoader('e260', 'e260_poisson_identity.py').load_module()
def v3(x):
    v=0
    while x%3==0: x//=3; v+=1
    return v
th, n, mode = float(sys.argv[1]), int(sys.argv[2]), (sys.argv[3] if len(sys.argv)>3 else 'all')
A2 = 3*(1-th)/(1+th); r = th*th; M, N = 3**n, 3**(n-1)
ma = lambda k: A2*(1+r**(3**k))/(1-r**(3**k))
mp = lambda k: ma(0) if k == 0 else (3*ma(k)-ma(k-1))/2
dlog = np.empty(M, dtype=np.int64); p=1
for k in range(N): dlog[p]=k; p=(p*4)%M
xi = np.arange(N)
order = np.array([0]+[(n-1)-v3(int(x)) for x in xi[1:]])
lam, wts, maxerr = [], [], 0.0
gs = [g for g in range(M) if g%3==2 and (mode=='all' or g%9 in (2,5))]
for g in gs:
    laws = m.level_laws(g, th, n)
    Q = [3**j*np.sum(laws[j]**2) for j in range(n+1)]
    kappa = np.zeros(N); np.add.at(kappa, dlog[(1+3*np.arange(N))%M], laws[n-1])
    spec = np.abs(np.fft.fft(kappa))**2
    z = np.exp(2j*np.pi*xi*dlog[(g*g)%M]/N)
    W = A2*(1-r*r)/np.abs(1-r*z)**2
    L = [(W*spec)[order==k].sum()/spec[order==k].sum() for k in range(n)]
    for k in range(1, n):   # product law check
        maxerr = max(maxerr, abs((Q[k+1]-Q[k]) - L[k]*(Q[k]-Q[k-1])))
    lam.append(L)
lam = np.array(lam)
print(f"theta={th} n={n} mode={mode} #g={len(gs)} A2={A2:.4f}  product-law max err={maxerr:.1e}")
print(" k   Mbar_k   E[lam_k]  E|lam-Mbar|  sd     max lam")
for k in range(n):
    d = lam[:,k]-mp(k)
    print(f"{k:2d}  {mp(k):.5f}  {lam[:,k].mean():.5f}  {np.abs(d).mean():.5f}  {d.std():.5f}  {lam[:,k].max():.4f}")
lg = np.log(lam[:,1:]).mean(1)
print(f"per-g mean log lambda_1..{n-1}: median {np.median(lg):+.4f}  max {lg.max():+.4f}  (log A2 = {np.log(A2):+.4f})")
