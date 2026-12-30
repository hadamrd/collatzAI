"""e463: atom floor => harmonic mass of each predecessor generation (paper/counting_rung.md, I88).
Claim (PROVED (paper) in counting_rung.md): for odd R, 3 does not divide R, R not periodic, and every n,
    sum_{y in Pred_n(R)} R/y  >=  3^n P(Syrac_n = R mod 3^n),
where Pred_n(R) = odd y with Syr^n(y) = R (Syr = Syracuse map on odd integers).
Check (a): exact atoms 3^n P(Syrac_n = r) for r in {5, 7, 11, 13} and the least unit atom, n <= NMAX,
           by discrete-log FFT convolution (exact up to float64).
Check (b): enumerate the backward tree of R = 5 up to Y; harmonic mass per generation against (a).
Check (c): sum_{y <= x, y in Pred(5)} 1/y against (1/2) ln x (all odd y), the log-density ratio.
Wrong variant: R = 1 (periodic): generations are not disjoint, and the per-generation harmonic mass double counts.
Usage: python e463_floor_harmonic.py NMAX YMAX
"""
import sys, math
import numpy as np
NMAX, YMAX = int(sys.argv[1]), int(sys.argv[2])
# (a) law of X_n mod 3^n, X_{k+1} = 2^{-a}(3 X_k + 1), via discrete log base 2 (2 is a primitive root mod 3^k)
def dlog_table(q):
    order = 2 * q // 3; dl = np.full(q, -1, dtype=np.int64); x = 1
    for e in range(order): dl[x] = e; x = (2 * x) % q
    return dl, order
dist = {0: 1.0}; P = np.array([1.0]); prev_q = 1
atoms = {}
for k in range(1, NMAX + 1):
    q = 3 ** k; dl, order = dlog_table(q)
    xs = np.arange(prev_q); base = (3 * xs + 1) % q                      # 3x+1 for x mod 3^{k-1}
    g = np.zeros(order); np.add.at(g, dl[base], P)                       # law of dlog(3X+1)
    s = np.arange(order); nu = 2.0 ** (-(s + 0.0)); nu[0] = 0           # letter a = s mod order, a >= 1
    nu = np.array([sum(2.0 ** -(a) for a in range(r if r else order, 60 * order, order)) for r in range(order)]) if order < 50 else nu / 1.0
    if order >= 50:  # P(a = r mod order) = 2^{-r} / (1 - 2^{-order}) for r >= 1, r=0 class = 2^{-order}/(1-2^{-order})
        nu = 2.0 ** (-s.astype(float)); nu[0] = 2.0 ** (-order); nu /= (1 - 2.0 ** (-order))
    # y = 2^{-a}(3x+1): dlog y = dlog(3x+1) - a
    h = np.real(np.fft.ifft(np.fft.fft(g) * np.fft.fft(np.roll(nu[::-1], 1))))
    h[h < 0] = 0
    pw = np.ones(order, dtype=np.int64)
    for e in range(1, order): pw[e] = (pw[e - 1] * 2) % q
    P = np.zeros(q); P[pw] = h; prev_q = q
    atoms[k] = {r: q * P[r % q] for r in (5, 7, 11, 13)}; atoms[k]["min"] = q * P[pw].min(); atoms[k]["mass"] = P.sum()
    print(f"n={k:2d}  3^n P(r): " + "  ".join(f"r={r}: {atoms[k][r]:.4f}" for r in (5, 7, 11, 13)) + f"   least unit atom {atoms[k]['min']:.4f}   total {atoms[k]['mass']:.6f}")
# (b) backward tree of R from Syracuse: children y = (2^a z - 1)/3, a >= 1, integer, y <= YMAX
def tree(R):
    gen = {0: [R]}; out = {}; level = [R]; n = 0
    while level:
        n += 1; nxt = []
        for z in level:
            if z % 3 == 0: continue
            a = 1
            while True:
                v = (z << a) - 1
                if v // 3 > YMAX: break
                if v % 3 == 0: nxt.append(v // 3)
                a += 1
        out[n] = nxt; level = nxt
    return out
T = tree(5)
print("\n n   #Pred_n(5)<=Y   sum 5/y (<=Y)   3^n P(Syrac=5) [lower bound if Y were infinite]")
for n in range(1, min(NMAX, max(T)) + 1):
    ys = T[n]; hm = sum(5.0 / y for y in ys)
    print(f"{n:2d}  {len(ys):12d}   {hm:10.4f}      {atoms[n][5]:.4f}" if n in atoms else f"{n:2d} {len(ys)} {hm:.4f}")
allp = sorted(y for n in T for y in T[n])
for x in (10 ** 3, 10 ** 4, 10 ** 5, 10 ** 6, YMAX):
    hs = sum(1.0 / y for y in allp if y <= x); tot = sum(1.0 / y for y in range(1, x + 1, 2))
    print(f"x={x:>9d}: sum_(Pred(5), y<=x) 1/y = {hs:.4f};  all odd y<=x: {tot:.4f};  ratio {hs/tot:.4f};  #Pred/#odd = {sum(1 for y in allp if y<=x)/((x+1)//2):.4f}")
