import numpy as np, sys
from sympy import primerange, n_order
def S_of(q,d=1):
    h=pow(2,-1,q); x=np.arange(q); A=np.zeros((q,q)); A[x,x*h%q]+=.5; A[x,(3*x+d)*h%q]+=.5; return (A+A.T)/2
def G_of(q):
    g={1}; fr=[1]
    while fr:
        nf=[]
        for t in fr:
            for y in (2*t%q,3*t%q):
                if y not in g: g.add(y); nf.append(y)
        fr=nf
    return g
def chi_exists(q):
    # character of (Z/q)^* with chi(2)=-1, chi(3)=1: discrete logs wrt primitive root
    from sympy import primitive_root, discrete_log
    g=primitive_root(q); n=q-1
    a=discrete_log(q,2,g); b=discrete_log(q,3,g)
    # chi(g)=e(k/n): need k*a = n/2 mod n, k*b = 0 mod n
    for k in range(n):
        if (k*a)%n==n//2 and n%2==0 and (k*b)%n==0: return True
    return False
if __name__=="__main__":
  for q in primerange(int(sys.argv[1]),int(sys.argv[2])):
      w=np.sort(np.linalg.eigvalsh(S_of(q)))
      nt=w[:-1]  # remove top eigenvalue 1 (constant)
      full=np.abs(np.sort(nt)+np.sort(-nt)[::1]).max()
      ext=abs(w[-2]+w[0])
      G=G_of(q); idx=(q-1)//len(G)
      print(q, f"ext {ext:.1e} fullspec {full:.1e} chi {chi_exists(q)} index {idx} |G| {len(G)} q%4 {q%4} q%3 {q%3} q%8 {q%8} q%12 {q%12}",flush=True)
