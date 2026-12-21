import sys, itertools, cmath, math
sys.path.insert(0, '/home/criteo/work/collatzAI/experiments')
import e316_resonant_exact as E
def comps(n,k):
    for cuts in itertools.combinations(range(1,n),k-1):
        pts=(0,)+cuts+(n,)
        yield [pts[i+1]-pts[i] for i in range(k)]
def bf(n,k,D):
    tot=0; N=0
    for a in comps(n,k):  # a[0]=a_1,...,a[k-1]=a_k
        B=0; ph=1
        for j in range(k):     # B_j = a_k+...+a_{k-j+1}, term i=k-1-j
            if B < D:
                M=1<<(D-B); v=pow(3,-(1+j),M)   # {3^{-1-j} 2^{B-D}}_2 = (3^{-1-j} mod 2^{D-B})/2^{D-B}
                ph*=cmath.exp(-2j*math.pi*v/M)
            B+=a[k-1-j]
        tot+=ph; N+=1
    return tot/N
worst=0
for n in range(1,12):
    for k in range(1,n+1):
        for D in list(range(1,n+1))+[n+1,n+2,n+3,n+7]:
            g=E.G(n,k,D); b=bf(n,k,D); e=abs(g-b); worst=max(worst,e)
            if e>1e-12: print("MISMATCH",n,k,D,g,b)
print("worst err",worst)
# wrong variant: truncate at Phi[:n-1] or Phi[:n+1]
