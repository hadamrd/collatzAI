"""e388b: exact check of the frequency (Fourier) formula for phi_r = f_r(B_r(-1)):
  phi_r = sum_{xi mod 3^r} sum_{parity seq pi} G0(xi) * prod_{k>=1} |F_{pi_k}(xi W_k / 3^r)|^2,
  F_pi(t) = sum_{x = pi mod 2} p_x e(t x),  W_k = sum_{i=k}^{r-1} 3^i eps_i,  eps_i = (-1)^(pi_0+..+pi_i),
  G0 = first-letter factor (a != b, same parity, with the 3^(r-1) eps_0 (T(a)-T(b)) twist).
Check: against brute force over all r-blocks (signature criterion, g0 = -1).  Letters <= L (same truncation on both sides).
Usage: python e388b_phi_fourier_check.py r L [theta]
"""
import itertools, cmath, sys
from collections import defaultdict
th=float(sys.argv[3]) if len(sys.argv)>3 else 0.5; r=int(sys.argv[1]); L=int(sys.argv[2])
M2=3**(2*r); R=3**r
p={x:(1-th)*th**(x-1) for x in range(1,L+1)}
def sig(block,g0):
    g1=g0*(1+3**(r-1)); h0=pow(g0,-1,M2); h1=pow(g1,-1,M2); S=0;Y0=Y1=0
    for i,x in enumerate(block):
        S+=x; Y0+=3**i*pow(h0,S,M2); Y1+=3**i*pow(h1,S,M2)
    Y0%=M2; d=(Y1-Y0)%M2
    return (Y0%R,(d//3**(r-1))%R)
# brute force phi_r at -1
cl=defaultdict(list)
for b in itertools.product(range(1,L+1),repeat=r):
    w=1.0
    for x in b: w*=p[x]
    cl[sig(b,M2-1)].append((b[0],w))
brute=0.0
for lst in cl.values():
    tot=sum(w for _,w in lst); byA=defaultdict(float)
    for a,w in lst: byA[a]+=w
    brute+=tot*tot-sum(v*v for v in byA.values())
brute*=R
e=lambda t: cmath.exp(2j*cmath.pi*t)
T=lambda x:x*(x+1)//2
def F(par,t): return sum(p[x]*e(t*x) for x in p if x%2==par)
four=0.0; layer=defaultdict(float)
for pi in itertools.product((0,1),repeat=r):
    eps=[];s=0
    for k in range(r): s+=pi[k]; eps.append((-1)**s)
    W=[sum(3**i*eps[i] for i in range(k,r)) for k in range(r)]
    for xi in range(R):
        z=sum(p[a]*p[b]*e(xi*((b-a)*W[0]+3**(r-1)*eps[0]*(T(a)-T(b)))/R) for a in p for b in p if a!=b and a%2==pi[0] and b%2==pi[0])
        for k in range(1,r): z*=abs(F(pi[k],xi*W[k]/R))**2
        four+=z.real
        m=r; x=xi
        if xi:
            m=r
            while x%3==0: x//=3; m-=1
        else: m=0
        layer[m]+=z.real
print(f"r={r} L={L} th={th}: brute phi_r={brute:.12f}  fourier={four:.12f}  diff={abs(brute-four):.2e}")
print("by frequency level m (xi = 3^(r-m)*unit):", {m:round(v,10) for m,v in sorted(layer.items())})
