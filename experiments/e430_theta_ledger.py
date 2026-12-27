"""e430: theta-ledger of the E_H root part (wall.md 7.14).  Uses e429's residue model (components [1..6], mod 18, sup over carry
targets).  Prints lambda with no sterility (eta = 1: tie stay weight A2) and with the pointwise excursion factor (1 - theta^2)
(one entry letter feeds a whole tie excursion).  lambda < 1 = root part closes in the model.
Usage: python e430_theta_ledger.py THETA
"""
import sys
sys.argv=['x',sys.argv[1]]
src=open(__import__("os").path.join(__import__("os").path.dirname(__file__) or ".", "e429_two_state_rho.py")).read().split('print(f"theta={th} A2')[0]
exec(src)
L,front,xs=ingredients([1,2,3,4,5,6])
Um=max(a+b for a,b in front)
def lam_f(f):  # excursion weight scaled by f (pointwise sterility factor), stay A2
    lo,hi=A2+1e-12,10.0
    g=lambda l: max(us+ee*xs*f/(l-A2) for us,ee in front)-l
    for _ in range(200):
        m=(lo+hi)/2
        if g(m)>0: lo=m
        else: hi=m
    return hi
print(f"theta={th} A2={A2:.4f} U_tot={Um:.3f}  lambda(eta=1)={lam(front,xs,1.0):.4f}  lambda(excursion x (1-th^2))={lam_f(1-th*th):.4f}")
