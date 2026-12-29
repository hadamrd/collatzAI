"""e445: audit of an old note ("exact spectrum of the modular Collatz transfer operator", m = 2^r 3^s, weights 1/2, 1/3). Spectral radius, |lambda2|, parity closure, Perron vectors. See paper/old_notes_audit.md."""
import numpy as np
from fractions import Fraction as Fr
def L(m, we=0.5, wo=1/3):
    M = np.zeros((m, m))
    for y in range(m):
        for x in range(m):
            if (2 * x - y) % m == 0: M[y, x] += we
        M[y, (3 * y + 1) % m] += wo
    return M
def parity_closed(m):
    M = L(m); e = np.array([1.0 if i % 2 == 0 else 0 for i in range(m)]); o = 1 - e
    out = [M @ e, M @ o]
    return all(np.allclose(v[::2], v[0]) and np.allclose(v[1::2], v[1]) for v in out)
print(" m   r s  rho        |lam2|     parity-closed  col sums (min,max)  row sums")
for r in range(1, 6):
    for s in range(1, 3):
        m = 2**r * 3**s
        if m > 1000: continue
        M = L(m); ev = np.linalg.eigvals(M); a = sorted(abs(ev), reverse=True)
        lam2 = next(x for x in a[1:] if abs(x - a[0]) > 1e-9)
        print(f"{m:4d} {r} {s}  {a[0]:.6f}  {lam2:.6f}   {parity_closed(m)!s:6s}   ({M.sum(0).min():.3f},{M.sum(0).max():.3f})  ({M.sum(1).min():.3f},{M.sum(1).max():.3f})")
print('m=6 full spectrum:', np.round(sorted(np.linalg.eigvals(L(6)), key=lambda z: -abs(z)), 6))
from collections import Counter
print('\nnonzero spectrum (rounded, with multiplicity) and Perron vector:')
for m in [6, 12, 18, 24, 36, 48, 54, 72]:
    M = L(m); ev, V = np.linalg.eig(M)
    c = Counter(complex(round(z.real, 6), round(z.imag, 6)) for z in ev if abs(z) > 1e-7)
    k = np.argmax(ev.real); v = np.real(V[:, k]); v = v / v[0]
    nz = sum(1 for z in ev if abs(z) > 1e-7)
    print(m, 'nonzero:', nz, dict(sorted(((z.real if abs(z.imag) < 1e-9 else z), n) for z, n in c.items())), '| Perron v by i mod 12 (first 12):', np.round(v[:12], 3) if m >= 12 else np.round(v, 3))
