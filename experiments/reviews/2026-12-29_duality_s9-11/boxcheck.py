# check box.py reproduces e459's numbers on H=16,32
import sys, math, numpy as np
from box import build, top
for H in (16,32,64):
    n,ab,D,A=build(H); w,V=top(A)
    print(H, len(n), np.round(w,6), (1-w[0])*math.log2(H))
