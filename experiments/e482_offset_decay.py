"""e482: does the closing offset per shell grow only linearly below theta_c?  (open CONJ, LOG 2026-12-22:
f_{s+j} <= K_j lambda^s with K_j geometric in j.)  Uses e366's exact window chain f_win (lower bound, truncation drops
paths only) on the cosets g0 = -1 + 3^s u, depth s + j, 2 <= j <= s.  Prints per-u values (the closing test is
per coset: A2 + f < 1), the u-max, and ratios across j.  Control: the j = 2, 3 u-means reproduce e366 / LOG.
Usage: python e482_offset_decay.py THETA J S1,S2 [U1,U2,...] [--Dm N]  (default 60; smaller drops more paths)"""
import sys, time, numpy as np
src = open('e366_window_chain.py').read().split('\nif __name__')[0]
# FIX (2026-12-31): e366 sets the carry range Cm = Dm, but the twist at digit s shifts the carry by up to 3^j/2,
# which falls off the array once 3^j/2 > Dm (j >= 4 at Dm <= 40). Decouple: Cm = Dm + 3^j // 2.
assert 'Cm = Dm;' in src
src = src.replace('Cm = Dm;', 'Cm = Dm + P3 // 2;')
# memory: convolve slice by slice over the S mod 2*3^j axis (same result, ~M2 times less FFT scratch)
_c = "conv = fftconvolve(st, ker[None, None, None, :], mode='full', axes=3)[..., K:K + nD]"
assert _c in src
src = src.replace(_c, "conv = np.stack([fftconvolve(st[q], ker[None, None, :], mode='full', axes=2)[..., K:K + nD] for q in range(M2)])")
ns = {}; exec(compile(src, 'e366', 'exec'), ns); f_win = ns['f_win']
Dm = 60
if '--Dm' in sys.argv: i = sys.argv.index('--Dm'); Dm = int(sys.argv[i + 1]); del sys.argv[i:i + 2]
th = float(sys.argv[1]); j = int(sys.argv[2]); ss = [int(t) for t in sys.argv[3].split(',')]
us = [int(t) for t in sys.argv[4].split(',')] if len(sys.argv) > 4 else [u for u in range(1, 3 ** (j - 1)) if u % 3]
A2 = 3 * (1 - th) / (1 + th)
for s in ss:
    t0 = time.time(); vals = {u: f_win(th, s, j, -1 + 3 ** s * u, Dm=Dm) for u in us}
    print(f"theta={th} j={j} s={s} [{time.time()-t0:.0f}s] 1-A2={1-A2:.4e} Dm={Dm} per-u " +
          " ".join(f"{u}:{v:.4e}" for u, v in vals.items()) +
          f" | mean {np.mean(list(vals.values())):.4e} max {max(vals.values()):.4e} closes={all(A2 + v < 1 for v in vals.values())}", flush=True)
