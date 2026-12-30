import sys, math, numpy as np
from math import gcd
from box import build, top, index_of
pairs=[(a,b) for a in range(1,9) for b in (1,2,3,4,6,8,9) if gcd(a,b)==1]
def bias(n,D,V):
    rho=V[:,0]**2+V[:,1]**2; out=[]
    for a,b in pairs:
        i=index_of(n,D,-a,b); j=index_of(n,D,a,b)
        if i is not None and j is not None and rho[i]>0 and rho[j]>0: out.append(math.log(rho[i]/rho[j]))
    return math.exp(np.mean(out)), len(out)
small=[(a,b) for b in (1,2,3,4,6,8,9) for a in range(-9,10) if gcd(a,b)==1 and abs(a)<=4*b]
ref={}
for H in [int(t) for t in sys.argv[1].split(",")]:
    for shape,kw in (("height",{}),("shift",{}),("aniso",{}),("real R=4",dict(Rr=4)),("real R=16",dict(Rr=16))):
        sh=shape.split()[0]
        if sh=='aniso' and H>256: continue
        n,ab,D,A=build(H,sh,**kw); w,V=top(A,k=3)
        bb,np_=bias(n,D,V)
        M=np.array([V[index_of(n,D,a,b),:2] for a,b in small])
        Q,_=np.linalg.qr(M)
        if shape=="height": ref[H]=Q
        c=np.linalg.svd(ref[H].T@Q,compute_uv=False)
        print(f"H={H:5d} {shape:10s} N={len(n):7d} lam1 {w[0]:.5f} lam2 {w[1]:.5f} (1-lam1)log2H {(1-w[0])*math.log2(H):.3f} sign bias {bb:.3f} ({np_} pairs) cos vs height-box top2 {np.round(c,3)}",flush=True)
