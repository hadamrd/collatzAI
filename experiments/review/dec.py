import sys, math, numpy as np
sys.path.insert(0, '/home/criteo/work/collatzAI/experiments')
import e316_resonant_exact as E, e322_merge as M
F=M.rows(); phi2=F[0]; NB=34
d={b:F[b][-1] for b in range(0,66)}
for n in range(1,NB+1): d[-n]=E.mu_res(n,-1,0.5,phi2)
bs=sorted(d); D=np.array([d[b] for b in bs]); B=np.array(bs)
print("|d(b)| decay:")
for b in [-34,-30,-25,-20,-15,-10,-5,0,5,10,15,20,25,30,40,50,60,65]: print(f"  b={b:4d} |d|={abs(d[b]):.3e}")
# rates
for lo,hi in [(-34,-20),(-20,-8),(8,20),(20,40),(40,60)]:
    print(f"  rate per step on [{lo},{hi}]: {(abs(d[hi])/abs(d[lo]))**(1/(hi-lo)) if lo>0 else (abs(d[lo])/abs(d[hi]))**(1/(hi-lo)):.3f}")
print("sum |b||d(b)| =", np.sum(np.abs(B)*np.abs(D)), " sum|b|^3|d| =", np.sum(np.abs(B)**3*np.abs(D)))
Sd=D.sum(); Sb=(B*D).sum()
for name,S in [("b-1/2 (note)",Sb-0.5*Sd),("b+1/2",Sb+0.5*Sd),("b",Sb)]:
    print(f"  const with {name}: {abs(S)/math.sqrt(math.pi):.4f}")
print("  sum d =",Sd)
# task 4: X_1 = sum_a sum_b |B^a c|^2  vs Z_1 = sum_b |d|^2  (u=1)
c=0.5*(D[:-1]-D[1:])   # c(b) for b in bs[:-1]; d(66)~0 => append
c=np.append(c,0.5*D[-1])
Z=np.sum(np.abs(D)**2)
pad=4000; x=np.concatenate([np.zeros(pad,complex),c,np.zeros(pad,complex)])
X=0.0; amax=20000
for a in range(amax):
    X+=np.sum(np.abs(x)**2)
    x=0.5*(x+np.roll(x,-1))
tail_rate=np.sum(np.abs(x)**2)
print(f"Z_1 = {Z:.10f}   X_1(a<{amax}) = {X:.10f}  last term {tail_rate:.2e} (~a^-1.5 tail ~ {tail_rate*2*amax:.1e})")
# wrong variant: biased averaging (theta=0.6 weights) must break it
x=np.concatenate([np.zeros(pad,complex),c,np.zeros(pad,complex)]); Xw=0
for a in range(amax):
    Xw+=np.sum(np.abs(x)**2); x=0.6*x+0.4*np.roll(x,-1)
print(f"wrong variant (0.6/0.4 averaging): X = {Xw:.6f} vs Z {Z:.6f}")
