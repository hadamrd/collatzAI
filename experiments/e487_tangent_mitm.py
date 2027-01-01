"""e487: meet-in-the-middle for order-k cores at h = -1 (paper/tangent_pairs_course.md, I91).

State after a step, in normalized coordinates (shift so that S' = 0): (delta = S - S', G), where
G = sum_{m>=0} 3^m (c(sigma_m) - c(sigma'_m)) is the exact vector the future must produce (c_j(s) = (-1)^s C(s,j),
polynomial binomials, j = 0..k). Forward: G = -(-1)^{S'} V(-S') t with t = T/3^l (V_{ji} = C(n, j-i)).
Backward step (prepend (a',b') to state (delta', G')): delta = delta' - a' + b',
   G = c(delta' + b') - c(b') + 3 (-1)^{b'} V(b') G'     [depends on b' only; a' only shifts delta].
Last step of a core from (delta, .): G = c(delta + a) - c(b), delta + a != b.
Forward search to weight eps_f (frontier = first node below eps_f), backward search to eps_b with the
HEURISTIC filter max|G_j| <= B and |delta| <= D, states merged (DP). Match on (delta, G).
G_k ~ [direct cores + sum_frontier Wf * Wb] / (1 - theta^2). Partial sums are lower bounds; the filter
B is not proven safe (check: k = 3 must reproduce e485's 3.752830e-35).
Usage: python3 e487_tangent_mitm.py K THETA EPS_F EPS_B B D [MAXLEV]
"""
import sys
from collections import defaultdict
K=int(sys.argv[1]); th=float(sys.argv[2]); ef=float(sys.argv[3]); eb=float(sys.argv[4]); B=int(float(sys.argv[5])); D=int(sys.argv[6])
MAXLEV=int(sys.argv[7]) if len(sys.argv)>7 else 30
AMAX=400
p=[0.0]+[(1-th)*th**(a-1) for a in range(1,AMAX+1)]
def binom(n,j):
    r=1
    for i in range(j): r=r*(n-i)
    f=1
    for i in range(2,j+1): f*=i
    return r//f
def c(s): sg=-1 if s&1 else 1; return [sg*binom(s,j) for j in range(K+1)]
def V(n,G): return [sum(binom(n,j-i)*G[i] for i in range(j+1)) for j in range(K+1)]
def eqf(d): return 3*(1-th)*th**abs(d)/(1+th)
# forward
Wf=defaultdict(float); direct=[0.0]; nf=[0]
def fwd(L,S,Sp,T,w):
    for a in range(1,AMAX+1):
        wA=w*3*p[a]
        if wA*p[1]<eb*ef*1e-6: break
        S2=S+a; cA=c(S2)
        for b in range(1,AMAX+1):
            if L==0 and (a==b or (a!=1 and b!=1)): continue
            w2=wA*p[b]
            if w2<eb*ef*1e-6: break
            Sp2=Sp+b; cB=c(Sp2); m=3**(L+1)
            T2=[T[j]+3**L*(cA[j]-cB[j]) for j in range(K+1)]
            if any(x%m for x in T2): continue
            zero=not any(T2)
            if zero and S2==Sp2: continue
            nf[0]+=1
            if zero: direct[0]+=w2*eqf(Sp2-S2)
            if w2<ef:
                t=[x//m for x in T2]; sg=1 if Sp2&1 else -1
                G=tuple(sg*x for x in V(-Sp2,t)); Wf[(S2-Sp2,G)]+=w2
            else: fwd(L+1,S2,Sp2,T2,w2)
fwd(0,0,0,[0]*(K+1),1.0)
# backward
cur=defaultdict(float)
for dl in range(-D,D+1,2):
    for a in range(1,AMAX+1):
        if 3*p[a]*p[1]<eb: break
        for b in range(1,AMAX+1):
            w=3*p[a]*p[b]
            if w<eb: break
            s=dl+a
            if (s-b)%2 or s==b: continue
            G=tuple(x-y for x,y in zip(c(s),c(b)))
            if max(abs(x) for x in G)>B: continue
            cur[(dl,G)]+=w*eqf(s-b)
Wb=defaultdict(float)
for k_,v in cur.items(): Wb[k_]+=v
nb=len(cur); lev=1
while cur and lev<MAXLEV:
    nxt=defaultdict(float)
    for (dl,G),w in cur.items():
        for bp in range(1,AMAX+1):
            if w*3*p[1]*p[bp]<eb: break
            sg=-1 if bp&1 else 1
            cc=c(dl+bp); cb=c(bp); VG=V(bp,G)
            Gp=tuple(cc[j]-cb[j]+3*sg*VG[j] for j in range(K+1))
            if max(abs(x) for x in Gp)>B: continue
            for ap in range(1,AMAX+1):
                w2=w*3*p[ap]*p[bp]
                if w2<eb: break
                if (ap-bp)%2: continue
                dp=dl-ap+bp
                if abs(dp)>D: continue
                if dp==0 and not any(Gp): continue
                nxt[(dp,Gp)]+=w2
    for k_,v in nxt.items(): Wb[k_]+=v
    nb+=len(nxt); cur=nxt; lev+=1
tot=direct[0]+sum(w*Wb.get(s,0.0) for s,w in Wf.items())
print(f"k={K} theta={th} eps_f={ef:g} eps_b={eb:g} B={B:g} D={D}: forward nodes {nf[0]}, frontier states {len(Wf)}, backward states {nb} (levels {lev})")
print(f"  direct {direct[0]/(1-th*th):.6e}   G_{K} = {tot/(1-th*th):.6e}   theta^({K}) - 1/2 ~ {1.5*tot/(1-th*th)/4:.4e}")
