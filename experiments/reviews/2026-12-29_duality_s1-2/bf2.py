import itertools
from collections import defaultdict, Counter
L,k=19,12; M=3**k; B=defaultdict(list)
for rest in itertools.combinations(range(1,L),k-1):
    js=(0,)+rest; c=0
    for j in js: c=3*c+2**j
    B[c%M].append(js)
span=Counter(); exact=0
for lst in B.values():
    for a,b in itertools.combinations(lst,2):
        diff=[i for i in range(k) if a[i]!=b[i]]
        span[(min(diff),max(diff))]+=1
print(sorted(span.items(),key=lambda x:-x[1])[:12])
print("pairs whose differing odd indices all < k/2:",sum(v for (lo,hi),v in span.items() if hi<k//2), "of", sum(span.values()))
