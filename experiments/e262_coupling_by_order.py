"""e262: orthogonal (martingale/frequency-order) decomposition of the coupling.
Q_n - D-type average: coupling = sum_k C_k,  C_k = sum_{ord xi = k} (W(z_xi) - Mbar_k)|kh(xi)|^2.
Exhaustive over shell-1 g mod 3^n. Reports per k: mass share, mean C_k, sd C_k, cov(C_k, Q_{n-1}),
and the angle cos<(v, U v) = Gamma_1/Q (lag-one alignment with the g^2-rotation).
Usage: e262 theta n
"""
import sys, numpy as np
from importlib.machinery import SourceFileLoader
m = SourceFileLoader('e260', 'e260_poisson_identity.py').load_module()
def v3(x):
    v=0
    while x%3==0: x//=3; v+=1
    return v
th, n = float(sys.argv[1]), int(sys.argv[2])
A2 = 3*(1-th)/(1+th); r = th*th; M, N = 3**n, 3**(n-1)
ma = lambda k: A2*(1+r**(3**k))/(1-r**(3**k))
mp = lambda k: ma(0) if k == 0 else (3*ma(k)-ma(k-1))/2
dlog = np.empty(M, dtype=np.int64); p=1
for k in range(N): dlog[p]=k; p=(p*4)%M
xi = np.arange(N)
order = np.array([0]+[(n-1)-v3(int(x)) for x in xi[1:]])
Mb = np.array([mp(k) for k in range(n)])[order]
C, Qs, mass, ang = [], [], [], []
for g in range(M):
    if g % 9 not in (2,5): continue
    laws = m.level_laws(g, th, n)
    kappa = np.zeros(N); np.add.at(kappa, dlog[(1+3*np.arange(N))%M], laws[n-1])
    spec = np.abs(np.fft.fft(kappa))**2; Q = spec.sum()
    z = np.exp(2j*np.pi*xi*dlog[(g*g)%M]/N)
    W = A2*(1-r*r)/np.abs(1-r*z)**2
    d = (W-Mb)*spec
    C.append([d[order==k].sum() for k in range(n)])
    mass.append([spec[order==k].sum()/Q for k in range(n)])
    ang.append((spec*z.real).sum()/Q)
    Qs.append(Q)
C, Qs, mass, ang = np.array(C), np.array(Qs), np.array(mass), np.array(ang)
print(f"theta={th} n={n} #g={len(Qs)} E[Q_n-1]={Qs.mean():.4f} E[sum C]={C.sum(1).mean():+.5f}")
print(" k  massShare  meanC_k     sdC_k    cov(C_k,Q)  corr")
for k in range(n):
    cv = np.cov(C[:,k], Qs)[0,1]; cr = np.corrcoef(C[:,k], Qs)[0,1] if C[:,k].std()>0 else 0
    print(f"{k:2d}  {mass[:,k].mean():.4f}   {C[:,k].mean():+.5f}  {C[:,k].std():.5f}  {cv:+.6f}  {cr:+.2f}")
print(f"lag-1 angle cos<(v,Uv>: mean {ang.mean():.4f} sd {ang.std():.4f} corr with Q {np.corrcoef(ang,Qs)[0,1]:+.2f}")
