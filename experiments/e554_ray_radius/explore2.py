import math, numpy as np, sys
from explore import h, radius
def ok_ref(R, phi, N):
    # best functional per d with alpha grid + local refinement
    al = np.linspace(0, 2*math.pi, 721)[:-1]
    lo = -h(R, phi, np.array([math.pi]), N, 'dp')[0]
    worst=9; dw=None; aw=None
    for d in range(1, 400):
        if d > N and R**d*3/(3-R) < lo: break
        f = lambda a: -h(R, phi, a+math.pi, N, 'dp') - R**d*h(R, phi, a-d*phi, N, 'dp')
        m = f(al); i = int(np.argmax(m)); a0 = al[i]; w = 2*math.pi/720
        for _ in range(6):
            a2 = np.linspace(a0-w, a0+w, 41); m2 = f(a2); j = int(np.argmax(m2)); a0 = a2[j]; w /= 10
        mm = m2[j]
        if mm < worst: worst, dw, aw = mm, d, a0
    return worst, dw, aw
def rad(phi, N, lo=0.8, hi=0.97):
    for _ in range(22):
        mid=(lo+hi)/2
        if ok_ref(mid, phi, N)[0] > 1e-10: lo = mid
        else: hi = mid
    return lo, ok_ref(hi, phi, N)
for (p,q) in [(int(a),int(b)) for a,b in (x.split('/') for x in sys.argv[1:])]:
    phi = math.pi*p/q; N = 2*q
    rb = radius(phi, N, 'dp', np.array([0.0]))
    rc = rad(phi, N)
    print(f"phi={p}pi/{q}: Re+DP {rb[0]:.6f} (d={rb[1][1]}); best functional {rc[0]:.6f} (d={rc[1][1]}, alpha={rc[1][2]:.5f}); (3/4)^(1/{q})={0.75**(1/q):.6f}", flush=True)
