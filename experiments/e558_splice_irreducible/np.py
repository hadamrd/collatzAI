import sys
from math import gcd
def Wc(u):
    T = sum(u); S = 0; d = {}
    for i, a in enumerate(u):
        S += a; d[T - S] = d.get(T - S, 0) + 3**i
    return d
def coeffs(m, k):
    u2 = (3,) + (2,) * m + (1, 1); v2 = (1, 1) + (2,) * m + (3,)
    U = (4, 1, 2) + (1,) * k + u2; V = (1, 5, 1) + (1,) * k + v2
    a, b = Wc(U), Wc(V); n = max(list(a) + list(b))
    return [a.get(e, 0) - b.get(e, 0) for e in range(n, -1, -1)]   # high to low
def divlin(cs, r):
    out=[];acc=0
    for c in cs: acc=acc*r+c; out.append(acc)
    assert out[-1]==0; return out[:-1]
def v3(n):
    if n==0: return None
    k=0
    while n%3==0: n//=3;k+=1
    return k
def hull(low):  # low: list of coefficients low->high ; returns segments (x0,x1,y0,y1)
    pts=[(i,v3(c)) for i,c in enumerate(low) if c!=0]
    H=[]
    for p in pts:
        while len(H)>=2:
            (x1,y1),(x2,y2)=H[-2],H[-1]
            # remove H[-1] if it lies on or above segment H[-2]->p
            if (y2-y1)*(p[0]-x1) >= (p[1]-y1)*(x2-x1): H.pop()
            else: break
        H.append(p)
    return [(H[i][0],H[i+1][0],H[i][1],H[i+1][1]) for i in range(len(H)-1)]
k=int(sys.argv[3]) if len(sys.argv)>3 else 12
for m in range(int(sys.argv[1]),int(sys.argv[2])+1):
    cs=coeffs(m,k); h=divlin(cs,0); h=divlin(h,1)
    low=h[::-1]
    segs=hull(low)
    print(m, "deg",len(h)-1, [(x1-x0, y0-y1, gcd(x1-x0,y0-y1)) for x0,x1,y0,y1 in segs])
