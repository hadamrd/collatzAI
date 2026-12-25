"""e400b: top eigenvalue Lambda_m(k,r) of the averaged block Gram matrix (Lanczos, matrix-free) against the depth-free bound R_m(r) of e400.
Check: does the gap R_m - Lambda_m stay positive as k grows? Usage: python e400b_lambda_k.py THETA m k [r=2]
"""
import sys; sys.path.insert(0, __import__('os').path.dirname(__file__))
from e400_block_bound import *
from scipy.sparse.linalg import LinearOperator, eigsh
t=float(sys.argv[1]); m=int(sys.argv[2]); k=int(sys.argv[3]); r=int(sys.argv[4]) if len(sys.argv)>4 else 2
A2,M6=consts(t); r%=3**(k-m); n=2*3**(k-m-1)
Gs=[[G(r+s*3**(k-m),i,t,J=60) for i in range(k-m+1,k+1)] for s in range(3**m)]
def mv(x):
    y=0
    for L in Gs:
        z=x
        for g in L: z=g@z
        for g in reversed(L): z=g.conj().T@z
        y=y+z
    return y/3**m
lam=eigsh(LinearOperator((n,n),matvec=mv,dtype=complex),k=1,which='LA',tol=1e-9)[0][0]
R=Rm(r,m,t)[0]; c0=M6*A2**(m-1)
print(f"t={t} m={m} k={k} r={r}: Lambda={lam:.6f} c={lam/c0:.5f}  R={R:.6f} R/c0={R/c0:.5f}  gap R-Lambda={R-lam:.5f}")
