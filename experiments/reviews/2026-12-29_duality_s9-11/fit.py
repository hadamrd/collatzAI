import numpy as np
from scipy.optimize import curve_fit
d=np.array([[float(t) for t in l.split()[0:3:2]] for l in open('gapdata.txt')])
q,g=d[:,0],d[:,1]; L=np.log2(q)
models={"c/L":(lambda L,c:c/L,[1]),"c/L^2":(lambda L,c:c/L**2,[10]),"c/L^a":(lambda L,c,a:c/L**a,[1,1]),
 "c/(L+L0)^2":(lambda L,c,L0:c/(L+L0)**2,[10,1]),"a/L+b/L^2":(lambda L,a,b:a/L+b/L**2,[1,0]),"c/(L+L0)":(lambda L,c,L0:c/(L+L0),[1,0])}
for sel,name in ((q<=6000,"q<=6000"),(q>0,"all q<=3.7e5")):
    print(name, "n=",sel.sum())
    for k,(f,p0) in models.items():
        p,_=curve_fit(f,L[sel],g[sel],p0=p0,maxfev=20000); r=g[sel]-f(L[sel],*p)
        print(f"   {k:12s} params {np.round(p,4)}  rms rel resid {np.sqrt(np.mean((r/g[sel])**2)):.4f}")
