import numpy as np, math, scipy.sparse.linalg as sla
from math import gcd
from box import build, index_of
from gap import S_sp
q=3203; S=S_sp(q).toarray(); w,V=np.linalg.eigh(S); print("mod q top 7:",np.round(w[::-1][:7],5))
n,ab,D,A=build(128); Sb=((A+A.T)/2).tocsr(); wb,Vb=sla.eigsh(Sb,k=8,which='LA',tol=1e-12); o=np.argsort(-wb); wb,Vb=wb[o],Vb[:,o]; print("box H=128 top 8:",np.round(wb,5))
small=[(a,b) for b in (1,2,3,4,6,8,9) for a in range(-9,10) if gcd(a,b)==1]
iq=[a*pow(b,-1,q)%q for a,b in small]; ib=[index_of(n,D,a,b) for a,b in small]
Uq,_=np.linalg.qr(V[iq][:,[-2,-3]])
def c(M): Q,_=np.linalg.qr(M); return np.round(np.linalg.svd(Uq.T@Q,compute_uv=False),3)
for cols in ([0,1],[0,2],[0,3],[1,2],[2,3],[0,5],[4,5]):
    print("mod-q doublet vs box modes",cols,":",c(Vb[ib][:,cols]))
# mod-q other modes vs mod-q doublet
for cols in ([-4,-5],[-6,-7]):
    Q,_=np.linalg.qr(V[iq][:,cols]); print("mod-q doublet vs mod-q modes",cols,np.round(np.linalg.svd(Uq.T@Q,compute_uv=False),3))
print("mass of mod-q doublet on the 79 rationals:",(V[iq][:,[-2,-3]]**2).sum()/2, " box v1,v2 mass:",(Vb[ib][:,:2]**2).sum(0))
