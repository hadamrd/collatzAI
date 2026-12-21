"""e331: does the mean layer energy E_k = E[pi_k delta_k^2] obey a low-order linear recurrence? (orders 28, P(2))
Prony / least squares fit of order q = 1..4 on exact e324 data; a small closed finite-state recursion would give
residual ~ 1e-12. Result (K = 12): residual >= 3e-4 (shell 1), so no closure of order <= 4.
Usage: python e331_energy_prony.py file.npz
"""
import numpy as np, sys
d=np.load(sys.argv[1]); K=int(d['K']); base=d['base']; PI=d['PI']; Q=d['Q']
MK=3**K; dl=-np.ones(MK,np.int64); p=1
for j in range(3**(K-1)): dl[p]=j; p=p*4%MK
m=dl[(-base)%MK]
dQ=np.diff(Q,axis=1)
for name,mask in (("all",np.ones(len(m),bool)),("shell1",m%3!=0)):
    E=np.array([ (PI[mask,k]*dQ[mask,k-1]**2).mean() for k in range(1,K+1)])
    print(name,"E_k:",np.array2string(E,precision=4))
    print("  ratios:",np.round(E[1:]/E[:-1],5))
    # Prony: fit E_{k} = sum_j c_j E_{k-j}, order q, on k>=3; report roots and residual
    for q in (1,2,3,4):
        rows=[E[k-q:k][::-1] for k in range(q+2,len(E))]; y=E[q+2:]
        A=np.array(rows); c,res,_,_=np.linalg.lstsq(A,y,rcond=None)
        rel=np.linalg.norm(A@c-y)/np.linalg.norm(y)
        roots=np.roots(np.concatenate([[1],-c]))
        print(f"  order {q}: rel resid {rel:.2e}  roots {np.round(roots,4)}")
