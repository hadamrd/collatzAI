import math, time, sys
from sympy import nextprime
from gap import lam2
for Q in [int(t) for t in sys.argv[1].split(",")]:
    q=nextprime(Q); t=time.time(); l2,l3=lam2(q); g=1-l2
    print(f"{q} gap {g:.5f} gap*log2q {g*math.log2(q):.4f} split {l2-l3:.1e} ({time.time()-t:.0f}s)",flush=True)
