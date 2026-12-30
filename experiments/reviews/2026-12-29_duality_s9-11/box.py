"""Integer-grid version of the Z[1/6] box.  Points x = n/D, D = 2^(I+1) 3^(J+1).
shape: 'height' : reduced b=2^i3^j<=H, |a|<=H      (e459's X_H)
       'shift'  : b<=H, |a + b/2| <= H              (symmetric under x -> -1-x)
       'real'   : b<=H, |a/b| <= Rr                 (real window)
       'aniso'  : b<=H^2, |a|<=H
"""
import numpy as np, math, scipy.sparse as sp, scipy.sparse.linalg as sla
from math import gcd
def dens_upto(B):
    return sorted({2**i*3**j for i in range(64) for j in range(41) if 2**i*3**j<=B})
def build(H, shape='height', Rr=None, d=1):
    B = H*H if shape=='aniso' else H
    ds=dens_upto(B); I=max(int(math.log2(b)) for b in ds)+2; J=max(int(round(math.log(B,3)))+2,2)
    D=2**I*3**J
    nums=[];ab=[]
    for b in ds:
        if shape in ('height','aniso'): ar=np.arange(-H,H+1)
        elif shape=='shift': ar=np.arange(-H-b//2-1,H+1); ar=ar[np.abs(2*ar+b)<=2*H]
        elif shape=='real': ar=np.arange(-int(Rr*b),int(Rr*b)+1)
        ar=ar[np.gcd(ar,b)==1]
        nums.append(ar*(D//b)); ab.append(np.stack([ar,np.full(len(ar),b)],1))
    n=np.concatenate(nums); ab=np.concatenate(ab); o=np.argsort(n); n=n[o]; ab=ab[o]
    N=len(n); rows=[];cols=[]
    for num_img, ok in ((n//2, n%2==0), ((3*n+d*D)//2, (3*n+d*D)%2==0)):
        k=np.searchsorted(n,num_img); k=np.minimum(k,N-1); hit=ok&(n[k]==num_img)
        rows.append(np.nonzero(hit)[0]); cols.append(k[hit])
    r=np.concatenate(rows); c=np.concatenate(cols)
    A=sp.csr_matrix((np.full(len(r),0.5),(r,c)),shape=(N,N))
    return n, ab, D, A
def top(A,k=3):
    S=((A+A.T)/2).tocsr(); w,V=sla.eigsh(S,k=k,which='LA',tol=1e-10,ncv=max(20,3*k)); o=np.argsort(-w); return w[o],V[:,o]
def index_of(n,D,a,b):
    t=a*(D//b); k=np.searchsorted(n,t); return k if k<len(n) and n[k]==t else None
def bfs_radius(A, src):
    S=((A+A.T)!=0).tocsr(); N=S.shape[0]; dist=np.full(N,-1); dist[src]=0; fr=np.array([src]); r=0
    while len(fr):
        r+=1; nb=S[fr].indices; nb=np.unique(nb); nb=nb[dist[nb]<0]; dist[nb]=r; fr=nb
    return dist
