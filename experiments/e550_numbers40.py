from fractions import Fraction as F
def T3(X): return 4*X**3-3*X
Q=lambda x: -T3(F(x-20,19))
kap=F(353,6859)
ph={27:1-Q(27),29:1-Q(29),31:1-Q(31)}
for b1 in ph:
    e2=9*kap-3*ph[b1]
    hi=[x for x in range(3,39) if Q(x)>1-e2]; lo=[x for x in range(3,39) if Q(x)<-1+e2]
    print("y_t-1",b1,"phi",ph[b1]*6859,"eta2",e2*6859,float(e2),"hi",hi,"lo",lo)
for k in [(27,28,10),(27,28,12),(27,30,12),(29,13,25),(29,15,27),(29,24,12),(29,26,14),(29,28,16)]:
    b1,a,b=k; phi2=2-(-1)**a*(Q(a)-Q(b)); e3=27*kap-9*ph[b1]-3*phi2
    th=1-e3
    print(k,"phi2*6859",phi2*6859,"eta3",float(e3),"need Q(high)>",float(th), [x for x in range(19,35) if Q(x)>th])
print({x: (Q(x)*6859, round(float(Q(x)),4)) for x in range(1,40)})
