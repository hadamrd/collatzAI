"""e467: canonical normalized density D_q,n(R) = (2/3) 3^n P_q(Syrac_n = R mod 3^n) for the Geom(q) letter law
P(a) = (1-q) q^(a-1), at small R, to compare with the fixed-total atoms A(n, mu n, R) of e466 (q = 1 - 1/mu).
Hypothesis (equivalence of ensembles, INFERENCE): A(n, mu n, R) ~ D_q,n(R) as n grows.
Method: as e464 (discrete-log FFT), with the Geom(q) class masses on Z/(2*3^(k-1))... (order of 2 mod 3^k).
Usage: python e467_canonical_density_at_R.py NMAX q1,q2,...
"""
import sys
import numpy as np
NMAX = int(sys.argv[1]); QS = [float(t) for t in sys.argv[2].split(",")]
RS = (5, 7, 11, 13, 17, 23)
for q in QS:
    P = np.array([1.0]); prevq = 1; out = []
    for k in range(1, NMAX + 1):
        m = 3 ** k; order = 2 * m // 3
        pw = np.empty(order, dtype=np.int64); pw[0] = 1; blk = 1
        while blk < order:
            c = min(blk, order - blk); pw[blk:blk + c] = (pw[:c] * pow(2, blk, m)) % m; blk += c
        dl = np.full(m, -1, dtype=np.int64); dl[pw] = np.arange(order)
        g = np.bincount(dl[(3 * np.arange(prevq) + 1) % m], weights=P, minlength=order)
        r = np.arange(order, dtype=float)
        nu = (1 - q) * q ** (r - 1) / (1 - q ** order); nu[0] = (1 - q) * q ** (order - 1) / (1 - q ** order)
        h = np.fft.irfft(np.fft.rfft(g) * np.fft.rfft(np.roll(nu[::-1], 1)), n=order)
        P = np.zeros(m); P[pw] = np.maximum(h, 0); prevq = m
        out.append((k, [2 / 3 * m * P[R % m] for R in RS]))
    print(f"q={q:.4f} (mu={1/(1-q):.3f})")
    for k, v in out[-6:]: print(f"   n={k:2d}  " + "  ".join(f"R={R}:{x:.4f}" for R, x in zip(RS, v)))
