"""e459b: where is the second copy of the slow mode mod q? (duality.md section 11)
Take the exactly/near double top eigenspace of S mod q.  Rotate it to maximise mass on small-height residues
(H(x) <= Hs) in x-space; report each rotated vector's mass on {x : H(x) <= Hs} and, after the unitary DFT, on
{xi : H(xi) <= Hs} (small-height frequencies), and on the images of the small-height set under x -> 1/x, x -> -1-x, x -> -x.
Usage: python e459b_second_copy.py q Hs
"""
import sys, math, numpy as np
q, Hs = int(sys.argv[1]), int(sys.argv[2])
h = pow(2, -1, q); x = np.arange(q)
def height(t):
    u, v = np.array([q, 0]), np.array([t, 1])
    if u @ u < v @ v: u, v = v, u
    while True:
        m = round((u @ v) / (v @ v)); u = u - m * v
        if u @ u >= v @ v: break
        u, v = v, u
    return max(abs(int(v[0])), abs(int(v[1])))
Hx = np.array([height(int(t)) for t in x]); small = Hx <= Hs
A = np.zeros((q, q)); A[x, x * h % q] += 0.5; A[x, (3 * x + 1) * h % q] += 0.5
w, V = np.linalg.eigh((A + A.T) / 2); U = V[:, [-2, -3]]; print(f"q={q}: top pair {w[-2]:.10f} {w[-3]:.10f}; |small set| = {small.sum()} ({small.mean():.3f} of q)")
M = U[small].T @ U[small]; ev, R = np.linalg.eigh(M); Y = U @ R
for k in (1, 0):
    y = Y[:, k]; yh = np.fft.fft(y) / math.sqrt(q)
    print(f"  vector {k}: x-space mass on small heights {(y[small] ** 2).sum():.3f}; Fourier mass on small-height frequencies {(abs(yh[small]) ** 2).sum():.3f};"
          f" mass on 1/(small) {(y[np.array([pow(int(t), -1, q) if t else 0 for t in x])[small]] ** 2).sum():.3f}")
# height profile and denominator class of both vectors
def ratl(t):
    u, v = np.array([q, 0]), np.array([t, 1])
    if u @ u < v @ v: u, v = v, u
    while True:
        m = round((u @ v) / (v @ v)); u = u - m * v
        if u @ u >= v @ v: break
        u, v = v, u
    a, b = int(v[0]), int(v[1]); return (a, b) if b > 0 else (-a, -b)
RB = [ratl(int(t)) for t in x]
def core(b):
    b = abs(b)
    while b and b % 2 == 0: b //= 2
    while b and b % 3 == 0: b //= 3
    return b
cores = np.array([core(b) for a, b in RB])
for k in (1, 0):
    y2 = Y[:, k] ** 2
    prof = [f"{(y2[(Hx > lo) & (Hx <= hi)]).sum():.3f}" for lo, hi in [(0, 6), (6, 12), (12, 24), (24, 40), (40, 10 ** 9)]]
    cls = {m: f"{y2[cores == m].sum():.3f}" for m in (1, 5, 7, 11, 13)}
    print(f"  vector {k}: mass by height (0,6] (6,12] (12,24] (24,40] (40,max]: {prof}; by denominator core m (b = m 2^i 3^j): {cls}; uniform shares: { {m: round(float((cores == m).mean()), 3) for m in (1, 5, 7, 11, 13)} }")
