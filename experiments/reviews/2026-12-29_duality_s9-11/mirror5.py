import numpy as np, sys
from mirror import S_of
q=int(sys.argv[1]); S=S_of(q); w,V=np.linalg.eigh(S)
v=V[:,-2]; u=V[:,0]
vh=np.fft.fft(v)/np.sqrt(q); uh=np.fft.fft(u)/np.sqrt(q)
print(np.histogram(np.log10(np.abs(vh[1:])+1e-300),bins=[-300,-14,-12,-10,-8,-6,-4,-3,-2,-1,0])[0])
sup=np.abs(vh)>1e-9
D=np.zeros(q,complex); D[sup]=uh[sup]/vh[sup]
xi=np.arange(q); h=pow(2,-1,q)
# check D(h xi)/D(xi) and D(3h xi)/D(xi) on support edges
for name,mul in (("h",h),("3h",3*h%q)):
    j=xi*mul%q; ok=sup&sup[j]; ok[0]=False
    r=D[j[ok]]/D[ok]
    print(name,"ratio D(m xi)/D(xi): unique values (rounded):", np.unique(np.round(r,6))[:10], "count",ok.sum())
# zero set: closed under multiplication by what?
Z=set(np.where(~sup)[0])-{0}
for c in (h,3*h%q,2,3,q-1,pow(3,-1,q)):
    print("zero set * ",c," overlap", len(Z & {x*c%q for x in Z}),"/",len(Z))
