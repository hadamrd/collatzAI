import numpy as np, sys
from math import gcd
q1,q2,Hc=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])
rats=sorted({(a//gcd(a,b),b//gcd(a,b)) for b in range(1,Hc+1) for a in range(-Hc,Hc+1) if gcd(a,b)==1})
def S_of(q,maps):
    x=np.arange(q); A=np.zeros((q,q))
    for f in maps: A[x,f(x,q)%q]+=1/len(maps)
    return (A+A.T)/2
def inv(k,q): return pow(k,-1,q)
systems={
 "collatz x/2,(3x+1)/2":[lambda x,q:x*inv(2,q), lambda x,q:(3*x+1)*inv(2,q)],
 "x/2,(5x+1)/2":[lambda x,q:x*inv(2,q), lambda x,q:(5*x+1)*inv(2,q)],
 "x/2,(3x+7)/2":[lambda x,q:x*inv(2,q), lambda x,q:(3*x+7)*inv(2,q)],
 "x/2,(x+1)/2":[lambda x,q:x*inv(2,q), lambda x,q:(x+1)*inv(2,q)],
 "2x,x+1":[lambda x,q:2*x, lambda x,q:x+1],
 "x/3,(2x+1)/3":[lambda x,q:x*inv(3,q), lambda x,q:(2*x+1)*inv(3,q)],
}
def topspace(q,maps,k=2):
    w,V=np.linalg.eigh(S_of(q,maps)); return w[-1-k:-1],V[:,-1-k:-1],w,V
def R(V,q):
    idx=[a*pow(b,-1,q)%q for a,b in rats]; assert len(set(idx))==len(idx); return V[idx]
def cos(M1,M2):
    Q1,_=np.linalg.qr(M1); Q2,_=np.linalg.qr(M2); return np.linalg.svd(Q1.T@Q2,compute_uv=False)
rng=np.random.default_rng(0)
store={}
for name,maps in systems.items():
    w1,V1,W1,VV1=topspace(q1,maps); w2,V2,W2,VV2=topspace(q2,maps)
    M1,M2=R(V1,q1),R(V2,q2); store[name]=(M1,M2,VV1,VV2)
    m1=(M1**2).sum()/2; ipr=q2*((V2**4).sum(0)).mean()
    # control: top-2 at q1 vs eigenvectors 3-4 at q2
    c34=cos(M1,R(VV2[:,-5:-3],q2))
    print(f"{name:24s} lam q1 {np.round(w1[::-1],5)} q2 {np.round(w2[::-1],5)} | cos(top2,top2) {np.round(cos(M1,M2),3)} | cos(top2 q1, modes3-4 q2) {np.round(c34,3)} | mass on rats q1 {m1:.3f} (unif {len(rats)/q1:.3f}) IPR q2 {ipr:.1f}",flush=True)
names=list(systems)
print("cross-system cosines (system A at q1 vs system B at q2):")
for a in names:
    print("  ",a[:14].ljust(14)," ".join(f"{np.round(cos(store[a][0],store[b][1]),2)}" for b in names))
# envelope nulls
M2=store[names[0]][1]; env=np.sqrt((M2**2).sum(1))
H=np.array([max(abs(a),b) for a,b in rats]); envH=np.array([np.sqrt(np.mean(env[H==h]**2)) for h in H])
for nm,e in (("full envelope",env),("height-only envelope",envH)):
    cs=[cos(e[:,None]*rng.standard_normal((len(rats),2)), e[:,None]*rng.standard_normal((len(rats),2))) for _ in range(200)]
    cs=np.array(cs); print(f"null random 2-dim with {nm}: mean cosines {cs.mean(0).round(3)}, 95th pct {np.percentile(cs,95,axis=0).round(3)}; vs collatz-q2 space: ",
        np.array([cos(e[:,None]*rng.standard_normal((len(rats),2)),M2) for _ in range(200)]).mean(0).round(3))
