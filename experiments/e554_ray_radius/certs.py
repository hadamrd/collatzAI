"""Exact certificates at rational R0 for directions pi p/q, one rational functional w_d = a + b i per class d mod 2q."""
import sys, math
from fractions import Fraction as Fr
import numpy as np
from qfield import K
from trig import cos_k, sin_k
from method import certify
from explore import h

def best_alpha(R, phi, N, d):
    al = np.linspace(0, 2 * math.pi, 721)[:-1]
    f = lambda a: -h(R, phi, a + math.pi, N, 'dp') - R ** d * h(R, phi, a - d * phi, N, 'dp')
    m = f(al); i = int(np.argmax(m)); a0 = al[i]; w = 2 * math.pi / 720
    for _ in range(5):
        a2 = np.linspace(a0 - w, a0 + w, 41); m2 = f(a2); j = int(np.argmax(m2)); a0 = a2[j]; w /= 10
    return a0, m2[j]

def run(p, q, R0, alphas=None, verbose=True):
    phi = math.pi * p / q; N = 2 * q
    Kf = K(*((2, 2) if q == 4 else (2, 3)))
    R = Kf.c(R0)
    out = {}
    for d in range(1, N + 1):
        if alphas is None:
            a0, mf = best_alpha(float(R0), phi, N, d)
        else:
            a0, mf = alphas[d], None
        wa, wb = Fr(round(math.cos(a0) * 10**4), 10**4), Fr(round(math.sin(a0) * 10**4), 10**4)
        e_of = lambda r: Kf.add(Kf.scal(wa, cos_k(Kf, p * r, q)), Kf.scal(wb, sin_k(Kf, p * r, q)))
        gap, det = certify(Kf, R, e_of, N, d)
        out[d] = (a0, wa, wb, gap, Kf.sign(gap))
        if verbose:
            print(f"  d={d:2d}: w = {wa} + {wb} i, exact gap {Kf.fl(gap):+.6f} (sign {Kf.sign(gap):+d})", flush=True)
    return out

if __name__ == '__main__':
    p, q = int(sys.argv[1]), int(sys.argv[2]); R0 = Fr(sys.argv[3])
    print(f"direction {p}pi/{q}, R0 = {R0}")
    res = run(p, q, R0)
    print("CERTIFIED" if all(v[4] >= 0 for v in res.values()) else "NOT certified")
