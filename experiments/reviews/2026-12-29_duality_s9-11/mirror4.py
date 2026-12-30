import numpy as np, sys
from mirror import S_of
from sympy import primitive_root, discrete_log, n_order
for q in [int(t) for t in sys.argv[1].split(",")]:
    S=S_of(q); w,V=np.linalg.eigh(S)
    g=primitive_root(q); n=q-1
    lg=np.zeros(q,int)
    t=1
    for k in range(n): lg[t]=k; t=t*g%q
    a=lg[2]; b=lg[3]
    print(q,"q-1 factor", n, "log2",a,"log3",b, "ord2",n_order(2,q),"ord3",n_order(3,q))
    for j in (2,1,0,-3):
        v=V[:,j] if j>=0 else V[:,-2]
        vh=np.fft.fft(v)/np.sqrt(q)
        z=np.where(np.abs(vh)<1e-8)[0]; z=z[z>0]
        if len(z)==0: print("  vec",j,"no zeros"); continue
        for m in (2,3,5,7):
            if n%m==0: print("  vec",j,"lam",round(w[j],6),"zeros",len(z),"log mod",m,"hist",np.bincount(lg[z]%m,minlength=m))
