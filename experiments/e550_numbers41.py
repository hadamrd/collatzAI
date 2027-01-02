from fractions import Fraction as F
def T3(X): return 4*X**3-3*X
N=41; P=lambda x: T3(F(2*x-N,N-2))   # sigma = +1 for odd N
J=F(36,N-2)+F(64,(N-2)**3); kap=1-J
print("kappa",kap,float(kap))
adm1=[(a,b) for a in range(4,41) for b in range(4,39) if (a-b)%2==0 and 2-(-1)**a*(P(a)-P(b))<3*kap]
print("level t-1 admissible (t>=4 index):",adm1)
for (a,b) in adm1:
    d=(-1)**a*(a-b)//2; g=3*1-d
    print((a,b),"d",d,"g_t-2",g,"phi",float(2-(-1)**a*(P(a)-P(b))))
for (a,b) in [(40,28),(40,30),(40,32)]:
    if (a,b) not in adm1: continue
    phi1=2-(P(a)-P(b)); e2=9*kap-3*phi1
    hi=[x for x in range(3,40) if P(x)>1-e2]; lo=[x for x in range(3,40) if P(x)<-1+e2]
    g2=3-(a-b)//2
    L2=[(x,y) for x in range(3,a) for y in range(3,b) if (x-y)%2==0 and 2-(-1)**x*(P(x)-P(y))<e2]
    gs=sorted(set(3*g2-((-1)**x*(x-y)//2) for x,y in L2))
    print((a,b),"eta2 %.4f"%float(e2),"hi",hi,"lo",lo,"g_t-3 values",gs)
