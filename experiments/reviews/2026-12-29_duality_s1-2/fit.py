import json, numpy as np
d=json.load(open("qgrid.json"))
ks=np.arange(5,15); Q=np.array([d[f"{k},0"][0] for k in ks]); dg=np.array([d[f"{k},0"][1] for k in ks]); off=Q-dg
print("offdiag",np.round(off,4)); print("offdiag incr",np.round(np.diff(off),4)); print("incr ratios",np.round(np.diff(off)[1:]/np.diff(off)[:-1],3))
def rms(pred,y): return np.sqrt(np.mean((pred-y)**2))
for name,y in (("Q'",Q),("offdiag",off)):
    A=np.vstack([np.ones_like(ks),ks]).T; c=np.linalg.lstsq(A,y,rcond=None)[0]; print(name,"linear rms",rms(A@c,y))
    A=np.vstack([np.ones_like(ks),np.sqrt(ks)]).T; c=np.linalg.lstsq(A,y,rcond=None)[0]; print(name,"a+b sqrt k rms",rms(A@c,y))
    A=np.vstack([np.ones_like(ks),np.log(ks)]).T; c=np.linalg.lstsq(A,y,rcond=None)[0]; print(name,"a+b log k rms",rms(A@c,y))
    c=np.polyfit(ks,np.log(y),1); print(name,"exponential rms",rms(np.exp(np.polyval(c,ks)),y),"ratio",np.exp(c[0]))
    # extrapolate to k=40
# fit Q' = diag + (a + b log k) vs (a + b k)
for name,basis in (("lin",ks),("log",np.log(ks)),("sqrt",np.sqrt(ks))):
    A=np.vstack([np.ones_like(ks),basis]).T; c=np.linalg.lstsq(A,off,rcond=None)[0]; print("offdiag model",name,"coef",np.round(c,3))
