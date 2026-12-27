"""e431b: list the tied flat pairs of the heavy classes S_K = 10, 11, 12 at K = 4 (theta = 1/2, s = 1) and the nonzero pattern of
the carry vector w (wall.md 7.15 addendum).  Usage: python e431b_zero_classes.py
"""
import sys, itertools
from collections import Counter
sys.argv=['x','1','2','1','4','10']
src=open('e431_carry_mixing.py').read().split('bysum = defaultdict(list)')[0]
exec(src)
acc=lambda x:[sum(x[:i+1]) for i in range(len(x))]
for SK in (10, 11, 12):
    ws=[w for w in itertools.product(range(1,11),repeat=4) if sum(w)==SK]
    cnt=Counter(); ex=[]
    for x in ws:
        for y in ws:
            if x[0]==y[0]: continue
            Sx,Sy=acc(x),acc(y)
            for c in centres:
                if flat_at(Sx,Sy,c,4):
                    v=wvec(Sx,Sy,c); Z=tuple(p-q for p,q in zip(Sx,Sy))[:-1]
                    cnt[(v[0]!=0, v[1]!=0, v[2]!=0)]+=1
                    if len(ex)<8: ex.append((x,y,c,Z,v))
    print("S_K =",SK," nonzero pattern of (w0,w1,w2) counts:",dict(cnt))
    for e in ex: print("   ",e)
