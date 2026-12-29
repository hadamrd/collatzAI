"""e458c: which primes q give an exact double top eigenvalue and an exact mirror (-lam) of S mod q? (duality.md section 11)
Candidates: Legendre symbols (2/q), (3/q), (-1/q), the index of <2,3> in (Z/q)^*, parity of ord_q(2), ord_q(3), ord_q(6).
Fourier fact (PROVED, one line): if a character chi of (Z/q)^* has chi(2) = -1, chi(3) = +1, the diagonal unitary
e_xi -> chi(xi) e_xi conjugates S_hat to -S_hat on the nonzero frequencies, so the nontrivial spectrum is symmetric.
Usage: python e458c_arith_condition.py QMIN QMAX
"""
import sys, numpy as np
from sympy import primerange, legendre_symbol as L, n_order
QMIN, QMAX = int(sys.argv[1]), int(sys.argv[2])
def S_of(q):
    h = pow(2, -1, q); x = np.arange(q); A = np.zeros((q, q)); A[x, x * h % q] += 0.5; A[x, (3 * x + 1) * h % q] += 0.5
    return (A + A.T) / 2
print("   q   split(top pair)  mirror err  (2/q) (3/q) (-1/q)  index<2,3>  ord2  ord3  ord6")
for q in primerange(QMIN, QMAX):
    w = np.linalg.eigvalsh(S_of(q)); w1 = np.sort(w)[::-1]
    split = w1[1] - w1[2]; mirr = abs(w1[1] + w1[-1])
    o2, o3 = n_order(2, q), n_order(3, q)
    g = {1}; fr = [1]
    while fr:
        nf = []
        for t in fr:
            for y in (2 * t % q, 3 * t % q):
                if y not in g: g.add(y); nf.append(y)
        fr = nf
    print(f" {q:5d}   {split:.2e}       {mirr:.2e}    {int(L(2, q)):+d}    {int(L(3, q)):+d}    {int(L(q - 1, q)):+d}      {(q - 1) // len(g):3d}      {int(o2):4d} {int(o3):5d} {int(n_order(6, q)):5d}", flush=True)
