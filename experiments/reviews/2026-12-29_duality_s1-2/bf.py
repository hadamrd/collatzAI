import itertools, math
from collections import Counter
for (L,k) in ((14,9),(17,11),(19,12)):
    M=3**k; C=Counter(); W=0; S=[]
    for rest in itertools.combinations(range(1,L),k-1):
        c=0
        for j in (0,)+rest: c=3*c+2**j
        C[c%M]+=1; W+=1
    pairs=sum(v*(v-1)//2 for v in C.values()); exp=W*(W-1)/2/(2*M/3)
    # tie analysis: of colliding pairs, how many differ only in the first r odd positions?
    print(L,k,W,"pairs",pairs,"random-exp",round(exp,1),"ratio",round(pairs/exp,3),"pairs/word",round(pairs/W,4))
