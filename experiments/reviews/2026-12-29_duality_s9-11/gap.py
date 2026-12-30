import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla, math, sys
from sympy import nextprime
def S_sp(q,d=1,maps=None):
    h=pow(2,-1,q); x=np.arange(q)
    if maps is None: maps=[(h,0),(3*h%q,d*h%q)]   # y = a x + b
    r=[];c=[]
    for a,b in maps: r.append(x); c.append((a*x+b)%q)
    r=np.concatenate(r); c=np.concatenate(c)
    A=sp.csr_matrix((np.full(len(r),1/len(maps)),(r,c)),shape=(q,q))
    return ((A+A.T)/2).tocsr()
def lam2(q,**kw):
    S=S_sp(q,**kw)
    w=sla.eigsh(S,k=3,which='LA',tol=1e-10,ncv=40,maxiter=100000)[0]
    w=np.sort(w)[::-1]; return w[1],w[2]
if __name__=="__main__":
    qs=[]; q=100
    while q<int(sys.argv[1]):
        q=nextprime(int(q*1.25)); qs.append(q)
    for q in qs:
        l2,l3=lam2(q); g=1-l2
        print(f"{q:8d} gap {g:.5f} gap*log2q {g*math.log2(q):.4f} gap*log2q^2 {g*math.log2(q)**2:.3f} split {l2-l3:.1e}",flush=True)
