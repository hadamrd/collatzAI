"""e391: excess law near -1. For every depth-r coset B of the minus half (e224 dumps, letters <= A), the ratio
  f_r(B)/phi_r grouped by excess e = r - s (s = v3(g0+1)) and the first digit u of (g0+1)/3^s.
Claim checked (VERIFIED pattern, not a mechanism): the ratio depends mainly on e and is stable in r.
Mechanism test: e391b (share of a neighbour coset charged weight that is also charged at -1).
Usage: python e391_excess_law.py data/e224_dump_r7_0.5_0.6.json
"""
import json, sys
from collections import defaultdict
fn=sys.argv[1]; d=json.load(open(fn)); ncol=len(next(iter(d.values())))
def shell(g0,r):
    x=g0+1; s=0
    while x%3==0 and s<r-1: s+=1; x//=3
    return s, (x%3 if s<r-1 else 0)
for col in range(ncol):
    phi={}; rows=[]
    for k,v in d.items():
        r,g0=map(int,k.split(',')); s,u=shell(g0,r)
        if s==r-1: phi[r]=v[col]
        rows.append((r,s,u,v[col]))
    tab=defaultdict(dict)
    for r,s,u,f in rows:
        if s==r-1: continue
        e=r-s; key=(e,u)
        tab[key].setdefault(r,[]).append(f/phi[r])
    print(f"{fn} column {col}:  f_r(B)/phi_r by excess e=r-s and first digit u of (g0+1)/3^s: mean [min,max] (count) per r")
    for key in sorted(tab):
        print("  e=%d u=%d: "%key + "  ".join(f"r{r}:{sum(v)/len(v):.3f}[{min(v):.3f},{max(v):.3f}]({len(v)})" for r,v in sorted(tab[key].items())))
