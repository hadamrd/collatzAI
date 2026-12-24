"""e386: probe. Is CONJ M (the -1 coset maximizes f_r) a set inclusion, charged(B) subset of charged(B_r(-1))?
Claim tested: the share of B's charged-pair weight whose pair is also charged on B_r(-1).
If it were 1 for every B, then f_r(B) <= f_r(B_r(-1)) = phi_r would be immediate.  Result (r=4, letters<=9, theta=0.501):
the share is 0.000 on every shell-1 coset and 0.21-0.26 on shell-2 cosets.  So there is no inclusion: any proof of CONJ M must
compare weights of *different* pair families (no coupling of identical pairs).  Control: f(-1) here = 0.005692, against
phi_4 = 0.00574 (e235, letters<=30), consistent with letter truncation.
Usage: python e386_charged_inclusion_probe.py [r=4] [L=9]
"""
import itertools, sys
from collections import defaultdict
th=0.501; L=int(sys.argv[2]) if len(sys.argv)>2 else 9; r=int(sys.argv[1]) if len(sys.argv)>1 else 4
M2=3**(2*r); R=3**r
def sig(block,g0):
    g1=g0*(1+3**(r-1)); h0=pow(g0,-1,M2); h1=pow(g1,-1,M2)
    S=0;Y0=Y1=0
    for i,x in enumerate(block):
        S+=x; Y0+=3**i*pow(h0,S,M2); Y1+=3**i*pow(h1,S,M2)
    Y0%=M2; d=(Y1-Y0)%M2
    return (Y0%R,(d//3**(r-1))%R)
blocks=list(itertools.product(range(1,L+1),repeat=r))
wt={b:1.0 for b in blocks}
for b in blocks:
    w=1.0
    for x in b: w*=(1-th)*th**(x-1)
    wt[b]=w
def charged_pairs(g0):
    cl=defaultdict(list)
    for b in blocks: cl[sig(b,g0)].append(b)
    out=set()
    for lst in cl.values():
        for u in lst:
            for v in lst:
                if u[0]!=v[0]: out.add((u,v))
    return out
Cm1=charged_pairs(M2-1)
fm1=R*sum(wt[u]*wt[v] for u,v in Cm1)
print(f"r={r} L={L}  f(-1)~{fm1:.6f}  #pairs {len(Cm1)}")
for g0 in range(2,3**(r-1),3):
    if g0%3**(r-1)==3**(r-1)-1: continue
    C=charged_pairs(g0)
    f=R*sum(wt[u]*wt[v] for u,v in C); inside=R*sum(wt[u]*wt[v] for u,v in C if (u,v) in Cm1)
    s=0; x=g0+1
    while x%3==0: s+=1; x//=3
    print(f"g0={g0:4d} s={s} f={f:.6f} ratio f/f(-1)={f/fm1:.3f}  share of B-charged weight also charged at -1: {inside/f if f else 1:.3f}")
