import numpy as np, math
a=math.log2(3)
for k in range(6,15):
    M=3**k; r=np.arange(M); N=np.zeros((k+1,M)); N[1,1%M]=1.0
    Ls={math.floor(a*k),math.ceil(a*k)}
    out=[]
    for L in range(2,max(Ls)+1):
        j=L-1; perm=(3*r+pow(2,j,M))%M; Mx=N.copy()
        for i in range(1,k): Mx[i+1]+=np.bincount(perm,weights=N[i],minlength=M)
        N=Mx
        if L in Ls:
            W=math.comb(L-1,k-1); P=N[k]/W; Q=M*(P**2).sum()
            null=M/W+1.5*(1-1/W)   # uniform on 2*3^(k-1) admissible residues
            coll=((N[k]*(N[k]-1)).sum())/2; ecoll=W*(W-1)/2/(2*M/3)
            out.append(f"L={L} mu={L/k:.3f} W/3^k={W/M:.4f} Q/Qadm={Q/null:.4f} pairs={coll:.0f} exp={ecoll:.1f} ratio={coll/ecoll:.3f}")
    print(k,' | '.join(out),flush=True)
