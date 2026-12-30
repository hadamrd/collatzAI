import numpy as np, math, sys, json
KMAX=int(sys.argv[1]); OFF=range(-2,9)
res={}
for k in range(4,KMAX+1):
    M=3**k; r=np.arange(M); N=np.zeros((k+1,M)); N[1,1%M]=1.0
    Lmax=2*k+max(OFF)
    for L in range(2,Lmax+1):
        # N currently = words with odd positions among 0..L-2 -> shape (L-1, .); process position j=L-1
        j=L-1
        perm=(3*r+pow(2,j,M))%M
        Mx=N.copy()
        for i in range(1,k): Mx[i+1]+=np.bincount(perm,weights=N[i],minlength=M)
        N=Mx
        if L-2*k in OFF:
            W=math.comb(L-1,k-1); P=N[k]/N[k].sum(); assert abs(N[k].sum()-W)<1e-6*W
            Q=M*(P**2).sum()*2/3; diag=(2/3)*M/W
            res[(k,L-2*k)]=(Q,diag)
    print(k, ' '.join(f"{res[(k,o)][0]:.4f}" for o in OFF), "| diag@2k %.4f"%res[(k,0)][1], flush=True)
json.dump({f"{a},{b}":v for (a,b),v in res.items()},open("qgrid.json","w"))
