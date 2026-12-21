"""e264: layer quotients to k = K, with Doob split along the digit filtration of g.
lambda_k depends on g mod 3^{k+1}; layer-k spectrum on g mod 3^k (law of Y mod 3^k).
Predictable part X_k = E[lambda_k | g mod 3^k] - Mbar_k  (claim: = A2 sum_{3|c, c!=0} r^|c| sigmahat - avg)
Martingale part  = lambda_k - E[lambda_k | g mod 3^k].
Laws computed once per g mod 3^K; children g + j 3^K give lambda_K.  Usage: e264 theta K
"""
import sys, numpy as np
from importlib.machinery import SourceFileLoader
m = SourceFileLoader('e260', 'e260_poisson_identity.py').load_module()
def v3(x):
    v=0
    while x%3==0: x//=3; v+=1
    return v
th, K = float(sys.argv[1]), int(sys.argv[2])
A2 = 3*(1-th)/(1+th); r = th*th
ma = lambda k: A2*(1+r**(3**k))/(1-r**(3**k))
mp = lambda k: ma(0) if k == 0 else (3*ma(k)-ma(k-1))/2
# per level k: dlog tables mod 3^{k+1}, order-k frequency mask on Z/3^k
tabs = {}
for k in range(1, K+1):
    Mk, Nk = 3**(k+1), 3**k
    dl = np.empty(Mk, dtype=np.int64); p=1
    for j in range(Nk): dl[p]=j; p=(p*4)%Mk
    u = np.array([x for x in range(Nk) if x % 3 != 0])
    tabs[k] = (Mk, Nk, dl, u)
def lam_k(law_k, g, k):
    Mk, Nk, dl, u = tabs[k]
    kappa = np.zeros(Nk); np.add.at(kappa, dl[(1+3*np.arange(Nk))%Mk], law_k)
    spec = np.abs(np.fft.fft(kappa))**2
    z = np.exp(2j*np.pi*u*dl[(g*g)%Mk]/Nk)
    W = A2*(1-r*r)/np.abs(1-r*z)**2
    s = spec[u]
    return (W*s).sum()/s.sum()
MK = 3**K
rows = {}   # g mod 3^{K+1} -> list lam_1..lam_K
for g0 in range(MK):
    if g0 % 3 != 2: continue
    laws = m.level_laws(g0, th, K)
    base = [lam_k(laws[k], g0, k) for k in range(1, K)]   # lam_k, k<K, depends on g mod 3^{k+1}, k+1<=K
    for j in range(3):
        g = g0 + j*MK
        rows[g] = base + [lam_k(laws[K], g, K)]
gs = sorted(rows); L = np.array([rows[g] for g in gs]); G = np.array(gs)
print(f"theta={th} K={K} #g={len(gs)} A2={A2:.4f}")
print(" k  E|lam-Mbar|  E|X_k| (predictable)  max|X_k|   E|mart|   bound 2A2r^3/(1-r^3)={:.4f}".format(2*A2*r**3/(1-r**3)))
for k in range(1, K+1):
    lam = L[:, k-1]
    key = G % 3**k
    cond = {}
    for kk, v in zip(key, lam): cond.setdefault(kk, []).append(v)
    cm = {kk: np.mean(v) for kk, v in cond.items()}
    Xk = np.array([cm[kk] for kk in key]) - mp(k)
    mart = lam - (Xk + mp(k))
    sh1=(G%9==2)|(G%9==5); dev=np.abs(lam-mp(k))
    print(f"{k:2d} shell1 max|lam-Mbar|={dev[sh1].max():.5f} shell2 max={dev[(G%27==8)|(G%27==17)].max():.5f}  {np.abs(lam-mp(k)).mean():.5f}    {np.abs(Xk).mean():.5f}             {np.abs(Xk).max():.5f}   {np.abs(mart).mean():.5f}")
# branching-random-walk view: per-branch cumulative log lambda_2..K
S = np.log(L[:, 1:]).sum(1)
sh1 = (G % 9 == 2) | (G % 9 == 5)
for name, mask in (("all", np.ones(len(G), bool)), ("shell1", sh1)):
    Ssub = S[mask]
    print(f"{name}: max mean log lam_2..{K} = {Ssub.max()/(K-1):+.4f}  median {np.median(Ssub)/(K-1):+.4f}  "
          f"#branches with sum>=0: {(Ssub>=0).sum()} / {mask.sum()}  (log A2 = {np.log(A2):+.4f})")
    # max cumulative over prefixes k=2..j
    for j in range(2, K+1):
        Sj = np.log(L[mask][:, 1:j]).sum(1)
        print(f"   depth {j}: max cumulative {Sj.max():+.4f}  (#>=0: {(Sj>=0).sum()})")
