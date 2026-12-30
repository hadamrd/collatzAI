import numpy as np, scipy.stats as st
from sympy import primerange
from mirror import S_of, G_of
R=200
rows=[]
for q in primerange(1000,1400):
    inv3={}
    for j in range(-R,R+1): inv3.setdefault(pow(3,j,q),[]).append(j)
    best=10**9
    for i in range(-R,R+1):
        t=(-pow(2,-i,q))%q   # need 2^i 3^j = -1  -> 3^j = -2^{-i}
        for j in inv3.get(t,[]): best=min(best,abs(i-j)+abs(j) if False else abs(i)+abs(j))
    G=G_of(q); m1in=(q-1) in G
    w=np.sort(np.linalg.eigvalsh(S_of(q)))[::-1]; split=w[1]-w[2]
    rows.append((q,m1in,best,split))
    print(q,"-1 in <2,3>:",m1in,"shortest |i|+|j| with 2^i3^j=-1:",best if best<10**9 else None,f"split {split:.1e}",flush=True)
r=[x for x in rows if x[1]]
print("spearman(len, log split) among -1 in G:",st.spearmanr([x[2] for x in r],[np.log10(x[3]+1e-17) for x in r]))
print("splits when -1 not in G:",[f"{x[3]:.0e}" for x in rows if not x[1]])
