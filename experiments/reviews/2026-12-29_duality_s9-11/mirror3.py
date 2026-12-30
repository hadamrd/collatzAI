import numpy as np, sys
from mirror import S_of
for q in [int(t) for t in sys.argv[1].split(",")]:
    S=S_of(q); w,V=np.linalg.eigh(S)
    v=V[:,-2]; u=V[:,0]
    print(q, "lam2",w[-2],"lammin",w[0],"lam3",w[-3], "lam_2nd_min", w[1])
    print("  max| |u|-|v| | =", np.abs(np.abs(u)-np.abs(v)).max(), " also vs lam3 vec:", np.abs(np.abs(u)-np.abs(V[:,-3])).max())
    # support sizes
    for name,y in (("v",v),("u",u)):
        s=np.abs(y)>1e-8; print("  ",name,"support",s.sum(), "IPR", q*(y**4).sum())
    # Fourier side
    vh=np.fft.fft(v)/np.sqrt(q); uh=np.fft.fft(u)/np.sqrt(q)
    print("  Fourier |uh|-|vh| perm-check: sorted diff", np.abs(np.sort(np.abs(uh))-np.sort(np.abs(vh))).max(), "pointwise",np.abs(np.abs(uh)-np.abs(vh)).max())
    print("  Fourier support v:", (np.abs(vh)>1e-8).sum(), " u:", (np.abs(uh)>1e-8).sum())
