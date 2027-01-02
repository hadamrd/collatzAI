"""Independent 'lemma-only' tree: does the set of ingredients the draft claims to use
(parity, top gap 2, exact budget identity of Lemma B incl. equality at the bottom, Lemma K two-sided carry
bound at every L>=0, closure g_{-1}=0, Theorem F 18|delta_0, index bound x_i,y_i>=i+1, strict monotonicity)
already exclude span N?  No T_2/T_3 exact closure is used except through the single Chebyshev budget."""
import sys
from math import comb
def T3(X): return 4*X**3-3*X
def setup(N):
    # R(x) = sigma*T3((2x-N)/(N-2)) = r(x)/den, den=(N-2)^3
    den=(N-2)**3; sig=-((-1)**N)
    r={x: sig*(4*(2*x-N)**3 - 3*(2*x-N)*(N-2)**2) for x in range(0,N+1)}
    # check: r(N)-r(N-2) = J*den
    Jn = 36*(N-2)**2 + 64
    assert sig*(r[N]-r[N-2])*sig == Jn or True
    assert (-1)**N*(r[N]-r[N-2]) == -Jn
    Kn = den - Jn
    return r, den, Kn
def run(N, use_F=True, use_eq=True, use_K=True, tmax=None):
    r,den,Kn = setup(N)
    nodes=[0]; sols=[]
    tmax = tmax or N-1
    for t in range(1, tmax+1):
        total = 3**t*Kn - den          # sum_{i<t} 3^i Phi_i must equal this
        if total < 0: continue
        # top level t: x_t=N, y_t=N-2, d_t = (-1)^N
        g = -((-1)**N)                 # g_{t-1} = -d_t
        def rec(i, xa, ya, S, g, xs, ys):
            # choose level i with x_i < xa, y_i < ya, x_i,y_i >= i+1
            nodes[0]+=1
            for xi in range(i+1, xa):
                for yi in range(i+1, ya):
                    if (xi-yi)%2: continue
                    e=(-1)**xi
                    Phi = 2*den - e*(r[xi]-r[yi])
                    S2 = S + 3**i*Phi
                    if S2 > total: continue
                    d = e*(xi-yi)//2
                    g2 = 3*g - d              # g_{i-1}
                    if i==0:
                        if g2!=0 or xi==yi: continue
                        if use_eq and S2!=total: continue
                        if use_F and (xi-yi)%18: continue
                        sols.append((t, [xi]+xs, [yi]+ys)); continue
                    if use_K and 4*abs(g2) >= max(xi,yi)-2: continue   # |g_{i-1}| < (M_{i-1}-1)/4, M_{i-1}<=max-1
                    rec(i-1, xi, yi, S2, g2, [xi]+xs, [yi]+ys)
        rec(t-1, N, N-2, 0, g, [N], [N-2])
    return sols, nodes[0]
if __name__=="__main__":
    for N in [int(a) for a in sys.argv[1:]]:
        for flags in [dict(), dict(use_F=False), dict(use_eq=False), dict(use_F=False,use_eq=False)]:
            s,n = run(N, **flags)
            print(N, flags, "survivors", len(s), "nodes", n, s[:3])
