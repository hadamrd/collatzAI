import itertools, math, sys
def T(x,d): return x//2 if x%2==0 else (3*x+d)//2
cyc_m1={1,5,7,10,17,25,37,55,82,41,61,91,136,68,34}
cyc_p1={1,2}
bad=0; tot=0
LMAX=int(sys.argv[1])
for L in range(2,LMAX+1):
  for k in range(1,L+1):
    D=2**L-3**k; d=1 if D>0 else -1; M=3**k; Dm=abs(D); inv=pow(Dm,-1,M)
    W=math.comb(L-1,k-1); near=abs(L-k*math.log2(3))<1.6
    small=[]
    for rest in itertools.combinations(range(1,L),k-1):
      js=(0,)+rest; c=0
      for j in js: c=3*c+2**j
      m=c*inv%M
      num=2**L*m-d*c; assert num%M==0; n0=num//M
      # check n0 follows v and lands at m
      x=n0; ok=n0>0; S=set(js)
      for t in range(L):
        if (x%2==1)!=(t in S): ok=False;break
        x=T(x,d)
      ok = ok and x==m; tot+=1
      if not ok: bad+=1
      if near and W>=2000 and m< M/W: small.append((m,n0))
    if near and W>=2000:
      cs = cyc_m1 if d<0 else cyc_p1
      ms=sorted(set(s[0] for s in small))
      print(L,k,d,"#small",len(small),"values",ms[:15],"non-cycle:",[x for x in ms if x not in cs][:10], "starts n0:",sorted(set(s[1] for s in small))[:10])
print("words",tot,"backward-integrality failures",bad)
