"""e453b: spectrum of P0 + z P1 mod 1631 at z = 1, i, against a random pair of permutations (duality.md section 5)."""
import numpy as np
q = 1631; inv2 = pow(2, -1, q); x = np.arange(q); p0 = x * inv2 % q; p1 = (3 * x + 1) * inv2 % q
def ev(z, qq=q, a=p0, b=p1):
    A = np.zeros((qq, qq), complex); A[np.arange(qq), a] += 1; A[np.arange(qq), b] += z; return np.linalg.eigvals(A)
e1 = ev(1); ei = ev(1j)
m1 = np.sort(abs(e1)); mi = np.sort(abs(ei))
print("max |sorted moduli diff| z=1 vs z=i:", np.abs(m1 - mi).max())
# test rotation: ev(z) = ev(1) * w for |w|=1 ?  compare angle histograms
a1 = np.angle(e1[abs(e1) > 0.5]); ai = np.angle(ei[abs(ei) > 0.5])
print("angle histogram z=1:", np.histogram(a1, bins=8, range=(-np.pi, np.pi))[0])
print("angle histogram z=i:", np.histogram(ai, bins=8, range=(-np.pi, np.pi))[0])
# multiplicative orders: 2 and 3 mod q
from sympy import n_order, factorint
print("q factor", factorint(q), "ord2", n_order(2, q), "ord3", n_order(3, q))
# control: random pair of permutations
rng = np.random.default_rng(0); r0 = rng.permutation(q); r1 = rng.permutation(q)
f1 = np.sort(abs(ev(1, q, r0, r1))); fi = np.sort(abs(ev(1j, q, r0, r1)))
print("random-permutation control: max moduli diff", np.abs(f1 - fi).max(), " rms radius", np.sqrt((f1[:-1] ** 2).mean()))
