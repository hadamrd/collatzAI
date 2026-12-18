"""e104: validate the pair transfer operator implementation used by e98/e101/e103.
K_m = L^m 1 computed exactly level by level (K_m is a function of (al, be) mod 3^m; the map from depth m-1 to
depth m uses the same transition rule as the certificate code, letters grouped by b mod 2*3^{m-1}... we use
b mod 2*3^m to be safe).  Check K_m(1,0) == Q_m = 3^m sum mu_m^2 from the e90 law (e97 values).
usage: e104_operator_check.py theta M"""
import sys
th, Mmax = float(sys.argv[1]), int(sys.argv[2])
K = {(1 % 1, 0): 1.0}            # depth 0: single state
def run():
    prev = {}  # depth m-1 function as dict keyed by (al mod 3^{m-1}, be mod 3^{m-1})
    prev[(0, 0)] = 1.0
    for m in range(1, Mmax+1):
        Mm, Mp = 3**m, 3**(m-1); L = 2*3**m
        P = [(1-th)*th**(r-1)/(1-th**L) for r in range(1, L+1)]
        inv2 = pow(2, -1, Mm)
        T_ = [pow(inv2, r, Mm) for r in range(1, L+1)]
        E_ = [pow(2, r, Mp) for r in range(1, L+1)]
        cur = {}
        for al in range(1, Mm):
            if al % 3 == 0: continue
            for be in range(Mm):
                v = 0.0
                for r in range(L):
                    base = be - T_[r]
                    for r2 in range(L):
                        n_ = (base + al*T_[r2]) % Mm
                        if n_ % 3: continue
                        al2 = al * pow(2, r - r2, Mm) % Mp
                        be2 = E_[r]*(n_//3) % Mp
                        v += 3*P[r]*P[r2]*prev[(al2, be2)]
                cur[(al, be)] = v
        print(f"m={m}: K_m(1,0) = {cur[(1,0)]:.8f}   mean over be (al=1) = {sum(cur[(1,b)] for b in range(Mm))/Mm:.8f}")
        prev = cur
run()
