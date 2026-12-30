import numpy as np
from scipy.optimize import curve_fit
H=2.0**np.arange(4,18); g=np.array([0.14091,0.11547,0.09952,0.08480,0.07363,0.06484,0.05740,0.05150,0.04628,0.04186,0.03814,0.03484,0.03196,0.02945]); L=np.log2(H)
models={"c/L":(lambda L,c:c/L,[1]),"c/L^2":(lambda L,c:c/L**2,[10]),"c/L^a":(lambda L,c,a:c/L**a,[1,1]),
 "c/(L+L0)^2":(lambda L,c,L0:c/(L+L0)**2,[10,1]),"a/L+b/L^2":(lambda L,a,b:a/L+b/L**2,[1,0])}
for lo,hi,name in ((4,9,"H=16..512 (doc range)"),(4,17,"H=16..131072"),(10,17,"H=1024..131072")):
    s=(L>=lo)&(L<=hi); print(name)
    for k,(f,p0) in models.items():
        p,_=curve_fit(f,L[s],g[s],p0=p0,maxfev=20000); r=g[s]-f(L[s],*p)
        print(f"   {k:12s} {np.round(p,3)} rms rel resid {np.sqrt(np.mean((r/g[s])**2)):.4f}")
loc=np.diff(np.log(g))/np.diff(np.log(L)); print("local exponent -dlog gap/dlog L:",np.round(-loc,2))
# map mod-q gaps to H_eff
qd=np.array([[float(t) for t in l.split()[0:3:2]] for l in open('gapdata.txt')]); qd=np.vstack([qd,[[10000019,0.02811],[20000003,0.02610]]])
for q,gq in qd[[9,15,20,26,30,35,36,37,38,39,40]]:
    Le=np.interp(-np.log(gq),-np.log(g),L, right=np.nan)
    if np.isnan(Le): Le=L[-1]+(np.log(g[-1])-np.log(gq))/(-loc[-1]/L[-1])  # crude
    print(f"q={int(q):9d} gap {gq:.5f} -> box log2 H_eff {Le:.2f};  log2 sqrt q {np.log2(q)/2:.2f};  H_eff/sqrt q = {2**Le/np.sqrt(q):.2f}")
