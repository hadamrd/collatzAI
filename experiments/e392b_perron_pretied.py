"""e392b: Perron vector of the untied -1 chain on the REACHABLE sector {D even, c = (3k-D)/4 even} (box |k|,|D| <= B): share of weight on states with v3(k+D) >= u.
Claim checked: the share decays superexponentially in u (pre-tied depth u needs |k + D| >= 3^u).
Usage: python e392b_perron_pretied.py theta B [iterations=1500]
(CORRECTION 2026-12-25: the first version used all of V, whose Perron vector sits in the unreachable c-odd sector.)
"""
import numpy as np, sys
sys.argv=[sys.argv[0]]+sys.argv[1:]
th=float(sys.argv[1]); B=int(sys.argv[2]); L=40
p=[(1-th)*th**(x-1) for x in range(1,L+1)]
wo={};we={}
for x in range(1,L+1):
  for y in range(1,L+1):
    if (x-y)%2: continue
    t=wo if x%2 else we; t[y-x]=t.get(y-x,0)+p[x-1]*p[y-1]
wo={d:w for d,w in wo.items() if w>1e-14}; we={d:w for d,w in we.items() if w>1e-14}
def v3a(x,cap=20):
  x=np.abs(x).astype(np.int64); v=np.zeros(x.shape,np.int64); y=x.copy(); live=x!=0
  for _ in range(cap):
    s=live&(y%3==0); v+=s; y=np.where(s,y//3,y); live=s
  v[x==0]=99; return v
ks=np.arange(-B,B+1); K,D=np.meshgrid(ks,ks,indexing='ij'); U=v3a(K+D)
V=(D%2==0)&((3*K-D)%8==0); W=V.astype(float); W[B,B]=0   # reachable sector: c=(3k-D)/4 even (review 2026-12-25)
for it in range(int(sys.argv[3]) if len(sys.argv)>3 else 1500):
  N=np.zeros_like(W); nz=W!=0
  for dct,odd in ((wo,1),(we,0)):
    for d,w in dct.items():
      if odd: ok=((d-K)%3==0)&nz; k2=(d-K)//3
      else: ok=((K+2*D+d)%3==0)&nz; k2=(K+2*D+d)//3
      D2=D+d; inb=ok&(np.abs(k2)<=B)&(np.abs(D2)<=B)
      np.add.at(N,(k2[inb]+B,D2[inb]+B),3*w*W[inb])
  N[B,B]=0; lam=N.sum()/W.sum(); W=N/N.sum()
print("lambda",lam)
for u in range(1,7): print(u, "share(v3(k+D)>=u)=%.3e"%W[(U>=u)&(U<99)].sum(), " 3^u*share=%.3e"%(3**u*W[(U>=u)&(U<99)].sum()))
print("exact pre-tied share %.3e"%W[U==99].sum())
