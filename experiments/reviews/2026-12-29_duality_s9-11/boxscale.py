import sys, math, numpy as np, time
from box import build, top, bfs_radius, index_of
for H in [int(t) for t in sys.argv[1].split(",")]:
    t=time.time(); n,ab,D,A=build(H); w,V=top(A,k=3)
    dist=bfs_radius(A, index_of(n,D,0,1)); reach=(dist>=0).mean(); R=dist.max(); Rm=dist[dist>=0].mean()
    g=1-w[0]
    print(f"H={H:6d} N={len(n):8d} lam {np.round(w,6)} gap {g:.5f} gap*log2H {g*math.log2(H):.3f} gap*log2H^2 {g*math.log2(H)**2:.2f} | BFS from 0: reach {reach:.3f} ecc {R} mean {Rm:.1f} gap*ecc {g*R:.3f} gap*ecc^2 {g*R*R:.2f} ({time.time()-t:.0f}s)",flush=True)
