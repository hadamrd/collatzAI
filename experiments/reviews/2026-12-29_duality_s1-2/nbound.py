# max over words of shape (L,k) (first step odd) of c_v/(|D| 3^k), exact via fractions; worst shapes
from fractions import Fraction
import math
worst=[]
for L in range(1,1201):
    for k in range(1,L+1):
        D=2**L-3**k
        if D==0: continue
        # max c_v: j0=0, j_i = L-k+i
        c=1
        for i in range(1,k): c=3*c+2**(L-k+i)
        r=Fraction(c,abs(D)*3**k)
        if r>=Fraction(1,100): worst.append((float(r),L,k,D))
worst.sort(reverse=True)
print(worst[:15])
print("count r>=1:",sum(1 for w in worst if w[0]>=1))
