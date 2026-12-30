"""e464: least normalized atom of Tao's Syracuse law, 3^n * min_unit P(Syrac_n = r), pushed to n = 16 (counting_rung.md).
Purpose: stress-test El Jaouhari's floor (F): min atom >= c/3^n with a positive limit l. Fit the decay to a power law
n^-b against convergence to l > 0.
Method: X_{k+1} = 2^{-a}(3X_k + 1) mod 3^{k+1}; via discrete log base 2 (primitive root mod 3^k) this is a cyclic
convolution of dlog(3X+1) with the letter law on Z/(2*3^k). FFT in float64.
Check: n <= 15 against the exact values quoted by the 2026-12-30 review (0.0771, 0.0609, 0.0529, 0.0469, 0.0441 at n = 7, 10, 12, 14, 15).
Also reported: the argmin residue (as a small signed integer, if it is one) and the atom at -1, the resonant point.
Usage: python e464_least_atom_deep.py NMAX
"""
import sys
import numpy as np
NMAX = int(sys.argv[1])
P = np.array([1.0]); prevq = 1
for k in range(1, NMAX + 1):
    q = 3 ** k; order = 2 * q // 3
    pw = np.empty(order, dtype=np.int64); pw[0] = 1
    blk = 1  # powers of 2 mod q by doubling blocks
    while blk < order:
        m = min(blk, order - blk); pw[blk:blk + m] = (pw[:m] * pow(2, blk, q)) % q; blk += m
    dl = np.full(q, -1, dtype=np.int64); dl[pw] = np.arange(order)
    base = (3 * np.arange(prevq) + 1) % q
    g = np.bincount(dl[base], weights=P, minlength=order)
    nu = 2.0 ** (-np.arange(order, dtype=float)); nu[0] = 2.0 ** (-min(order, 1000)); nu /= (1 - 2.0 ** (-min(order, 1000)))
    # dlog y = dlog(3x+1) - a  (mod order): h = g * nu(-.)
    nur = np.roll(nu[::-1], 1)
    h = np.fft.irfft(np.fft.rfft(g) * np.fft.rfft(nur), n=order)
    del g, nur
    P = np.zeros(q); P[pw] = np.maximum(h, 0); prevq = q
    atoms = q * P[pw]; i = int(np.argmin(atoms)); r = int(pw[i]); rs = r if r <= q // 2 else r - q
    print(f"n={k:2d}  least {atoms.min():.5f}  at r={rs}   atom(-1)={q*P[q-1]:.5f}  max {atoms.max():.3f}  mass {P.sum():.9f}", flush=True)
    del h, atoms, dl
