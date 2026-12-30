import numpy as np
from sympy import primerange
from mirror import S_of, chi_exists
R=150
rows=[]
for q in primerange(1000,1400):
    p2=[pow(2,i,q) for i in range(-R,R+1)]; p3={pow(3,j,q):[] for j in range(-R,R+1)}
    best_odd=10**9; best_any=10**9
    inv3={}
    for j in range(-R,R+1): inv3.setdefault(pow(3,j,q),[]).append(j)
    for ii,i in enumerate(range(-R,R+1)):
        for j in inv3.get(p2[ii],[]):
            if i==0 and j==0: continue
            L=abs(i-j)+abs(j)
            best_any=min(best_any,L)
            if i%2: best_odd=min(best_odd,L)
    w=np.sort(np.linalg.eigvalsh(S_of(q)))
    ext=abs(w[-2]+w[0])
    rows.append((q,chi_exists(q),best_odd,best_any,ext))
    print(q,chi_exists(q),"shortest odd relation",best_odd,"shortest relation",best_any,f"ext {ext:.1e}",flush=True)
import scipy.stats as st
nc=[r for r in rows if not r[1]]
print("non-chi primes: spearman(best_odd, log ext) =", st.spearmanr([r[2] for r in nc],[np.log10(r[4]+1e-17) for r in nc]))
