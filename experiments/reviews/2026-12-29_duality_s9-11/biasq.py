import sys, math, numpy as np
from math import gcd
from sympy import nextprime
from gap import S_sp
import scipy.sparse.linalg as sla
pairs=[(a,b) for a in range(1,9) for b in (1,2,3,4,6,8,9) if gcd(a,b)==1]
for Q in [int(t) for t in sys.argv[1].split(",")]:
    q=nextprime(Q); S=S_sp(q); w,V=sla.eigsh(S,k=6,which='LA',tol=1e-12,ncv=60); o=np.argsort(-w); w,V=w[o],V[:,o]
    rho=V[:,1]**2+V[:,2]**2
    r=[math.log(rho[(-a*pow(b,-1,q))%q]/rho[(a*pow(b,-1,q))%q]) for a,b in pairs]
    print(f"q={q} lam2,3 {w[1]:.6f},{w[2]:.6f} sign bias (top-2 density, e459 pair set) {math.exp(np.mean(r)):.3f}",flush=True)
