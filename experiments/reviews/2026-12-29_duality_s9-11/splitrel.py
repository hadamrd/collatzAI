import numpy as np, scipy.stats as st
from sympy import primerange
from mirror import S_of
R=150
rows=[]
for q in primerange(1000,1400):
    inv3={}
    for j in range(-R,R+1): inv3.setdefault(pow(3,j,q),[]).append(j)
    rel=[]
    for i in range(-R,R+1):
        for j in inv3.get(pow(2,i,q),[]):
            if (i,j)!=(0,0): rel.append((abs(i-j)+abs(j), max(abs(i),abs(j)), abs(i)*np.log(2)+abs(j)*np.log(3) , i%2, (i,j)))
    w=np.sort(np.linalg.eigvalsh(S_of(q)))[::-1]
    split=w[1]-w[2]
    Lany=min(r[0] for r in rel); Leven=min([r[0] for r in rel if r[3]==0]+[999])
    # archimedean size of relation: min over relations of max(2^|i|,3^|j|) -> log
    Larch=min(max(abs(r[4][0])*np.log2(2), abs(r[4][1])*np.log2(3)) for r in rel)
    rows.append((q,split,Lany,Leven,Larch))
for k,name in ((2,"word length any"),(3,"word length even-i"),(4,"log2 max(2^|i|,3^|j|)")):
    print(name, st.spearmanr([r[k] for r in rows],[np.log10(r[1]+1e-17) for r in rows]))
for r in rows[:15]: print(r)
