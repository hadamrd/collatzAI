"""e391b: neighbour cosets of -1 (shell r-2) at depth r: share of their charged weight (exact brute force, letters <= L,
theta = 1/2) whose pair is also charged on B_r(-1), and share of phi_r carried on B.  Tests the inheritance mechanism.
Usage: python e391b_neighbour_overlap.py r L
"""
import itertools, sys
from collections import defaultdict
th=0.5; r=int(sys.argv[1]); L=int(sys.argv[2])
M2=3**(2*r); R=3**r
def sigs(g0):
    g1=g0*(1+3**(r-1)); h0=pow(g0,-1,M2); h1=pow(g1,-1,M2)
    P0=[pow(h0,s,M2) for s in range(r*L+1)]; P1=[pow(h1,s,M2) for s in range(r*L+1)]
    out={}
    for b in blocks:
        S=0;Y0=Y1=0
        for i,x in enumerate(b): S+=x; Y0+=3**i*P0[S]; Y1+=3**i*P1[S]
        Y0%=M2; dd=(Y1-Y0)%M2; out[b]=(Y0%R,(dd//3**(r-1))%R)
    return out
blocks=list(itertools.product(range(1,L+1),repeat=r))
wt={}
for b in blocks:
    w=1.0
    for x in b: w*=(1-th)*th**(x-1)
    wt[b]=w
def charged(g0):
    sg=sigs(g0); cl=defaultdict(list)
    for b,s in sg.items(): cl[s].append(b)
    out={}
    for lst in cl.values():
        if len(lst)<2: continue
        for u in lst:
            for v in lst:
                if u[0]!=v[0]: out[(u,v)]=wt[u]*wt[v]
    return out
Cm=charged(M2-1); fm=R*sum(Cm.values())
for g0 in (3**(r-2)-1, 2*3**(r-2)-1):
    C=charged(g0); f=R*sum(C.values()); inside=R*sum(w for k,w in C.items() if k in Cm)
    print(f"r={r} L={L} g0={g0} (shell {r-2}): f/phi={f/fm:.3f}; share of B's charged weight also charged at -1: {inside/f:.3f}; share of phi's weight charged on B: {inside/fm:.3f}",flush=True)
