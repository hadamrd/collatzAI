import sys, math, numpy as np
sys.path.insert(0, '/home/criteo/work/collatzAI/experiments')
import e316_resonant_exact as E
from bfG import bf
def Gv(n,k,D,cut):
    Jmax=min(D,k); f=np.zeros((Jmax+1,D),complex)
    for j in range(Jmax+1):
        inv=pow(3,-(1+j),1<<D)
        for B in range(j,D):
            M=1<<(D-B); f[j,B]=np.exp(-2j*np.pi*(inv%M)/M)
    Phi=np.zeros(D,complex); Phi[0]=f[0,0]
    for t in range(1,k):
        cs=np.concatenate([[0],np.cumsum(Phi)[:-1]]); Phi=f[t,:]*cs; Phi[:t]=0
    return Phi[:n+cut].sum()*math.exp(-E.lbinom(n-1,k-1))
for cut in (-1,1):
    w=max(abs(Gv(n,k,D,cut)-bf(n,k,D)) for n in range(2,10) for k in range(1,n+1) for D in (n+1,n+2,n+3))
    print("variant Phi[:n%+d] worst err"%cut, w)
