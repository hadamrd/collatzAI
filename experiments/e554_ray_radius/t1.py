from fractions import Fraction as Fr
from qfield import K
from method import certify
# pi/3 at R = (3/4)^(1/3)
Kf = K(3, Fr(3, 4)); R = Kf.gen()
cos6 = [Fr(1), Fr(1, 2), Fr(-1, 2), Fr(-1), Fr(-1, 2), Fr(1, 2)]
for d in range(1, 7):
    gap, det = certify(Kf, R, lambda r: Kf.c(cos6[r % 6]), 6, d)
    print("pi/3 d", d, "gap", gap, Kf.fl(gap), "B", Kf.fl(det['B']), det['pol_m'], det['pol_p'])
# pi/2 at R = sqrt(3)/2: field Q(sqrt 3), R = a/2
Kf = K(2, 3); R = Kf.scal(Fr(1, 2), Kf.gen())
cos4 = [1, 0, -1, 0]
for d in range(1, 5):
    gap, det = certify(Kf, R, lambda r: Kf.c(cos4[r % 4]), 4, d)
    print("pi/2 d", d, "gap", gap, Kf.fl(gap))
