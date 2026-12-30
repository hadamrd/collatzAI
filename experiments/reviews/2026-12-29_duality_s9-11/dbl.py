import numpy as np, sys
from mirror import S_of, G_of
for q in [int(t) for t in sys.argv[1].split(",")]:
    G=G_of(q); w=np.sort(np.linalg.eigvalsh(S_of(q)))[::-1][1:]
    d=np.diff(w); pairs=(np.abs(d)<1e-10).sum()
    R=200; best=None
    inv3={}
    for j in range(-R,R+1): inv3.setdefault(pow(3,j,q),[]).append(j)
    for i in range(-R,R+1):
        for j in inv3.get((-pow(2,-i,q))%q,[]):
            L=abs(i)+abs(j); best=L if best is None or L<best else best
    print(q,"index",(q-1)//len(G),"-1 in G",(q-1) in G,"len(-1)",best,"near-equal adjacent eigenvalue pairs (<1e-10):",pairs,"of",len(w)-1, "top split",f"{w[0]-w[1]:.1e}")
