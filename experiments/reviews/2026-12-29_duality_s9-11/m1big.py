from sympy import n_order
import sys
for q in [int(t) for t in sys.argv[1].split(",")]:
    # -1 in <2,3>?  <2,3> is cyclic subgroup of cyclic group; -1 in G iff G has even order... compute via orders
    from math import gcd
    o2=n_order(2,q); o3=n_order(3,q); n=q-1
    # |G| = lcm-type: G=<2,3> in cyclic group of order n: |G| = lcm(o2,o3)
    from sympy import ilcm
    G=ilcm(o2,o3); m1=(G%2==0)
    R=60; best=None
    p3={}
    for j in range(-R,R+1): p3.setdefault(pow(3,j,q),[]).append(j)
    for i in range(-R,R+1):
        for j in p3.get((-pow(2,-i,q))%q,[]):
            L=abs(i)+abs(j); best=L if best is None or L<best else best
    print(q,"|G|",G,"index",n//G,"-1 in G",m1,"shortest word (|i|+|j|<=",2*R,")",best)
