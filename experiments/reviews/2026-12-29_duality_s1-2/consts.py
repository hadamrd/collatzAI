import math
def H2(p): return -p*math.log2(p)-(1-p)*math.log2(1-p)
from scipy.optimize import brentq
a=math.log2(3)
mu_c=brentq(lambda m: m*H2(1/m)-a,1.6,1.7)
print("mu_c",mu_c,"1/mu_c",1/mu_c,"theta_S=1-1/mu_c",1-1/mu_c, "Delta mu",mu_c-a)
th=brentq(lambda t: H2(t)/(1-t)-a,0.2,0.6); print("theta_S geometric entropy = log2 3:",th)
print("deficit at mu=log2 3: log2 3 - mu H2(1/mu) =",a-a*H2(1/a), " H2(1/log2 3)=",H2(1/a))
print("A2(mu)=3/(2mu-1) vs 3(1-t)/(1+t):",[ (3/(2*m-1), 3*(1/m)/(2-1/m)) for m in (1.8,2,2.25)])
# entropy dim of Y_theta at theta_S: H(letter)/log2 3 =1
print("check", H2(th)/(1-th)/a)
